#!/usr/bin/env python3
"""Fetch open-access PDFs for a set of records into data/pdfs/pdf/<record_id>.pdf.

    python3 -m scripts.screening.fetch_pdfs --ids ids.txt            # a file of record ids
    python3 -m scripts.screening.fetch_pdfs --decisions [--tiers T1]  # records the screener kept
    python3 -m scripts.screening.fetch_pdfs --ids ids.txt --dry-run   # list the routes, download nothing

Open-access routes only, tried in order and logged per record in
screening/fulltext/T1/fetch_log.csv:
  arxiv      arXiv id in the record's DOIs or URL -> arxiv.org/pdf/<id>
  nber       DOI 10.3386/w<n> -> the NBER working-paper PDF
  s2         Semantic Scholar's openAccessPdf (from the raw download caches, else the public API)
  crossref   a Crossref 'link' of type application/pdf (publisher-declared full text)
  landing    the DOI landing page's citation_pdf_url meta tag (publisher pages; one request)
SSRN, CEPR and Brookings are never requested (their sites block scripts), and no route
goes behind a paywall: a route that answers with HTML or a non-PDF body is logged as a
miss. What stays missing goes to Zotero via export_bibtex.py. Afterwards run
    python3 -m scripts.screening.zotero_import --scan
to extract the text and refresh status.csv / missing_pdf.csv.
"""

import argparse
import csv
import glob
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import SCREEN, load_pool, read_csv, write_csv  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
from ..paths import FULLTEXT_T1 as FULL, PDFS, PDF_DIR, TXT_DIR, SEARCH_RAW  # noqa: E402
PDF = PDF_DIR
LOG = PDFS / "fetch_log.csv"
S2_INDEX = PDFS / "s2_oa_index.json"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
BLOCKED = ("ssrn.com", "cepr.org", "brookings.edu", "scholar.google")
LOG_COLS = ["record_id", "route", "url", "result", "bytes", "at"]
_last = {}


def polite(url, min_gap=1.0):
    host = urllib.parse.urlparse(url).netloc
    wait = _last.get(host, 0) + min_gap - time.time()
    if wait > 0:
        time.sleep(wait)
    _last[host] = time.time()


def get(url, timeout=40, accept="application/pdf,*/*;q=0.8"):
    polite(url)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(), r.headers.get("Content-Type", ""), r.geturl()


def is_pdf(body):
    return body[:5] == b"%PDF-" and len(body) > 10_000


def arxiv_id(e):
    for s in [e.get("doi") or ""] + list(e.get("dois") or []) + [e.get("url") or ""]:
        m = re.search(r"arxiv[./:]+(?:abs/|pdf/)?(\d{4}\.\d{4,5}(?:v\d+)?)", s, re.I)
        if m:
            return m.group(1)
    return None


def nber_url(e):
    for d in [e.get("doi") or ""] + list(e.get("dois") or []):
        m = re.match(r"10\.3386/w(\d+)", d, re.I)
        if m:
            return f"https://www.nber.org/system/files/working_papers/w{m.group(1)}/w{m.group(1)}.pdf"
    return None


def s2_index():
    """DOI -> openAccessPdf url from the raw Semantic Scholar downloads (built once)."""
    if S2_INDEX.exists():
        return json.loads(S2_INDEX.read_text())
    idx = {}
    for f in glob.glob(str(SEARCH_RAW / "s2" / "**" / "*.jsonl"), recursive=True):
        for line in open(f, encoding="utf-8", errors="ignore"):
            if '"openAccessPdf": {' not in line and '"openAccessPdf":{' not in line:
                continue
            try:
                r = json.loads(line)
            except ValueError:
                continue
            oa = (r.get("openAccessPdf") or {}).get("url")
            doi = ((r.get("externalIds") or {}).get("DOI") or "").lower()
            if oa and doi:
                idx[doi] = oa
    S2_INDEX.parent.mkdir(parents=True, exist_ok=True)
    S2_INDEX.write_text(json.dumps(idx))
    return idx


def s2_api(ref):
    """ref: a DOI, or an S2 paper id (40 hex characters) from a semanticscholar.org URL."""
    key = ref if re.fullmatch(r"[0-9a-f]{40}", ref) else f"DOI:{urllib.parse.quote(ref)}"
    try:
        body, _, _ = get(f"https://api.semanticscholar.org/graph/v1/paper/{key}?fields=openAccessPdf",
                         accept="application/json")
        return ((json.loads(body).get("openAccessPdf") or {}).get("url"))
    except Exception:
        return None


def s2_paper_id(e):
    m = re.search(r"semanticscholar\.org/paper/(?:[^/]*/)?([0-9a-f]{40})", e.get("url") or "")
    return m.group(1) if m else None


def crossref_pdf(doi):
    try:
        body, _, _ = get(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}", accept="application/json")
        for l in json.loads(body)["message"].get("link") or []:
            if "pdf" in (l.get("content-type") or "") and "similarity" not in (l.get("intended-application") or ""):
                return l["URL"]
    except Exception:
        return None
    return None


def landing_pdf(doi):
    url = f"https://doi.org/{doi}"
    try:
        body, ctype, final = get(url, accept="text/html,application/pdf;q=0.9,*/*;q=0.8")
    except Exception:
        return None, None
    if any(b in final for b in BLOCKED):
        return None, final
    if is_pdf(body):
        return ("__body__", body), final
    m = re.search(r'<meta[^>]+name="citation_pdf_url"[^>]+content="([^"]+)"', body.decode("utf-8", "ignore"), re.I) \
        or re.search(r'<meta[^>]+content="([^"]+)"[^>]+name="citation_pdf_url"', body.decode("utf-8", "ignore"), re.I)
    return (m.group(1) if m else None), final


def routes(e, idx):
    out = []
    a = arxiv_id(e)
    if a:
        out.append(("arxiv", f"https://arxiv.org/pdf/{a}"))
    n = nber_url(e)
    if n:
        out.append(("nber", n))
    dois = [d.lower() for d in ([e.get("doi") or ""] + list(e.get("dois") or [])) if d]
    for d in dois:
        if idx.get(d):
            out.append(("s2", idx[d]))
    if dois:
        out.append(("s2api", dois[0]))
        out.append(("crossref", dois[0]))
        out.append(("landing", dois[0]))
    pid = s2_paper_id(e)
    if pid:
        out.append(("s2api", pid))
    return out


def fetch_one(e, idx, dry_run=False):
    rid = e["record_id"]
    target = PDF / f"{rid}.pdf"
    if target.exists():
        return [(rid, "cached", str(target), "have", target.stat().st_size)]
    log = []
    for route, ref in routes(e, idx):
        if dry_run:
            log.append((rid, route, ref, "dry-run", 0))
            continue
        url = ref
        try:
            if route == "s2api":
                url = s2_api(ref)
                if not url:
                    log.append((rid, route, ref, "no-oa", 0)); continue
            elif route == "crossref":
                url = crossref_pdf(ref)
                if not url:
                    log.append((rid, route, ref, "no-link", 0)); continue
            elif route == "landing":
                found, final = landing_pdf(ref)
                if not found:
                    log.append((rid, route, final or ref, "no-pdf-url", 0)); continue
                if isinstance(found, tuple):
                    from .common import rejected_pdfs, sha256_bytes
                    if (rid, sha256_bytes(found[1])) in rejected_pdfs():
                        log.append((rid, route, final, "rejected (wrong document)", len(found[1]))); continue
                    target.write_bytes(found[1]); log.append((rid, route, final, "ok", len(found[1]))); return log
                url = urllib.parse.urljoin(final, found)
            if any(b in url for b in BLOCKED):
                log.append((rid, route, url, "blocked-host", 0)); continue
            body, ctype, final = get(url)
            if is_pdf(body):
                from .common import rejected_pdfs, sha256_bytes
                if (rid, sha256_bytes(body)) in rejected_pdfs():
                    log.append((rid, route, final, "rejected (wrong document)", len(body))); continue
                target.write_bytes(body); log.append((rid, route, final, "ok", len(body))); return log
            log.append((rid, route, final, f"not-pdf ({ctype[:30]})", len(body)))
        except urllib.error.HTTPError as ex:
            log.append((rid, route, url, f"http {ex.code}", 0))
        except Exception as ex:
            log.append((rid, route, url, f"error {str(ex)[:60]}", 0))
    return log


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", help="file of record ids")
    ap.add_argument("--decisions", action="store_true", help="records included or sent to full text in screening/abstract/decisions.jsonl")
    ap.add_argument("--tiers", default="T1")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int)
    a = ap.parse_args()
    pool = load_pool()
    if a.ids:
        ids = [x.strip() for x in Path(a.ids).read_text().split() if x.strip()]
    elif a.decisions:
        tiers = a.tiers.split(",")
        ids = []
        for l in (SCREEN / "decisions.jsonl").open():
            d = json.loads(l)
            if any(t in (d.get("included_tiers") or []) or t in (d.get("fulltext_tiers") or []) for t in tiers):
                ids.append(d["record_id"])
    else:
        ap.error("--ids or --decisions")
    recs = [pool[i] for i in ids if i in pool][: a.limit or None]
    PDF.mkdir(parents=True, exist_ok=True)
    idx = s2_index()
    print(f"{len(recs)} records; S2 open-access index holds {len(idx):,} DOIs")
    rows = [dict(zip(LOG_COLS, r + (datetime.now(timezone.utc).isoformat(timespec='seconds'),)))
            for r in read_csv(LOG)] if False else []
    got = 0
    for i, e in enumerate(recs, 1):
        for rid, route, url, result, nbytes in fetch_one(e, idx, a.dry_run):
            rows.append({"record_id": rid, "route": route, "url": url, "result": result, "bytes": nbytes,
                         "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
            if result in ("ok", "have"):
                got += 1
        if i % 25 == 0:
            print(f"   {i}/{len(recs)}: {got} PDFs", flush=True)
    prev = read_csv(LOG) if LOG.exists() else []
    write_csv(LOG, prev + rows, LOG_COLS)
    by_route = {}
    for r in rows:
        if r["result"] in ("ok", "have"):
            by_route[r["route"]] = by_route.get(r["route"], 0) + 1
    print(f"PDFs on disk for {got} of {len(recs)} records ({by_route}); log -> {LOG.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
