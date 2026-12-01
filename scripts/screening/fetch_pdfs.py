#!/usr/bin/env python3
"""Fetch open-access PDFs for a set of records into data/pdfs/pdf/<record_id>.pdf (or --out DIR).

    python3 -m scripts.screening.fetch_pdfs --ids ids.txt            # a file of record ids
    python3 -m scripts.screening.fetch_pdfs --decisions [--tiers T1]  # records the screener kept
    python3 -m scripts.screening.fetch_pdfs --ids ids.txt --dry-run   # list the routes, download nothing
    python3 -m scripts.screening.fetch_pdfs --ids ids.txt --pool-file data/abstracts/T3_pool.jsonl \\
        --out /Volumes/DRIVE/folder/pdf --log screening/abstract/T3/pdfs/fetch_log.csv --workers 4
    python3 -m scripts.screening.fetch_pdfs --ids ids.txt --pool-file … --out … --log … --lists DIR   # index.csv and missing.csv, no fetching

Open-access routes only, tried in order until one returns a PDF, each attempt logged per record (data/pdfs/fetch_log.csv,
or --log; appended record by record, so an interrupted run resumes where it stopped):
  arxiv      arXiv id in the record's DOIs or URL -> arxiv.org/pdf/<id> (15 s apart, the crawl delay arXiv asks for)
  nber       DOI 10.3386/w<n> -> the NBER working-paper PDF
  zenodo     DOI 10.5281/zenodo.<n> -> the record's PDF file through Zenodo's API
  s2         Semantic Scholar's openAccessPdf from the raw download caches
  openalex   the open-access locations OpenAlex lists for the DOI (publisher and repository copies), the best first
  crossref   a Crossref 'link' of type application/pdf (publisher-declared full text)
  landing    the DOI landing page's citation_pdf_url meta tag (one request to the publisher's page)
  s2api      Semantic Scholar's openAccessPdf from the public API
What is never done: SSRN, CEPR and Brookings are not requested (a record whose only DOI is SSRN's is logged and left for
a person; a redirect to one of them is not followed); a host whose robots.txt forbids this client is not asked; no route
goes behind a paywall or a login: an answer that is HTML or not a PDF is logged as a miss. A host's crawl delay is kept.
The client names itself as a script, with no personal detail, so sites that admit only browsers (several large
publishers) answer with a refusal and their open-access articles stay on the list for a person. What stays missing goes to Zotero via export_bibtex.py. Afterwards run
    python3 -m scripts.screening.zotero_import --scan
to extract the text and refresh status.csv / missing_pdf.csv (for PDFs under data/pdfs/pdf).
"""

import argparse
import csv
import glob
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import SCREEN, load_pool, read_csv  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
from ..paths import PDFS, PDF_DIR, SEARCH_RAW  # noqa: E402
LOG = PDFS / "fetch_log.csv"
S2_INDEX = PDFS / "s2_oa_index.json"
UA = "oa-pdf-fetcher/1.0 (open-access copies for a literature review; python-urllib)"
BLOCKED = ("ssrn.com", "cepr.org", "brookings.edu", "scholar.google")
BLOCKED_DOI = ("10.2139/",)                                     # SSRN's DOIs resolve to ssrn.com
# services that publish an interface for programs: asked directly, at their own pace
API = ("https://api.semanticscholar.org/", "https://api.crossref.org/", "https://api.openalex.org/", "https://zenodo.org/api/", "https://doi.org/")
GAP = {"api.semanticscholar.org": 1.2}                          # seconds between two requests to a host (1 otherwise; a robots.txt crawl delay is added below)
LOG_COLS = ["record_id", "route", "url", "result", "bytes", "at"]
_last, _robots, _lock = {}, {}, threading.Lock()


class Refused(Exception):
    """A request this client does not make: a blocked host, or a path the host's robots.txt forbids."""


def polite(url):
    """Wait until the host's turn: one request per host at a time, GAP seconds apart."""
    host = urllib.parse.urlparse(url).netloc
    with _lock:
        at = max(_last.get(host, 0) + GAP.get(host, 1.0), time.time())
        _last[host] = at
    wait = at - time.time()
    if wait > 0:
        time.sleep(wait)


def allowed(url):
    """Whether the host's robots.txt lets this client fetch the URL. A host without one allows it; a host that answers
    its robots.txt with 401 or 403, or cannot be reached for it, is not asked."""
    if url.startswith(API):
        return True
    p = urllib.parse.urlparse(url)
    host = f"{p.scheme}://{p.netloc}"
    with _lock:
        rp = _robots.get(host)
    if rp is None:
        rp = urllib.robotparser.RobotFileParser()
        try:
            polite(host)
            with urllib.request.urlopen(urllib.request.Request(host + "/robots.txt", headers={"User-Agent": UA}), timeout=20) as r:
                rp.parse(r.read().decode("utf-8", "ignore").splitlines())
        except urllib.error.HTTPError as ex:
            if ex.code in (401, 403) or ex.code >= 500:
                rp.disallow_all = True
            else:
                rp.allow_all = True
        except Exception:
            rp.disallow_all = True
        try:
            delay = rp.crawl_delay(UA)
        except Exception:
            delay = None
        with _lock:
            _robots[host] = rp
            if delay:
                GAP[p.netloc] = max(GAP.get(p.netloc, 1.0), min(float(delay), 30.0))
    return rp.can_fetch(UA, url)


def check(url):
    host = urllib.parse.urlparse(url).netloc
    if any(b in host for b in BLOCKED):
        raise Refused(f"blocked-host ({host})")
    if not allowed(url):
        raise Refused(f"robots ({host})")


class Redirects(urllib.request.HTTPRedirectHandler):
    """Every hop of a redirect is checked like a first request: a redirect to a blocked host is not followed."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check(newurl)
        polite(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(Redirects)


def get(url, timeout=40, accept="application/pdf,*/*;q=0.8"):
    check(url)
    polite(url)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with OPENER.open(req, timeout=timeout) as r:
        return r.read(), r.headers.get("Content-Type", ""), r.geturl()


def get_json(url, tries=3):
    """An API's answer; a 429 waits and asks again."""
    for k in range(tries):
        try:
            return json.loads(get(url, accept="application/json")[0])
        except urllib.error.HTTPError as ex:
            if ex.code != 429 or k == tries - 1:
                raise
            time.sleep(8 * (k + 1))


def is_pdf(body):
    return body[:5] == b"%PDF-" and len(body) > 10_000


def dois_of(e):
    return [d.lower() for d in ([e.get("doi") or ""] + list(e.get("dois") or [])) if d]


def arxiv_id(e):
    if e.get("arxiv_id"):
        return str(e["arxiv_id"])
    for s in dois_of(e) + [e.get("url") or ""]:
        m = re.search(r"arxiv[./:]+(?:abs/|pdf/)?(\d{4}\.\d{4,5}(?:v\d+)?)", s, re.I)
        if m:
            return m.group(1)
    return None


def nber_url(e):
    for d in dois_of(e):
        m = re.match(r"10\.3386/w(\d+)", d, re.I)
        if m:
            return f"https://www.nber.org/system/files/working_papers/w{m.group(1)}/w{m.group(1)}.pdf"
    return None


def zenodo_id(e):
    for d in dois_of(e):
        m = re.match(r"10\.5281/zenodo\.(\d+)", d, re.I)
        if m:
            return m.group(1)
    return None


def zenodo_pdf(rec_id):
    """The PDF file of a Zenodo record, from its API entry (the first .pdf among its files)."""
    try:
        o = get_json(f"https://zenodo.org/api/records/{rec_id}")
    except Exception:
        return None
    for f in o.get("files") or []:
        if str(f.get("key") or "").lower().endswith(".pdf"):
            return (f.get("links") or {}).get("self")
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
        return (get_json(f"https://api.semanticscholar.org/graph/v1/paper/{key}?fields=openAccessPdf", tries=2).get("openAccessPdf") or {}).get("url")
    except Exception:
        return None


def s2_paper_id(e):
    m = re.search(r"semanticscholar\.org/paper/(?:[^/]*/)?([0-9a-f]{40})", e.get("url") or "")
    return m.group(1) if m else None


def openalex_urls(doi):
    """The open-access copies OpenAlex lists for a DOI: PDF links first (the best location's, then the others'), then
    open landing pages. The project's OpenAlex key is sent when the environment has one; nothing else identifies the client."""
    key = os.environ.get("OPENALEX_API_KEY", "").strip()
    url = f"https://api.openalex.org/works/doi:{urllib.parse.quote(doi)}?select=best_oa_location,open_access,locations" + (f"&api_key={key}" if key else "")
    try:
        o = get_json(url)
    except Exception:
        return []
    locs = [x for x in [o.get("best_oa_location")] + list(o.get("locations") or []) if x and x.get("is_oa")]
    out = [x.get("pdf_url") for x in locs] + [(o.get("open_access") or {}).get("oa_url")] + [x.get("landing_page_url") for x in locs]
    seen = []
    for u in out:
        if u and u not in seen:
            seen.append(u)
    return seen[:5]


def crossref_pdf(doi):
    try:
        for l in get_json(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}")["message"].get("link") or []:
            if "pdf" in (l.get("content-type") or "") and "similarity" not in (l.get("intended-application") or ""):
                return l["URL"]
    except Exception:
        return None
    return None


def pdf_behind(url):
    """A page's PDF: the body itself when the URL answers with one, else the link in its citation_pdf_url meta tag.
    Returns (bytes | link | None, the final URL)."""
    body, ctype, final = get(url, accept="text/html,application/pdf;q=0.9,*/*;q=0.8")
    if is_pdf(body):
        return body, final
    html = body.decode("utf-8", "ignore")
    m = re.search(r'<meta[^>]+name="citation_pdf_url"[^>]+content="([^"]+)"', html, re.I) \
        or re.search(r'<meta[^>]+content="([^"]+)"[^>]+name="citation_pdf_url"', html, re.I)
    return (urllib.parse.urljoin(final, m.group(1)) if m else None), final


def routes(e, idx):
    out = []
    a = arxiv_id(e)
    if a:
        out.append(("arxiv", f"https://arxiv.org/pdf/{a}"))
    n = nber_url(e)
    if n:
        out.append(("nber", n))
    z = zenodo_id(e)
    if z:
        out.append(("zenodo", z))
    dois = dois_of(e)
    for d in dois:
        if idx.get(d):
            out.append(("s2", idx[d]))
    for d in dois[:2]:
        out.append(("openalex", d))
    open_dois = [d for d in dois if not d.startswith(BLOCKED_DOI)]
    if open_dois:
        out.append(("crossref", open_dois[0]))
        out.append(("landing", open_dois[0]))
    elif dois:
        out.append(("landing", dois[0]))                          # logged as not requested
    if dois:
        out.append(("s2api", dois[0]))
    pid = s2_paper_id(e)
    if pid:
        out.append(("s2api", pid))
    return out


def fetch_one(e, idx, pdf_dir, dry_run=False):
    rid = e["record_id"]
    target = pdf_dir / f"{rid}.pdf"
    if target.exists():
        return [(rid, "cached", str(target), "have", target.stat().st_size)]
    from .common import rejected_pdfs, sha256_bytes
    log = []

    def take(body, route, final):
        """Place a PDF unless it is one found to be the wrong document."""
        if (rid, sha256_bytes(body)) in rejected_pdfs():
            log.append((rid, route, final, "rejected (wrong document)", len(body))); return False
        target.write_bytes(body); log.append((rid, route, final, "ok", len(body))); return True

    for route, ref in routes(e, idx):
        if dry_run:
            log.append((rid, route, ref, "dry-run", 0))
            continue
        url = ref
        try:
            if route == "landing" and ref.startswith(BLOCKED_DOI):
                log.append((rid, route, f"https://doi.org/{ref}", "blocked-host (not requested)", 0)); continue
            if route == "zenodo":
                url = zenodo_pdf(ref)
                if not url:
                    log.append((rid, route, f"zenodo record {ref}", "no-pdf-file", 0)); continue
            elif route == "s2api":
                url = s2_api(ref)
                if not url:
                    log.append((rid, route, ref, "no-oa", 0)); continue
            elif route == "crossref":
                url = crossref_pdf(ref)
                if not url:
                    log.append((rid, route, ref, "no-link", 0)); continue
            elif route == "openalex":
                cands = openalex_urls(ref)
                if not cands:
                    log.append((rid, route, ref, "no-oa", 0)); continue
                done = False
                for c in cands:
                    try:
                        found, final = pdf_behind(c)
                        if isinstance(found, bytes):
                            done = take(found, route, final)
                        elif found:
                            body, ctype, final = get(found)
                            if is_pdf(body):
                                done = take(body, route, final)
                            else:
                                log.append((rid, route, final, f"not-pdf ({ctype[:30]})", len(body)))
                        else:
                            log.append((rid, route, final, "no-pdf-url", 0))
                    except Refused as ex:
                        log.append((rid, route, c, str(ex), 0))
                    except urllib.error.HTTPError as ex:
                        log.append((rid, route, c, f"http {ex.code}", 0))
                    except Exception as ex:
                        log.append((rid, route, c, f"error {str(ex)[:60]}", 0))
                    if done:
                        return log
                continue
            elif route == "landing":
                found, final = pdf_behind(f"https://doi.org/{ref}")
                if isinstance(found, bytes):
                    if take(found, route, final):
                        return log
                    continue
                if not found:
                    log.append((rid, route, final or ref, "no-pdf-url", 0)); continue
                url = found
            body, ctype, final = get(url)
            if is_pdf(body):
                if take(body, route, final):
                    return log
                continue
            log.append((rid, route, final, f"not-pdf ({ctype[:30]})", len(body)))
        except Refused as ex:
            log.append((rid, route, url, str(ex), 0))
        except urllib.error.HTTPError as ex:
            log.append((rid, route, url, f"http {ex.code}", 0))
        except Exception as ex:
            log.append((rid, route, url, f"error {str(ex)[:60]}", 0))
    return log


def write_lists(recs, pdf_dir, log_file, out_dir):
    """Two lists beside the PDFs: index.csv, what each file is and where it came from; missing.csv, the records without a
    PDF with why and, where a source lists an open copy this client was not let in to, the links to it for a person."""
    rows = read_csv(log_file) if Path(log_file).exists() else []
    by = {}
    for r in rows:
        by.setdefault(r["record_id"], []).append(r)
    host = lambda u: urllib.parse.urlparse(u).netloc
    name = lambda e: "; ".join(str(a.get("name") if isinstance(a, dict) else a) for a in (e.get("authors") or [])[:3]) + (" et al." if len(e.get("authors") or []) > 3 else "")
    have, miss = [], []
    for e in recs:
        rid, f = e["record_id"], pdf_dir / f"{e['record_id']}.pdf"
        base = {"record_id": rid, "title": " ".join(str(e.get("title") or "").split()), "authors": name(e), "date": e.get("date") or "", "doi": e.get("doi") or "",
                "url": e.get("url") or ""}
        log = by.get(rid, [])
        if f.exists():
            ok = next((r for r in log if r["result"] == "ok"), None)
            have.append({**base, "file": f"{pdf_dir.name}/{f.name}", "bytes": f.stat().st_size, "route": ok["route"] if ok else "already held", "fetched_from": ok["url"] if ok else ""})
            continue
        listed = [r for r in log if r["route"] in ("s2", "openalex", "s2api", "zenodo", "arxiv", "nber") and r["url"].startswith("http")]
        refused = [r for r in listed if r["result"].startswith(("robots", "blocked-host", "http 4"))]
        # where the refusal was: the host named in the result (a redirect's target), else the link's own host
        site = lambda r: (re.search(r"\(([^)]+)\)", r["result"]) or [None, host(r["url"])])[1]
        sites = sorted({site(r) for r in refused} - {"doi.org", "dx.doi.org"})
        if dois_of(e) and all(d.startswith(BLOCKED_DOI) for d in dois_of(e)):
            why = "on SSRN: not requested by script (its PDF is open to a reader)"
        elif refused:
            why = "an open copy is listed on a site that does not admit scripts: " + (", ".join(sites) if sites else "behind its DOI")
        elif not dois_of(e) and not arxiv_id(e):
            why = "no DOI to look it up by"
        elif listed:
            why = "the listed copy did not return a PDF"
        else:
            why = "no open copy listed"
        miss.append({**base, "why": why, "open_copy_links": " ".join(dict.fromkeys(r["url"] for r in refused))})
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    for fn, rs, cols in (("index.csv", have, ["record_id", "title", "authors", "date", "doi", "url", "file", "bytes", "route", "fetched_from"]),
                         ("missing.csv", miss, ["record_id", "title", "authors", "date", "doi", "url", "why", "open_copy_links"])):
        with (out_dir / fn).open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rs)
    why = {}
    for m in miss:
        k = m["why"].split(":")[0]
        why[k] = why.get(k, 0) + 1
    print(f"{len(have)} PDFs listed in {out_dir / 'index.csv'}; {len(miss)} without one in {out_dir / 'missing.csv'}: " + "; ".join(f"{v} {k}" for k, v in sorted(why.items(), key=lambda x: -x[1])))
    return have, miss


def log_url(url):
    """The URL as it goes into the log: no API key, and a bot-check redirect (whose query carries the client's address) cut to its host."""
    u = re.sub(r"([?&]api_key=)[^&]+", r"\1***", str(url))
    return re.sub(r"^(https?://validate\.perfdrive\.com/)\?.*$", r"\1 (bot check; query removed)", u)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", help="file of record ids")
    ap.add_argument("--decisions", action="store_true", help="records included or sent to full text in screening/abstract/decisions.jsonl")
    ap.add_argument("--tiers", default="T1")
    ap.add_argument("--pool-file", help="the pool the ids are in (default: the merged pool, else T1's)")
    ap.add_argument("--out", help="the folder the PDFs go to (default: data/pdfs/pdf)")
    ap.add_argument("--log", help="the log file (default: data/pdfs/fetch_log.csv)")
    ap.add_argument("--workers", type=int, default=1, help="records fetched at a time; a host is still asked one request at a time")
    ap.add_argument("--retry", action="store_true", help="try again the records the log already holds attempts for")
    ap.add_argument("--lists", metavar="DIR", help="no fetching: write index.csv and missing.csv for these records into DIR, from the PDFs on disk and the log")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int)
    a = ap.parse_args()
    from .llm_screen import load_dotenv
    load_dotenv()                                                # OPENALEX_API_KEY, never printed
    pool = load_pool(a.pool_file)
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
    pdf_dir, log_file = Path(a.out) if a.out else PDF_DIR, Path(a.log) if a.log else LOG
    pdf_dir.mkdir(parents=True, exist_ok=True)
    log_file.parent.mkdir(parents=True, exist_ok=True)
    if a.lists:
        write_lists(recs, pdf_dir, log_file, a.lists)
        return 0
    idx = s2_index()
    # a record whose attempts are already in this log is not tried again (an interrupted run resumes); its PDF, if any, is on disk
    tried = {r["record_id"] for r in read_csv(log_file)} if log_file.exists() and not a.retry else set()
    todo = [e for e in recs if e["record_id"] not in tried or (pdf_dir / f"{e['record_id']}.pdf").exists()]
    print(f"{len(recs)} records ({len(recs) - len(todo)} tried before and still without a PDF, skipped); S2 open-access index holds {len(idx):,} DOIs; PDFs -> {pdf_dir}", flush=True)
    new = not log_file.exists()
    got, by_route, n = 0, {}, 0
    with log_file.open("a", newline="", encoding="utf-8") as f, ThreadPoolExecutor(max_workers=max(1, a.workers)) as ex:
        w = csv.DictWriter(f, fieldnames=LOG_COLS)
        if new:
            w.writeheader()
        for rows in ex.map(lambda e: fetch_one(e, idx, pdf_dir, a.dry_run), todo):
            n += 1
            for rid, route, url, result, nbytes in rows:
                if result == "have" and rid in tried:
                    continue                                      # already logged when it was fetched
                w.writerow({"record_id": rid, "route": route, "url": log_url(url), "result": result, "bytes": nbytes,
                            "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
            f.flush()
            ok = next((r for r in rows if r[3] in ("ok", "have")), None)
            if ok:
                got += 1; by_route[ok[1]] = by_route.get(ok[1], 0) + 1
            if n % 25 == 0:
                print(f"   {n}/{len(todo)}: {got} PDFs", flush=True)
    print(f"PDFs on disk for {got} of {len(todo)} records tried ({by_route}); log -> {log_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
