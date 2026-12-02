#!/usr/bin/env python3
"""What the search would gain without its design terms: a screened sample (the user, 30 Nov 2026).

The Work experiments search asks for a technology term, a population term, an outcome term and a design term in the
title or abstract. A paper that describes its design in none of the listed words is never found (Daniotti et al.,
"Who is using AI to code?", is one). Stored search runs without the design block exist for arXiv, Semantic Scholar, SSRN
and the working-paper series (the sens_noD result files); this script takes the records they add to the pool, draws a
stratified random sample, has the abstract screener read it under the pool's approved prompt, and reports how many it
keeps, so that the choice between keeping, widening and dropping the design block rests on a measured yield.

    python3 -m scripts.screening.no_design_sample --draw [--n 300] [--seed 20261130]
    python3 -m scripts.screening.no_design_sample --screen [--live]       # five runs each, batch by default (half price)
    python3 -m scripts.screening.no_design_sample --score

    python3 -m scripts.screening.no_design_sample --draw --set wider      # every record of the wider-terms stratum
    python3 -m scripts.screening.no_design_sample --screen --set wider [--submit-only | --no-wait]
    python3 -m scripts.screening.no_design_sample --score --set wider

    python3 -m scripts.screening.no_design_sample --draw --set wide_sample [--n 300]   # a random sample of what T1.wide adds
    python3 -m scripts.screening.no_design_sample --screen --set wide_sample
    python3 -m scripts.screening.no_design_sample --score --set wide_sample

Strata: `wider`, the records a wider design block would catch (a bare "experiment" or "trial", quasi-experimental
vocabulary, or a stated estimate in percent; WIDER below), and `rest`. Half the sample from each; the overall rate
weights the strata by their size. Records without an abstract cannot be screened and are counted apart.

The sample decided the question (30 Nov 2026): 11 of 150 kept in the wider stratum, 5 of them with every criterion met;
4 of 150 in the rest, none with every criterion met. The design block is widened, not dropped: `--set wider` takes every
record of the wider stratum through the same screener (wider.jsonl, wider_results.csv, wider_summary.json, and
wider_kept.jsonl for the full-text stage). The sample's 150 runs are reused, the store being the same.

The widened block as a search (1 Dec 2026): blocks.json holds it as T1_D_design_wide and the variant T1.wide (the primary
variant with the design row widened), run through 1 Dec 2026 on every scripted source, OpenAlex among them, and written
as strings for Scopus and Web of Science (data/search/manual/README_T1_wide.md, exports under exports/T1_wide/). The frame
reads those runs after the no-design ones; `--draw --set wider` then holds the 5,371 screened on 30 Nov and what the
T1.wide runs add. With the two exports (Scopus 10,098 records after the exact filter, Web of Science 6,425; 531 and 59
of them new) that is 12,946 records with an abstract, all screened on 1 Dec 2026 after a random sample of 300
(`--set wide_sample`: 16 kept, 6 with every criterion met): 733 kept at the abstract, 153 with every criterion met.
Of the 12,946, 740 are returned by the original query too (80 kept), 423 of them dated after the pool's window, which
ended on 4 Oct 2026. The whole set: 18,317 screened, 1,120 kept (wider_kept.jsonl), 279 with every criterion met;
16 of the kept are another version of a pool record or of another kept record (wider_kept_versions.csv).

Everything lives under screening/scopes/no_design/: the frame's counts and the sample (sample.jsonl), the screener's
runs (llm/), the result (results.csv, summary.json). The sample's records are not in the pool: the screener is handed
them directly, and nothing is written to decisions.jsonl, the queues or the pool. The decision rule is the pool's
(evaluate.record_decision: kept unless a criterion is false in every run; the abstract's sample-size gate applies).
"""
import argparse
import csv
import hashlib
import html
import json
import math
import os
import random
import re
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCOPE = ROOT / "screening" / "scopes" / "no_design"
if __name__ == "__main__" or os.environ.get("NO_DESIGN_SCOPE"):
    os.environ["SCREENING_DIR"] = str(SCOPE)                      # the runs under the scope's folder, the prompt from its prompts/
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT))
    __package__ = "scripts.screening"

RESULTS = ROOT / "data" / "search" / "results"
POOLS = ROOT / "data" / "abstracts"
PROMPT = "t1v0"                                                   # the prompt the Work experiments pool was screened with
WIDER = {
    "experiment or trial": r"\bexperiment(s|al|ally)?\b|\btrial(s)?\b|\bRCT(s)?\b|A/B test|between[- ]subjects?|within[- ]subjects?|control condition|controlled study",
    "quasi-experimental": r"causal|instrumental variable|regression discontinuity|event[- ]study|synthetic control|propensity score|fixed effects|panel data|before and after|\bban(ned)?\b|roll-?out|staggered|exogenous|matched sample|matching",
    "a stated estimate": r"\b(we|I) (estimate|find|show|document)\b[^.]{0,200}\b\d+(\.\d+)?\s?(%|percent|percentage points?)",
}
nt = lambda t: re.sub(r"[^a-z0-9]", "", (t or "").lower())[:90]
nd = lambda d: (d or "").lower().replace("https://doi.org/", "").strip()


def ax(r):
    a = str(r.get("arxiv_id") or "")
    if a and a != "None":
        return a
    m = re.search(r"arxiv\.(\d{4}\.\d{4,5})", nd(r.get("doi")))
    return m.group(1) if m else ""


WIDE_VARIANT = "T1.wide"                                           # blocks.json: the primary variant with its design row widened
MANUAL_SOURCES = ("scopus", "wos")                                 # hand exports (import_manual), read after the scripted sources
BY_TERMS = "the search's design terms"                             # a record of a T1.wide run that none of the patterns above matches


def frame():
    """The unique records the no-design runs and the runs of the widened variant return that the Work experiments pool does
    not hold (by DOI, arXiv id or title), each with the wider terms it matches; and how many each source's latest run of
    either kind returned. The no-design runs come first, so a record screened on 30 Nov 2026 keeps its id and its stratum;
    a run of T1.wide (1 Dec 2026: every scripted source through that day, and the Scopus and Web of Science exports) adds
    what it alone returns. Its records matched the widened design row in the search, so all of them belong to the wider
    stratum: one that no pattern matches was found through the primary design terms (published after the pool's window,
    or indexed since) and is marked as such."""
    have_d, have_a, have_t = set(), set(), set()
    for name in ("pool.jsonl", "pool_dropped.jsonl", "pool_excluded.jsonl", "pool_no_abstract.jsonl"):
        f = POOLS / name
        if not f.exists():
            continue
        for line in f.open(encoding="utf-8"):
            r = json.loads(line)
            if r.get("retrieved_by") and "T1" not in r["retrieved_by"]:
                continue
            for d in (r.get("dois") or [r.get("doi")]):
                if d:
                    have_d.add(nd(d))
            if ax(r):
                have_a.add(ax(r))
            have_t.add(nt(r.get("title")))
    runs = []
    for kind, variant in (("no_design", "T1.sens_noD"), ("wide", WIDE_VARIANT)):
        latest = {}
        for f in sorted(RESULTS.glob(f"*_{variant}_*.json")):
            latest[f.name.split("_T1.")[0]] = f
        runs += [(kind, src, f) for src, f in sorted(latest.items(), key=lambda x: (x[0] in MANUAL_SOURCES, x[0]))]   # exports last: ids stay
    seen_d, seen_a, seen_t, out, returned = {}, {}, {}, [], Counter()   # key -> position in `out` of the record first seen under it

    def stratum(text, kind):
        wider = [k for k, p in WIDER.items() if re.search(p, text, re.I)]
        return wider or ([BY_TERMS] if kind == "wide" else [])
    for kind, src, f in runs:
        d = json.loads(f.read_text(encoding="utf-8"))
        for r in d["records"] + d.get("unverified", []):
            returned[src if kind == "no_design" else f"{src} (widened)"] += 1
            t, dd, a = nt(r.get("title")), nd(r.get("doi")), ax(r)
            if not t and kind == "wide":                            # a title in another script leaves no key: the title itself, so that
                t = "raw:" + " ".join((r.get("title") or "").lower().split())   # such records do not all share one id (1 Dec 2026)
            if (dd and dd in have_d) or (a and a in have_a) or (t and t in have_t):
                continue
            ab = " ".join((r.get("abstract") or "").split())
            first = seen_d.get(dd) if dd else None
            first = first if first is not None else (seen_a.get(a) if a else None)
            first = first if first is not None else (seen_t.get(t) if t else None)
            if first is not None:                                   # the same work from another source: it may hold the abstract
                o = out[first]                                      # the first one lacks (1 Dec 2026); the id stays the first one's
                if len(o["abstract"]) < 200 <= len(ab):
                    o.update(abstract=ab, abstract_from=f"{src} ({'widened' if kind == 'wide' else 'no design'})",
                             wider=stratum(f"{o['title']} {ab}", kind))
                continue
            for key, table in ((dd, seen_d), (a, seen_a), (t, seen_t)):
                if key:
                    table[key] = len(out)
            out.append({"record_id": "nd" + hashlib.sha1((dd or a or t).encode()).hexdigest()[:10], "source": src, "run": kind, "title": r.get("title") or "",
                        "abstract": ab, "doi": r.get("doi") if str(r.get("doi")) != "None" else None,
                        "arxiv_id": a or None, "date": str(r.get("date") or r.get("published") or r.get("year") or ""),
                        "wider": stratum(f"{r.get('title') or ''} {ab}", kind) if (ab.strip() or kind == "no_design") else []})
    apply_recovered(out)
    return out, dict(returned)


BACKFILL = SCOPE / "abstract_backfill.json"                        # this scope's answers; the pool's cache is read, never written


def backfill_keys(r):
    """The keys a record's recovered abstract is stored under: its DOI, then its title (as the pool builder's cache)."""
    from .build_pool import norm_title
    return [k for k in (nd(r.get("doi")), "title:" + norm_title(r["title"]) if norm_title(r["title"]) else "") if k]


def recovered_cache():
    cache = {}
    for f in (POOLS / "abstract_backfill.json", BACKFILL):          # the scope's own answer wins
        if f.exists():
            for k, v in json.loads(f.read_text(encoding="utf-8")).items():
                if (v or {}).get("abstract") or k not in cache:
                    cache[k] = v
    return cache


def apply_recovered(out):
    """Give a record without an abstract the one recovered for it (--backfill), if title and abstract then satisfy the
    widened variant exactly: such a record belongs to the wider stratum. One whose recovered abstract fails the terms is
    not a result of the search; it is marked and stays unscreened."""
    cache = recovered_cache()
    cand = []
    for r in out:
        if len(r["abstract"]) >= 200:
            continue
        hit = next((cache[k] for k in backfill_keys(r) if (cache.get(k) or {}).get("abstract") and len(cache[k]["abstract"]) >= 200), None)
        if hit:
            cand.append((r, hit))
    if not cand:
        return
    from ..search.localfilter import refine
    from ..search.render import load_blocks, variant_groups
    groups = variant_groups(WIDE_VARIANT, load_blocks())
    passed = {x["record_id"] for x in refine([{"record_id": r["record_id"], "title": r["title"], "abstract": h["abstract"]} for r, h in cand], groups)[0]}
    for r, h in cand:
        if r["record_id"] in passed:
            ab = " ".join(h["abstract"].split())
            wider = [k for k, p in WIDER.items() if re.search(p, f"{r['title']} {ab}", re.I)] or [BY_TERMS]
            r.update(abstract=ab, abstract_from=f"recovered ({h.get('via')})", wider=wider)
        else:
            r["recovered_abstract_fails_terms"] = True


def backfill(a):
    """Recover abstracts for the frame's records that have none (the user, 1 Dec 2026), by the routes the pool builder used:
    Semantic Scholar by DOI (500 a request), Crossref by DOI, the DOI's landing page (its citation_abstract or description
    tag; through fetch_pdfs.get, so a host's robots.txt is honoured and SSRN, CEPR and Brookings are not asked), and a
    near-identical title match on Semantic Scholar. Every answer, a miss too, is kept in abstract_backfill.json under the
    scope; --routes picks the routes, and a rerun asks only what has no answer yet for that route."""
    import urllib.error
    import urllib.request
    from datetime import datetime, timezone
    from . import build_pool as B
    from . import fetch_pdfs as F
    routes = [x.strip() for x in a.routes.split(",") if x.strip()]
    recs, _ = frame()
    todo = [r for r in recs if len(r["abstract"]) < 200 and not r.get("recovered_abstract_fails_terms")]
    own = json.loads(BACKFILL.read_text(encoding="utf-8")) if BACKFILL.exists() else {}
    print(f"{len(todo):,} records without a usable abstract; {sum(1 for r in todo if r.get('doi')):,} with a DOI; routes: {routes}")

    def entry(key):
        return own.setdefault(key, {"abstract": None, "via": None, "status": [], "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})

    def tried(key, route):
        return any(x.startswith(route + ":") for x in (own.get(key) or {}).get("status", []))

    def answered(key, route):                                       # the service gave an answer (a hit or none); a failed request (a timeout, a 429) is asked again
        return any(x in (route + ":hit", route + ":none") for x in (own.get(key) or {}).get("status", []))

    def done(key):
        return bool((own.get(key) or {}).get("abstract"))

    def save():                                                     # in one step, so that a frame read meanwhile never sees half a file
        tmp = BACKFILL.with_suffix(".tmp")
        tmp.write_text(json.dumps(own, indent=1, ensure_ascii=False), encoding="utf-8")
        os.replace(tmp, BACKFILL)
    dois = sorted({nd(r["doi"]) for r in todo if r.get("doi")})
    if "s2_doi" in routes:
        ask = [d for d in dois if not done(d) and not tried(d, "s2_doi_batch")]
        for i in range(0, len(ask), 500):
            chunk, res = ask[i:i + 500], None
            for attempt in range(6):
                try:
                    req = urllib.request.Request("https://api.semanticscholar.org/graph/v1/paper/batch?fields=title,abstract", method="POST",
                                                 data=json.dumps({"ids": [f"DOI:{d}" for d in chunk]}).encode(),
                                                 headers={"User-Agent": B.UA, "Content-Type": "application/json"})
                    res = json.loads(urllib.request.urlopen(req, timeout=120).read()); break
                except urllib.error.HTTPError as e:
                    if e.code != 429 or attempt == 5:
                        print(f"   s2 DOI batch: HTTP {e.code}; {len(chunk)} DOIs not asked"); break
                    time.sleep(30)
                except Exception as e:  # noqa: BLE001
                    print(f"   s2 DOI batch: {type(e).__name__}; {len(chunk)} DOIs not asked"); break
            if res is None:
                continue
            hits = 0
            for d, x in zip(chunk, res):
                ab = " ".join(((x or {}).get("abstract") or "").split())
                e = entry(d); e["status"].append(f"s2_doi_batch:{'hit' if ab else 'none'}")
                if ab:
                    e.update(abstract=ab, via="s2_doi_batch"); hits += 1
            print(f"   s2 DOI batch: {hits} of {len(chunk)} filled", flush=True); save(); time.sleep(3)
    for route, fn in (("crossref", B._crossref), ("landing_meta", None)):
        if route not in routes:
            continue
        ask = [d for d in dois if not done(d) and not tried(d, route) and not (route == "landing_meta" and d.startswith(F.BLOCKED_DOI))]
        hits = 0
        for i, d in enumerate(ask, 1):
            e = entry(d)
            try:
                if route == "crossref":
                    ab = fn(d); time.sleep(0.15)
                else:
                    body = F.get("https://doi.org/" + d, accept="text/html")[0].decode("utf-8", "replace")
                    ab = next((html.unescape(" ".join(m.group(1).split())) for m in (re.search(p, body, re.I | re.S) for p in B.META) if m), None)
                e["status"].append(f"{route}:{'hit' if ab else 'none'}")
                if ab:
                    e.update(abstract=ab, via=route); hits += 1
            except F.Refused as ex:
                e["status"].append(f"{route}:refused {ex}")
            except Exception as ex:  # noqa: BLE001 — record and move on
                e["status"].append(f"{route}:{getattr(ex, 'code', type(ex).__name__)}")
            if i % 100 == 0:
                save(); print(f"   {route}: {i:,}/{len(ask):,}, {hits:,} filled", flush=True)
        save(); print(f"   {route}: {hits:,} of {len(ask):,} filled", flush=True)
    if "s2_title" in routes:
        ask = [r for r in todo if not any(done(k) for k in backfill_keys(r)) and B.norm_title(r["title"]) and not answered("title:" + B.norm_title(r["title"]), "s2_title_match")]
        hits = 0
        for i, r in enumerate(ask, 1):
            e = entry("title:" + B.norm_title(r["title"]))
            try:
                ab = B._s2_title(r["title"])
                e["status"].append(f"s2_title_match:{'hit' if ab else 'none'}")
                if ab:
                    e.update(abstract=ab, via="s2_title_match"); hits += 1
            except Exception as ex:  # noqa: BLE001
                e["status"].append(f"s2_title_match:{getattr(ex, 'code', type(ex).__name__)}")
            time.sleep(1.5)
            if i % 50 == 0:
                save(); print(f"   s2 title match: {i:,}/{len(ask):,}, {hits:,} filled", flush=True)
        save(); print(f"   s2 title match: {hits:,} of {len(ask):,} filled", flush=True)
    recs, _ = frame()
    got = [r for r in recs if str(r.get("abstract_from", "")).startswith("recovered")]
    print(f"recovered and satisfying the widened terms: {len(got):,} ({dict(Counter(r['abstract_from'] for r in got))}); "
          f"recovered but failing the terms: {sum(1 for r in recs if r.get('recovered_abstract_fails_terms')):,}; "
          f"still without an abstract: {sum(1 for r in recs if len(r['abstract']) < 200 and not r.get('recovered_abstract_fails_terms')):,}")
    return 0


def draw(a):
    recs, returned = frame()
    recs = [r for r in recs if r["run"] == "no_design"]             # the sample of 30 Nov 2026 is of the no-design runs alone
    returned = {k: v for k, v in returned.items() if not k.endswith("(widened)")}
    with_ab = [r for r in recs if len(r["abstract"]) >= 200]
    strata = {"wider": [r for r in with_ab if r["wider"]], "rest": [r for r in with_ab if not r["wider"]]}
    rng = random.Random(a.seed)
    picked = []
    for name, rs in strata.items():
        for r in rng.sample(sorted(rs, key=lambda r: r["record_id"]), min(a.n // 2, len(rs))):
            picked.append({**r, "stratum": name, "retrieved_by": ["T1"], "matched": {"T1": None}, "abstract_source": "search"})
    assert len({r["record_id"] for r in picked}) == len(picked)
    SCOPE.mkdir(parents=True, exist_ok=True)
    with (SCOPE / "sample.jsonl").open("w", encoding="utf-8") as f:
        for r in picked:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    (SCOPE / "sample_ids.txt").write_text("\n".join(r["record_id"] for r in picked) + "\n")
    meta = {"seed": a.seed, "returned_by_source": returned, "new_unique": len(recs), "without_an_abstract": len(recs) - len(with_ab),
            "strata": {k: len(v) for k, v in strata.items()}, "sampled": dict(Counter(r["stratum"] for r in picked)),
            "wider_terms": {k: sum(1 for r in with_ab if k in r["wider"]) for k in WIDER}}
    (SCOPE / "frame.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    (SCOPE / "prompts").mkdir(exist_ok=True)                        # the pool's prompt, as it was applied, under the scope
    for name in (f"{PROMPT}.md", "versions.jsonl"):
        src = ROOT / "screening" / "abstract" / "prompts" / name
        if src.exists() and not (SCOPE / "prompts" / name).exists():
            (SCOPE / "prompts" / name).write_bytes(src.read_bytes())
    print(json.dumps(meta, indent=1))
    return 0


def draw_wider(a):
    """Every record of the wider-terms stratum with an abstract: the set the widened design block adds to the search."""
    recs, _ = frame()
    rs = sorted((r for r in recs if len(r["abstract"]) >= 200 and r["wider"]), key=lambda r: r["record_id"])
    assert len({r["record_id"] for r in rs}) == len(rs)
    with (SCOPE / "wider.jsonl").open("w", encoding="utf-8") as f:
        for r in rs:
            f.write(json.dumps({**r, "stratum": "wider", "retrieved_by": ["T1"], "matched": {"T1": None}, "abstract_source": "search"}, ensure_ascii=False) + "\n")
    (SCOPE / "wider_ids.txt").write_text("\n".join(r["record_id"] for r in rs) + "\n")
    print(f"{len(rs):,} records in the wider-terms stratum -> {SCOPE / 'wider.jsonl'}; by source {dict(Counter(r['source'] for r in rs))}; "
          f"by run {dict(Counter(r['run'] for r in rs))}")
    return 0


def draw_wide_sample(a):
    """A simple random sample of what the T1.wide runs add beyond the no-design frame (records with an abstract), to learn
    how many of them the abstract screener keeps before all of them are screened (the user, 1 Dec 2026)."""
    recs, _ = frame()
    rs = sorted((r for r in recs if r["run"] == "wide" and len(r["abstract"]) >= 200), key=lambda r: r["record_id"])
    picked = random.Random(a.seed).sample(rs, min(a.n, len(rs)))
    with (SCOPE / "wide_sample.jsonl").open("w", encoding="utf-8") as f:
        for r in picked:
            f.write(json.dumps({**r, "stratum": "wide", "retrieved_by": ["T1"], "matched": {"T1": None}, "abstract_source": "search"}, ensure_ascii=False) + "\n")
    (SCOPE / "wide_sample_ids.txt").write_text("\n".join(r["record_id"] for r in picked) + "\n")
    meta = {"seed": a.seed, "frame": len(rs), "frame_by_source": dict(Counter(r["source"] for r in rs).most_common()), "sampled": len(picked),
            "sampled_by_source": dict(Counter(r["source"] for r in picked).most_common())}
    (SCOPE / "wide_sample_frame.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    print(json.dumps(meta, indent=1))
    return 0


def score_wide_sample(a):
    """The sample of the T1.wide records as screened: the share kept, with its interval, and what that means for the frame;
    split by whether the original query (the primary design terms) returns the record, by source, and by year."""
    from . import evaluate as E
    from .llm_screen import MODEL, request_hash, schema_for
    from .prompts import load_prompt
    from ..search.localfilter import refine
    from ..search.render import load_blocks, variant_groups
    pool = sample("wide_sample")
    meta = json.loads((SCOPE / "wide_sample_frame.json").read_text())
    prompt = load_prompt(PROMPT, check=False)
    store = SCOPE / "llm" / f"{request_hash(prompt['text'], schema_for(prompt.get('tiers')))}_{MODEL}_default"
    dec = E.load_decisions(store)
    primary = {r["record_id"] for r in refine(list(pool.values()), variant_groups("T1.primary", load_blocks()))[0]}
    rows = []
    for rid, r in pool.items():
        d = dec.get(rid)
        if not d:
            continue
        v = d["decision"]["verdicts"].get("T1")
        rows.append({"record_id": rid, "source": r["source"], "original_query": int(rid in primary), "wider": "; ".join(r["wider"]), "verdict": v,
                     "kept": int(not d["decision"]["excluded"]), "reason": (d["decision"]["reasons"] or {}).get("T1") or "", "t1_n": d.get("t1_n"),
                     "date": r.get("date") or "", "doi": r.get("doi") or "", "title": r["title"]})
    if not rows:
        print("nothing screened yet"); return 1
    with (SCOPE / "wide_sample_results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(sorted(rows, key=lambda r: (-r["kept"], r["verdict"] or "", r["title"])))
    N_frame, n = meta["frame"], len(rows)

    def part(rs):
        k, inc = sum(r["kept"] for r in rs), sum(r["verdict"] == "include" for r in rs)
        lo, hi = wilson(k, len(rs)); ilo, ihi = wilson(inc, len(rs))
        return {"screened": len(rs), "kept": k, "kept_share": k / len(rs) if rs else None, "kept_interval": [lo, hi],
                "all_criteria_met": inc, "all_criteria_met_share": inc / len(rs) if rs else None, "all_criteria_met_interval": [ilo, ihi]}
    allp = part(rows)
    out = {"prompt": PROMPT, "frame": N_frame, "sampled": meta["sampled"], **allp,
           "expected_kept_in_frame": allp["kept_share"] * N_frame, "expected_kept_interval": [x * N_frame for x in allp["kept_interval"]],
           "expected_all_criteria_met_in_frame": allp["all_criteria_met_share"] * N_frame,
           "expected_all_criteria_met_interval": [x * N_frame for x in allp["all_criteria_met_interval"]],
           "excluded_for": dict(Counter(r["reason"] for r in rows if not r["kept"]).most_common()),
           "by_original_query": {name: part([r for r in rows if r["original_query"] == flag]) for name, flag in (("returned by the original query", 1), ("only by the wider terms", 0))},
           "by_source": {s: part([r for r in rows if r["source"] == s]) for s in sorted({r["source"] for r in rows})},
           "by_year": {y: part([r for r in rows if str(r["date"])[:4] == y]) for y in sorted({str(r["date"])[:4] for r in rows})}}
    (SCOPE / "wide_sample_summary.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    for r in rows:
        if r["kept"]:
            print(f"   kept {r['verdict']:9s} [{r['source']}{', original query' if r['original_query'] else ''}] n {r['t1_n']} | {r['title'][:105]}")
    return 0


def sample(name="sample"):
    return {json.loads(l)["record_id"]: json.loads(l) for l in (SCOPE / f"{name}.jsonl").open(encoding="utf-8")}


def screen(a):
    from . import llm_screen as L
    pool = sample(a.set)
    L.load_pool = lambda path=None: pool                           # the set's records stand in for the pool
    argv = ["llm_screen", "--prompt", PROMPT, "--ids", str(SCOPE / f"{a.set}_ids.txt"), "--runs", "5", "--effort", "default", "--no-check", "--yes"]
    if not a.live:
        argv.append("--batch")
    for flag in ("submit_only", "no_wait", "estimate"):
        if getattr(a, flag):
            argv.append("--" + flag.replace("_", "-"))
    sys.argv = argv
    return L.main()


def wilson(k, n, z=1.959964):
    if not n:
        return (None, None)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


def kept_versions(kept_recs, overlap=0.5):
    """Kept records that are another version of a record of the pool or of another kept record: the frame matches on DOI,
    arXiv id and title, so a preprint and its publication under a changed title both pass. Here two records are one work
    when their abstracts share at least half of their six-word sequences; a version whose abstract was rewritten is not
    caught and is left to the full-text stage. Written to wider_kept_versions.csv; nothing is removed."""
    tok = lambda t: re.findall(r"[a-z0-9]+", (t or "").lower())

    def shingles(text, k=6):
        t = tok(text)
        return {hash(" ".join(t[i:i + k])) for i in range(max(len(t) - k + 1, 0))}
    items = [("kept", r["record_id"], r["title"], r["abstract"]) for r in kept_recs]
    f = POOLS / "pool.jsonl"
    if f.exists():
        for line in f.open(encoding="utf-8"):
            r = json.loads(line)
            if "T1" in (r.get("retrieved_by") or []) and len(r.get("abstract") or "") >= 200:
                items.append(("pool", r["record_id"], r.get("title") or "", r["abstract"]))
    sh = [shingles(x[3]) for x in items]
    index = {}
    for i, hs in enumerate(sh):
        for h in hs:
            index.setdefault(h, []).append(i)
    n, rows = len(kept_recs), []
    for i in range(n):
        cnt = Counter(j for h in sh[i] for j in index[h] if j != i)
        for j, c in cnt.items():
            jac = c / max(len(sh[i] | sh[j]), 1)
            if jac >= overlap and (j >= n or j > i):
                a_, b_ = (i, j) if j >= n else (j, i)                # of two kept records the later one is listed as the version
                rows.append([items[a_][1], items[a_][2], items[b_][0], items[b_][1], items[b_][2], round(jac, 3)])
    with (SCOPE / "wider_kept_versions.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["record_id", "title", "same_abstract_as", "other_record_id", "other_title", "abstract_overlap"])
        w.writerows(sorted(rows))
    return {r[0] for r in rows}


def score_wider(a):
    """The whole wider stratum as screened: a count, not an estimate. Kept records go to wider_kept.jsonl for the full text."""
    from . import evaluate as E
    from .llm_screen import MODEL, request_hash, schema_for
    from .prompts import load_prompt
    pool = sample("wider")
    prompt = load_prompt(PROMPT, check=False)
    store = SCOPE / "llm" / f"{request_hash(prompt['text'], schema_for(prompt.get('tiers')))}_{MODEL}_default"
    dec = E.load_decisions(store)
    rows, c, kept_recs = [], Counter(), []
    for rid, r in pool.items():
        d = dec.get(rid)
        if not d:
            c["not screened"] += 1; continue
        v = d["decision"]["verdicts"].get("T1"); kept = not d["decision"]["excluded"]
        c["screened"] += 1; c["kept"] += kept; c["include"] += v == "include"; c["runs"] += d.get("n_runs") or 0
        if kept:
            kept_recs.append({**r, "verdict": v, "t1_n": d.get("t1_n")})
        rows.append({"record_id": rid, "wider": "; ".join(r["wider"]), "source": r["source"], "run": r.get("run") or "no_design", "verdict": v, "kept": int(kept),
                     "reason": (d["decision"]["reasons"] or {}).get("T1") or "", "t1_n": d.get("t1_n"), "doi": r.get("doi") or "", "arxiv_id": r.get("arxiv_id") or "",
                     "date": r.get("date") or "", "title": r["title"]})
    if not rows:
        print("nothing screened yet"); return 1
    with (SCOPE / "wider_results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(sorted(rows, key=lambda r: (-r["kept"], r["verdict"] or "", r["title"])))
    with (SCOPE / "wider_kept.jsonl").open("w", encoding="utf-8") as f:
        for r in sorted(kept_recs, key=lambda r: r["record_id"]):
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    (SCOPE / "wider_kept_ids.txt").write_text("\n".join(sorted(r["record_id"] for r in kept_recs)) + "\n")
    versions = kept_versions(sorted(kept_recs, key=lambda r: r["record_id"]))
    out = {"prompt": PROMPT, "in_stratum": len(pool), "screened": c["screened"], "not_screened": c["not screened"], "kept": c["kept"],
           "kept_all_criteria_met": c["include"], "excluded": c["screened"] - c["kept"],
           "kept_another_version_of_a_pool_or_kept_record": len(versions),
           "kept_another_version_with_all_criteria_met": sum(1 for r in kept_recs if r["record_id"] in versions and r["verdict"] == "include"),
           "excluded_for": dict(Counter(r["reason"] for r in rows if not r["kept"]).most_common()),
           "kept_by_source": dict(Counter(r["source"] for r in rows if r["kept"]).most_common()),
           "kept_by_wider_term": {k: sum(1 for r in rows if r["kept"] and k in r["wider"]) for k in (*WIDER, BY_TERMS)},
           "screened_by_wider_term": {k: sum(1 for r in rows if k in r["wider"]) for k in (*WIDER, BY_TERMS)},
           "screened_by_run": dict(Counter(r["run"] for r in rows)), "kept_by_run": dict(Counter(r["run"] for r in rows if r["kept"]))}
    (SCOPE / "wider_summary.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


def score(a):
    from . import evaluate as E
    from .llm_screen import MODEL, request_hash, schema_for
    from .prompts import load_prompt
    pool = sample(); meta = json.loads((SCOPE / "frame.json").read_text())
    prompt = load_prompt(PROMPT, check=False)
    store = SCOPE / "llm" / f"{request_hash(prompt['text'], schema_for(prompt.get('tiers')))}_{MODEL}_default"
    dec = E.load_decisions(store)
    rows, by = [], {"wider": Counter(), "rest": Counter()}
    for rid, r in pool.items():
        d = dec.get(rid)
        if not d:
            by[r["stratum"]]["not screened"] += 1; continue
        v = d["decision"]["verdicts"].get("T1"); kept = not d["decision"]["excluded"]
        by[r["stratum"]]["screened"] += 1; by[r["stratum"]]["kept"] += kept; by[r["stratum"]]["include"] += v == "include"
        rows.append({"record_id": rid, "stratum": r["stratum"], "wider": "; ".join(r["wider"]), "source": r["source"], "verdict": v, "kept": int(kept),
                     "reason": (d["decision"]["reasons"] or {}).get("T1") or "", "t1_n": d.get("t1_n"), "doi": r.get("doi") or "", "arxiv_id": r.get("arxiv_id") or "", "title": r["title"]})
    with (SCOPE / "results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(sorted(rows, key=lambda r: (-r["kept"], r["stratum"], r["title"])))
    out = {"prompt": PROMPT, "strata": {}}
    est = est_inc = 0.0
    for s in ("wider", "rest"):
        c = by[s]; n, k = c["screened"], c["kept"]; N = meta["strata"][s]; lo, hi = wilson(k, n)
        out["strata"][s] = {"in_frame": N, "screened": n, "kept": k, "kept_all_criteria_met": c["include"], "rate": k / n if n else None, "low": lo, "high": hi,
                            "expected_kept_in_frame": N * k / n if n else None, "expected_low": N * lo if n else None, "expected_high": N * hi if n else None}
        est += N * k / n if n else 0; est_inc += N * c["include"] / n if n else 0
        print(f"{s:6s}: {N:,} records with an abstract; {n} screened, {k} kept ({c['include']} with every criterion met) -> {100 * k / n:.1f}% [{100 * lo:.1f}, {100 * hi:.1f}]; about {N * k / n:,.0f} kept in the stratum [{N * lo:,.0f}, {N * hi:,.0f}]")
    N_all = sum(meta["strata"].values())
    out.update({"expected_kept": est, "expected_kept_all_criteria_met": est_inc, "frame_with_abstract": N_all, "frame_without_abstract": meta["without_an_abstract"],
                "share_of_expected_kept_in_wider": out["strata"]["wider"]["expected_kept_in_frame"] / est if est else None})
    (SCOPE / "summary.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"all {N_all:,} records with an abstract: about {est:,.0f} would be kept at the abstract ({est_inc:,.0f} with every criterion met), "
          f"{100 * out['share_of_expected_kept_in_wider']:.0f}% of them in the wider-terms stratum" if est else "nothing kept in the sample")
    print("reasons for exclusion:", dict(Counter(r["reason"] for r in rows if not r["kept"]).most_common()))
    for r in rows:
        if r["kept"]:
            print(f"   kept [{r['stratum']}] {r['verdict']:9s} n {r['t1_n']} | {r['title'][:110]}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", action="store_true"); ap.add_argument("--screen", action="store_true"); ap.add_argument("--score", action="store_true")
    ap.add_argument("--backfill", action="store_true", help="recover abstracts for the frame's records that have none")
    ap.add_argument("--routes", default="s2_doi,crossref,landing_meta,s2_title", help="the recovery routes of --backfill, in this order")
    ap.add_argument("--n", type=int, default=300); ap.add_argument("--seed", type=int, default=20261130); ap.add_argument("--live", action="store_true")
    ap.add_argument("--set", choices=["sample", "wider", "wide_sample"], default="sample",
                    help="the stratified sample, every record of the wider-terms stratum, or a random sample of what the T1.wide runs add")
    ap.add_argument("--submit-only", action="store_true"); ap.add_argument("--no-wait", action="store_true"); ap.add_argument("--estimate", action="store_true")
    a = ap.parse_args()
    if a.backfill:
        return backfill(a)
    if a.draw:
        return draw_wide_sample(a) if a.set == "wide_sample" else draw_wider(a) if a.set == "wider" else draw(a)
    if a.screen:
        return screen(a)
    if a.score:
        return score_wide_sample(a) if a.set == "wide_sample" else score_wider(a) if a.set == "wider" else score(a)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
