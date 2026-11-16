#!/usr/bin/env python3
"""Institutional working-paper series: download whole, filter exactly, locally.

These series are small enough to take in full, so no search engine decides
what we see: every paper since date_from is downloaded and the shared exact
filter (localfilter.py) is applied. Routes, each established by probing:

  nber        OpenAlex source S2809516038 (NBER repository). 5,957 since 2022,
              ~93% with full abstracts. NBER's own API only gives 300-char
              snippets and Crossref gives none.
  imf         OpenAlex source S4210171147 (IMF Working Paper). ~99% abstracts.
  bpea        OpenAlex source S4210173904 (Brookings Papers on Econ. Activity).
  brookings   OpenAlex publisher P4310321493 (Brookings Institution Press).
  ilo         Crossref member 32269 (ILO, DOI prefix 10.54394). ~55% abstracts.
  cepr        EconPapers (RePEc) static pages, one per discussion paper, fetched by DP
              number at one request per second. cepr.org itself disallows all
              crawling in robots.txt and IDEAS sits behind a CAPTCHA, but
              EconPapers' robots.txt blocks only its search scripts, and each
              paper page carries title, month and full abstract.
  openalex    The whole OpenAlex index, ENGINE MODE: its Boolean search on the full
              variant (full term lists, so a superset), then the local filter on
              every record that has an abstract (~83%); the rest are flagged.
              A search page costs 10 credits of the free 1,000 per window.
  ssrn        OpenAlex source S4210172589, ENGINE MODE: ~1.7M works is too many
              to take whole, and OpenAlex withholds SSRN abstracts, so records
              come from OpenAlex's own Boolean search on the full variant and
              cannot be verified locally.

Not scripted, by design:
  brookings website reports / Hutchins working papers: in neither index. Manual.

Records without an abstract cannot be verified. Those whose TITLE matches the
technology row (row 1) are kept in the flagged `unverified` list; for SSRN the
engine's match on the full variant plays that role.

    python3 -m scripts.search.institutional_search --tier T1
    python3 -m scripts.search.institutional_search --tier T1 --sources nber,imf
    python3 -m scripts.search.institutional_search --tier T1 --refine-only

OpenAlex bills a filter-only page at ~1 credit and a search page at ~10, from a
free allowance of ~1000 per window; downloads here are filter-only except SSRN.
"""

import argparse
import html
import json
import re
import shutil
import sys
import time
import urllib.parse
from datetime import date, datetime, timezone, timedelta
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from .localfilter import in_window, refine, store, term_regex  # noqa: E402
from .render import (frozen_window, load_blocks, render_openalex,  # noqa: E402
                     variant_groups)
from .sources.base import RateLimitError, SourceError, fetch, with_contact  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
from ..paths import SEARCH_RAW  # noqa: E402
CACHE = SEARCH_RAW / "institutional"

SOURCES = {
    "nber":      {"route": "openalex", "filter": "primary_location.source.id:S2809516038"},
    "imf":       {"route": "openalex", "filter": "primary_location.source.id:S4210171147"},
    "bpea":      {"route": "openalex", "filter": "primary_location.source.id:S4210173904"},
    "brookings": {"route": "openalex", "filter": "primary_location.source.host_organization:P4310321493"},
    "ilo":       {"route": "crossref", "member": 32269},
    "ssrn":      {"route": "openalex_engine", "filter": "primary_location.source.id:S4210172589"},
    "cepr":      {"route": "econpapers", "series": "cprceprdp", "first_2022": 16800},
    # The whole OpenAlex index, searched with the full variant. Unlike SSRN, most of
    # these records come with an abstract, so the local filter verifies them.
    "openalex":  {"route": "openalex_engine", "filter": ""},
}
MANUAL = {
    "brookings_web": "Brookings website reports/working papers: not indexed, and "
                     "brookings.edu robots.txt disallows its site search. Manual.",
}
OA_FIELDS = "id,doi,display_name,publication_date,abstract_inverted_index,authorships,primary_location,type"


# ------------------------------------------------------------------ records

def _oa_abstract(inv):
    if not inv:
        return None
    pos = sorted((i, w) for w, idxs in inv.items() for i in idxs)
    return " ".join(w for _, w in pos) or None


def _oa_record(w, source):
    loc = w.get("primary_location") or {}
    return {
        "id": w["id"].split("/")[-1],
        "source_series": source,
        "title": " ".join((w.get("display_name") or "").split()),
        "abstract": _oa_abstract(w.get("abstract_inverted_index")),
        "date": w.get("publication_date"),
        "doi": (w.get("doi") or "").replace("https://doi.org/", "").lower() or None,
        "venue": (loc.get("source") or {}).get("display_name"),
        "authors": [(a.get("author") or {}).get("display_name")
                    for a in (w.get("authorships") or [])],
        "type": w.get("type"),
        "url": loc.get("landing_page_url") or w.get("doi") or w["id"],
    }


def _cr_record(it, source):
    issued = ((it.get("issued") or {}).get("date-parts") or [[None]])[0]
    ab = it.get("abstract")
    if ab:
        ab = " ".join(re.sub(r"<[^>]+>", " ", ab).split())
    return {
        "id": it.get("DOI"),
        "source_series": source,
        "title": " ".join(((it.get("title") or [""])[0]).split()),
        "abstract": ab or None,
        "date": "-".join(str(p).zfill(2) for p in issued) if issued and issued[0] else None,
        "doi": (it.get("DOI") or "").lower() or None,
        "venue": ((it.get("container-title") or [None]) or [None])[0],
        "authors": [" ".join(x for x in (a.get("given"), a.get("family")) if x)
                    for a in (it.get("author") or [])],
        "type": it.get("type"),
        "url": it.get("URL"),
    }


# --------------------------------------------------------------- downloads

def _oa_pages(filt, search=None, log=print, state_dir=None):
    """All pages of one OpenAlex works query.

    OpenAlex meters requests: a page of 200 records costs 10 credits of a daily
    budget of 1,000 per IP without a key (100 pages), ten times that with a free
    key sent as OPENALEX_API_KEY. Since October 2026 cursor paging past the
    first page needs a key, so without one this pages by number, which OpenAlex
    allows up to 10,000 results; a larger query is split by publication window
    (below) until every part fits. With `state_dir`,
    every page is appended to disk and the next position is kept in
    state.json; a quota hit or an interrupt then loses nothing, and rerunning
    the same command resumes where it stopped. A stale cursor that OpenAlex
    rejects restarts the query from the beginning.
    """
    params = with_contact(openalex=True, params={
        "filter": filt + (f",title_and_abstract.search:{search}" if search else ""),
        "per-page": 200, "select": OA_FIELDS})
    keyed = "api_key" in params
    mode = "cursor" if keyed else "page"
    pos = "*" if keyed else 1
    out, total = [], None
    sp = pp = None
    if state_dir:
        state_dir.mkdir(parents=True, exist_ok=True)
        sp, pp = state_dir / "state.json", state_dir / "pages.jsonl"
        if sp.exists():
            st = json.loads(sp.read_text())
            if (st.get("query") == params["filter"] and st.get("mode") == mode
                    and "next" in st and pp.exists()):
                for line in pp.open():
                    out.extend(json.loads(line)["results"])
                total, pos = st["total"], st["next"]
                log(f"   resuming: {len(out):,} of {total:,} records already on disk")
            else:
                pp.unlink(missing_ok=True)
    resumed = bool(out)
    while pos is not None:
        time.sleep(0.3)
        params[mode] = pos
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        try:
            d = fetch(url, timeout=120)
        except RateLimitError as e:
            if sp:
                log(f"   quota: {len(out):,} of {total or '?'} records saved in {state_dir}; "
                    f"rerun the same command after the reset to resume")
            raise
        except SourceError:
            if resumed and sp and keyed and pos != "*":
                log("   OpenAlex rejected the saved cursor; starting the query over")
                pp.unlink(missing_ok=True)
                out, total, pos, resumed = [], None, "*", False
                continue
            raise
        total = d["meta"]["count"] if total is None else total
        if not keyed and total > 10_000:
            # keyless paging stops at 10,000 results: split the publication window
            # in two and page each half (recursively, until every part fits)
            m = re.search(r"from_publication_date:(\d{4}-\d{2}-\d{2})", params["filter"])
            if state_dir is None or m is None:
                raise SourceError(f"OpenAlex query has {total:,} results; paging past 10,000 "
                                  "needs cursor paging, which needs OPENALEX_API_KEY")
            m2 = re.search(r"to_publication_date:(\d{4}-\d{2}-\d{2})", params["filter"])
            a = date.fromisoformat(m.group(1))
            b = date.fromisoformat(m2.group(1)) if m2 else date.today()
            if (b - a).days < 1:
                raise SourceError(f"OpenAlex window {a}..{b} alone has {total:,} results; "
                                  "needs OPENALEX_API_KEY")
            mid = a + (b - a) // 2
            log(f"   {total:,} results in {a}..{b} exceed the 10,000 keyless paging limit; "
                f"splitting at {mid}")
            out, total = [], 0
            for wa, wb in ((a, mid), (mid + timedelta(days=1), b)):
                f2 = re.sub(r"from_publication_date:\d{4}-\d{2}-\d{2}(,to_publication_date:\d{4}-\d{2}-\d{2})?",
                            f"from_publication_date:{wa},to_publication_date:{wb}", params["filter"])
                o, n = _oa_pages(f2, search=None, log=log, state_dir=state_dir / f"{wa}_{wb}")
                out.extend(o); total += n or 0
            return out, total
        results = d.get("results") or []
        out.extend(results)
        if not results:
            nxt = None
        elif keyed:
            nxt = d["meta"].get("next_cursor")
        else:
            nxt = pos + 1 if len(out) < total else None
        if sp:
            with pp.open("a") as fh:
                fh.write(json.dumps({mode: pos, "next": nxt, "results": results}) + "\n")
            sp.write_text(json.dumps({"query": params["filter"], "mode": mode, "total": total,
                                      "next": nxt, "retrieved": len(out),
                                      "at": datetime.now(timezone.utc).isoformat(
                                          timespec="seconds")}, indent=1))
        pos = nxt
    return out, total


def _cr_pages(member, d0, log=print):
    params = with_contact({"filter": f"member:{member},from-pub-date:{d0}", "rows": 1000,
                           "cursor": "*"})
    out, total = [], None
    while True:
        time.sleep(0.5)
        m = fetch("https://api.crossref.org/works?" + urllib.parse.urlencode(params),
                  timeout=180)["message"]
        total = m["total-results"] if total is None else total
        items = m.get("items") or []
        out.extend(items)
        if not items or len(out) >= total:
            break
        params["cursor"] = m.get("next-cursor")
    return out, total


EP = "https://econpapers.repec.org/paper/{series}/{n}.htm"


def _demojibake(s):
    """EconPapers serves some UTF-8 text mis-labelled, so a hyphen arrives as 'â€‘'."""
    if s and ("â€" in s or "Ã" in s):
        try:
            return s.encode("cp1252").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            return s
    return s


def _ep_parse(page, n, series):
    title = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
    when = re.search(r"<b>Date:</b>\s*([\d-]+)", page)
    ab = re.search(r"<b>Abstract:</b>(.*?)</p>", page, re.S)
    clean = lambda m: _demojibake(html.unescape(" ".join(re.sub(r"<[^>]+>", " ", m.group(1)).split())))
    if not title:
        return None
    return {
        "id": f"{series}:{n}", "source_series": "cepr", "title": clean(title),
        "abstract": clean(ab) if ab else None, "date": when.group(1) if when else None,
        "doi": None, "venue": "CEPR Discussion Paper",
        "authors": [_demojibake(html.unescape(a)) for a in
                    re.findall(r'<meta name="citation_author" content="([^"]+)"', page)],
        "type": "working-paper", "url": EP.format(series=series, n=n),
    }


def download_econpapers(name, d0, refresh, offline, log=print):
    """Whole series by paper number, cached page by page so a long crawl can resume."""
    spec = SOURCES[name]
    cdir = CACHE / name
    cdir.mkdir(parents=True, exist_ok=True)
    pages = cdir / "pages.jsonl"
    seen = {}
    if pages.exists() and not refresh:
        for line in pages.open():
            r = json.loads(line)
            seen[r["n"]] = r
    if not offline:
        index = fetch(f"https://econpapers.repec.org/paper/{spec['series']}/", parse="text")
        latest = max(int(x) for x in re.findall(r'href="(\d+)\.htm"', index))
        todo = [n for n in range(spec["first_2022"], latest + 1) if n not in seen]
        log(f"   {name}: papers {spec['first_2022']}..{latest}; {len(todo):,} pages to fetch "
            f"(~{len(todo) * 1.3 / 60:.0f} min at one request per second)")
        with pages.open("a") as fh:
            for i, n in enumerate(todo, 1):
                time.sleep(1.0)
                try:
                    rec, status = _ep_parse(fetch(EP.format(series=spec["series"], n=n),
                                                  parse="text"), n, spec["series"]), 200
                except SourceError as e:        # a gap in the numbering answers 404
                    rec, status = None, str(e)[-12:]
                seen[n] = {"n": n, "status": status, "rec": rec}
                fh.write(json.dumps(seen[n], ensure_ascii=False) + "\n")
                if i % 500 == 0:
                    fh.flush()
                    log(f"   {name}: {i:,}/{len(todo):,}")
    recs = [r["rec"] for r in seen.values()
            if r["rec"] and (r["rec"]["date"] or "9999") >= f"{d0:%Y-%m}"]
    info = {"route": "econpapers", "date_from": str(d0), "expected": len(recs),
            "retrieved": len(recs), "pages_fetched": len(seen),
            "pages_without_a_paper": sum(1 for r in seen.values() if not r["rec"]),
            "with_abstract": sum(1 for r in recs if r["abstract"]),
            "harvested_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    (cdir / "manifest.json").write_text(json.dumps(info, indent=1))
    return recs, info


def download(name, d0, refresh, offline, log=print):
    """Whole series since d0, cached. Returns (records, info)."""
    spec = SOURCES[name]
    if spec["route"] == "econpapers":
        return download_econpapers(name, d0, refresh, offline, log)
    cdir = CACHE / name
    cdir.mkdir(parents=True, exist_ok=True)
    f, mpath = cdir / "all.jsonl", cdir / "manifest.json"
    man = json.loads(mpath.read_text()) if mpath.exists() else {}
    if f.exists() and man.get("date_from") == str(d0) and (offline or not refresh):
        recs = [json.loads(line) for line in f.open()]
        return recs, man
    if offline:
        raise SystemExit(f"--refine-only: {name} not cached; run without it")
    if spec["route"] == "openalex":
        raw, total = _oa_pages(f"{spec['filter']},from_publication_date:{d0}", log=log,
                               state_dir=cdir / "all.state")
        recs = [_oa_record(w, name) for w in raw]
        shutil.rmtree(cdir / "all.state", ignore_errors=True)
    else:
        raw, total = _cr_pages(spec["member"], d0, log=log)
        recs = [_cr_record(it, name) for it in raw]
    uniq = {r["id"]: r for r in recs}
    recs = list(uniq.values())
    with f.open("w") as fh:
        for r in recs:
            fh.write(json.dumps(r) + "\n")
    man = {"route": spec["route"], "date_from": str(d0), "expected": total,
           "retrieved": len(recs),
           "with_abstract": sum(1 for r in recs if r["abstract"]),
           "harvested_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    mpath.write_text(json.dumps(man, indent=1))
    flag = "   <-- SHORTFALL" if len(recs) < (total or 0) else ""
    log(f"   {name:<10} {len(recs):>7,} / {total:,}   "
        f"({man['with_abstract'] / max(len(recs), 1):.0%} with abstract){flag}")
    return recs, man


def engine_variant(name, variant, blocks, d0, refresh, offline, log=print):
    """SSRN: OpenAlex's own Boolean match on the full variant (full terms)."""
    spec = SOURCES[name]
    q = render_openalex(variant_groups(variant, blocks))[0]
    cdir = CACHE / name / "engine"
    cdir.mkdir(parents=True, exist_ok=True)
    import hashlib
    key = hashlib.sha1((q + str(d0)).encode()).hexdigest()[:12]
    f, mpath = cdir / f"{key}.jsonl", cdir / f"{key}.json"
    if f.exists() and (offline or not refresh):
        return [json.loads(line) for line in f.open()], json.loads(mpath.read_text())
    if offline:
        raise SystemExit(f"--refine-only: {name} {variant} not cached; run without it")
    filt = ",".join(x for x in (spec["filter"], f"from_publication_date:{d0}") if x)
    raw, total = _oa_pages(filt, search=q, log=log, state_dir=cdir / f"{key}.state")
    recs = list({r["id"]: r for r in (_oa_record(w, name) for w in raw)}.values())
    shutil.rmtree(cdir / f"{key}.state", ignore_errors=True)
    with f.open("w") as fh:
        for r in recs:
            fh.write(json.dumps(r) + "\n")
    info = {"route": "openalex_engine", "engine_query": q, "expected": total,
            "retrieved": len(recs), "with_abstract": sum(1 for r in recs if r["abstract"]),
            "harvested_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    mpath.write_text(json.dumps(info, indent=1))
    log(f"   {name:<10} {variant:<16} engine {len(recs):>6,} / {total:,}")
    return recs, info


# -------------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--variant")
    g.add_argument("--tier")
    ap.add_argument("--sources", default=",".join(SOURCES),
                    help=f"comma-separated; default all: {','.join(SOURCES)}")
    ap.add_argument("--date-to", help="window end (default: the frozen window, else today)")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--refine-only", action="store_true")
    ap.add_argument("--exclude", default="")
    ap.add_argument("--blocks")
    a = ap.parse_args()

    blocks = load_blocks(a.blocks)
    variants = ([a.variant] if a.variant else
                [k for k, v in blocks["variants"].items() if v.get("tier") == a.tier])
    fz = next((w for w in (frozen_window(v, blocks) for v in variants) if w), None)
    d0 = date.fromisoformat(fz[0] if fz else blocks["date_from"])
    d1 = date.fromisoformat(a.date_to or (fz[1] if fz else str(date.today())))
    exclude = [t.strip() for t in a.exclude.split(",") if t.strip()]
    names = [s.strip() for s in a.sources.split(",") if s.strip()]
    for n in names:
        if n not in SOURCES:
            print(f"unknown source {n!r}; scripted: {sorted(SOURCES)}; "
                  f"manual: {MANUAL}", file=sys.stderr)
            return 2

    try:
        run_sources(names, variants, blocks, d0, d1, exclude, a)
    except RateLimitError as e:
        print(f"\n{e}\nthe pages fetched so far are saved; rerun the same command "
              "after the reset to resume", file=sys.stderr)
        return 4
    print("\nnot scripted (manual):")
    for k, why in MANUAL.items():
        print(f"   {k:<14} {why}")
    return 0


def run_sources(names, variants, blocks, d0, d1, exclude, a):
    for n in names:
        print(f"\n######## {n}  ({SOURCES[n]['route']})")
        engine = SOURCES[n]["route"] == "openalex_engine"
        if not engine:
            records, info = download(n, d0, a.refresh, a.refine_only)
            records = [r for r in records if in_window(r, d1)]
            print(f"   {len(records):,} records since {d0}; "
                  f"{info['with_abstract']:,} with abstract")
        for v in variants:
            groups = variant_groups(v, blocks)
            if engine:
                records, info = engine_variant(n, v, blocks, d0, a.refresh, a.refine_only)
                records = [r for r in records if in_window(r, d1)]
            kept, _, _ = refine(records, groups, exclude)
            kept_ids = {r["id"] for r in kept}
            tech = [term_regex(t) for t in groups[0]]
            unverified = [dict(r, unverified_reason=(
                              "engine-matched; abstract withheld" if engine else
                              "no abstract; title matches technology row"))
                          for r in records
                          if not r["abstract"] and r["id"] not in kept_ids
                          and (engine or any(rx.search(r["title"]) for rx in tech))]
            store(n, v, blocks, records, {"series": n, **info}, d0, d1, exclude,
                  sort_key="date", unverified=unverified)


if __name__ == "__main__":
    sys.exit(main())
