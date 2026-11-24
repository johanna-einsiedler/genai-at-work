#!/usr/bin/env python3
"""Paper identity: the same paper under two record ids, found from titles and abstracts.

    python3 -m scripts.screening.identity                 # report on data/abstracts/pool.jsonl
    python3 -m scripts.screening.identity --apply         # merge duplicates in the pool files

The pool build links records that share a DOI or an arXiv id, or whose normalised titles are
identical. That misses versions of one paper whose title or DOI changed (a preprint and its
journal article, a retitled revision) and it merges different papers that share a generic
title ("Editorial", "Interviews"). This step runs after the abstracts are in and decides from
two similarities: the title similarity (difflib ratio of the normalised titles, 0 to 1) and
the abstract similarity (Jaccard index of the two token sets). The rule, with the thresholds
below:

  same DOI or arXiv id                                         -> the same paper
  abstract Jaccard >= 0.5                                      -> the same paper (a version,
                                                                  retitled or translated)
  title similarity >= 0.9 and abstract Jaccard >= 0.3          -> the same paper
  no abstract on one side: identical normalised titles         -> the same paper
  anything else                                                -> different papers

Borderline pairs (a near-identical title with abstracts sharing 0.2 to 0.3, or a title similarity
of 0.6 to 0.9 with abstracts sharing 0.3 to 0.5) are kept apart and listed in
screening/abstract/identity_borderline.csv for information: a duplicate that survives is read
twice at full text and caught there, which costs a reading and loses nothing. In the pool, unrelated abstracts never exceed a Jaccard of about 0.2, versions of one paper rarely
fall below 0.3, and similar titles with little abstract overlap are different papers on the same
topic (the bulk of the near pairs), so the thresholds sit in the gaps. Candidate pairs come from an inverted
index on rare title and abstract tokens, so the step runs in seconds on ten thousand records.

Of a group of duplicates the record kept is, in this order: one already labelled or screened
(so decisions carry over), one with a DOI, one with an abstract, the latest, the smallest id.
The others are folded into it (ids, DOIs, sources, tiers, venues) and go to the dropped files
with the reason "duplicate of <id>". A carried-forward record whose abstract changes between
updates by more than the same Jaccard margin is screened again (see build_pool.py).
"""

import argparse
import csv
import difflib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACTS  # noqa: E402
from .common import SCREEN, read_csv  # noqa: E402

TITLE_SAME, TITLE_NEAR = 0.9, 0.6
ABS_SAME, ABS_DIFF, ABS_RETITLED = 0.3, 0.2, 0.5
RESCREEN_BELOW = 0.8          # a carried-forward record whose abstract moved below this is screened again
BORDERLINE = ABSTRACTS / "identity_borderline.csv"
SCREENERS = [("t1v0", "gemini-3.1-pro-preview", "default"), ("t3v0", "gemini-3.1-pro-preview", "default")]
STOP = {"the", "and", "for", "with", "that", "this", "from", "are", "was", "were", "our", "their",
        "study", "studies", "results", "using", "based", "between", "into", "than", "also", "these",
        "which", "have", "has", "not", "but", "its", "can", "may", "more", "two", "one", "all", "both"}


def norm_text(t):
    t = unicodedata.normalize("NFKD", t or "").lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", t)).strip()


def norm_title_key(t):
    return re.sub(r"[^a-z0-9]", "", norm_text(t))[:90]


def tokens(t, min_len=3):
    return {w for w in norm_text(t).split() if len(w) >= min_len and w not in STOP}


def title_sim(a, b):
    return difflib.SequenceMatcher(None, norm_text(a), norm_text(b)).ratio()


def jaccard(A, B):
    return len(A & B) / len(A | B) if (A or B) else 0.0


def ids_of(e):
    out = set()
    for d in [e.get("doi")] + list(e.get("dois") or []):
        if d:
            out.add("doi:" + str(d).lower().strip())
    if e.get("arxiv_id"):
        out.add("arxiv:" + re.sub(r"v\d+$", "", str(e["arxiv_id"]).lower()))
    return out


def candidate_pairs(entries, title_df=200, title_share=2, abs_df=40, abs_share=5):
    """Pairs worth comparing: share two rarer title tokens, or five rarer abstract tokens,
    or a DOI / arXiv id, or the first 50 characters of the normalised title."""
    n = len(entries)
    ttok = [tokens(e.get("title"), 4) for e in entries]
    atok = [tokens(e.get("abstract"), 6) for e in entries]
    pairs = Counter()
    for toks, df_max, share in ((ttok, title_df, title_share), (atok, abs_df, abs_share)):
        index = defaultdict(list)
        for i, ts in enumerate(toks):
            for w in ts:
                index[w].append(i)
        shared = Counter()
        for w, members in index.items():
            if len(members) > df_max:
                continue
            for a in range(len(members)):
                for b in range(a + 1, len(members)):
                    shared[(members[a], members[b])] += 1
        for p, k in shared.items():
            if k >= share:
                pairs[p] += 1
    by_id, by_pref = defaultdict(list), defaultdict(list)
    for i, e in enumerate(entries):
        for k in ids_of(e):
            by_id[k].append(i)
        key = norm_title_key(e.get("title"))[:50]
        if len(key) >= 20:
            by_pref[key].append(i)
    for groups in (by_id, by_pref):
        for members in groups.values():
            for a in range(len(members)):
                for b in range(a + 1, len(members)):
                    pairs[(members[a], members[b])] += 1
    return set(pairs)


def decide(e1, e2, atok1=None, atok2=None):
    """-> (verdict, title_sim, abstract_jaccard, why); verdict in same / different / review / None."""
    if ids_of(e1) & ids_of(e2):
        return "same", 1.0, None, "same DOI or arXiv id"
    ts = title_sim(e1.get("title"), e2.get("title"))
    if e1.get("abstract") and e2.get("abstract"):
        aj = jaccard(atok1 if atok1 is not None else tokens(e1["abstract"]),
                     atok2 if atok2 is not None else tokens(e2["abstract"]))
        if aj >= ABS_RETITLED:
            return "same", ts, aj, "same abstract" + ("" if ts >= TITLE_SAME else ", retitled or translated")
        if ts >= TITLE_SAME and aj >= ABS_SAME:
            return "same", ts, aj, "same title and abstract"
        if ts >= TITLE_SAME and aj >= ABS_DIFF:
            return "borderline", ts, aj, "same title, abstracts overlap a little"
        if TITLE_NEAR <= ts < TITLE_SAME and aj >= ABS_SAME:
            return "borderline", ts, aj, "similar title, abstracts overlap"
        return ("different" if ts >= TITLE_NEAR or aj >= ABS_SAME else None), ts, aj, "different papers"
    if norm_title_key(e1.get("title")) == norm_title_key(e2.get("title")) and len(norm_title_key(e1.get("title"))) > 20:
        return "same", ts, None, "identical title, an abstract missing"
    if ts >= TITLE_SAME:
        return "borderline", ts, None, "near-identical title, an abstract missing"
    return None, ts, None, ""


def _find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def _date(e):
    return str(e.get("date") or "")


def canonical(group, prefer):
    """prefer: {record_id: rank}; a labelled record outranks a calibration one, which outranks a screened one."""
    return max(group, key=lambda e: (prefer.get(e["record_id"], 0), bool(e.get("doi")), bool(e.get("abstract")),
                                     _date(e), -int(e["record_id"][:8], 16)))


def _merge_dict_lists(a, b):
    out = {k: sorted(set(v)) for k, v in (a or {}).items()}
    for k, v in (b or {}).items():
        out[k] = sorted(set(out.get(k, [])) | set(v))
    return out


def fold(canon, other, why):
    """Fold `other` into `canon` (both in the merged pool schema; the flat per-tier schema is
    handled too). Returns the dropped copy of `other`."""
    canon["merged_ids"] = sorted((set(canon.get("merged_ids") or []) | {other["record_id"]} | set(other.get("merged_ids") or []))
                                 - {canon["record_id"]})
    canon["dois"] = sorted(set(canon.get("dois") or []) | set(other.get("dois") or []) | ({other["doi"].lower()} if other.get("doi") else set()))
    if not canon.get("doi") and canon["dois"]:
        canon["doi"] = canon["dois"][0]
    if not canon.get("abstract") and other.get("abstract"):
        canon["abstract"], canon["abstract_source"] = other["abstract"], other.get("abstract_source")
    if not canon.get("arxiv_id") and other.get("arxiv_id"):
        canon["arxiv_id"] = other["arxiv_id"]
    canon["venues"] = sorted(set(canon.get("venues") or []) | set(other.get("venues") or []) | ({other["venue"]} if other.get("venue") else set()))
    canon["retrieved_by"] = sorted(set(canon.get("retrieved_by") or []) | set(other.get("retrieved_by") or []))
    if isinstance(canon.get("sources_by_tier"), dict) or isinstance(other.get("sources_by_tier"), dict):
        canon["sources_by_tier"] = _merge_dict_lists(canon.get("sources_by_tier"), other.get("sources_by_tier"))
        canon["sources"] = sorted({s for v in canon["sources_by_tier"].values() for s in v})
    else:
        canon["sources"] = sorted(set(canon.get("sources") or []) | set(other.get("sources") or []))
    for key in ("verified_by_filter", "matched"):
        a, b = canon.get(key), other.get(key)
        if isinstance(a, dict) and isinstance(b, dict) and not (key == "matched" and "row1" in a):
            for t, v in b.items():
                if key == "verified_by_filter":
                    a[t] = bool(a.get(t)) or bool(v)
                elif not a.get(t):
                    a[t] = v
    if isinstance(canon.get("dropped_tiers"), dict):
        for t, v in (other.get("dropped_tiers") or {}).items():
            canon["dropped_tiers"].setdefault(t, v)
    if canon.get("predatory_list") is None and other.get("predatory_list"):
        canon["predatory_list"] = other["predatory_list"]
    dropped = dict(other)
    dropped["duplicate_of"] = canon["record_id"]
    dropped["drop_reason"] = f"duplicate of {canon['record_id']}: {why}"
    dropped["dropped_tiers"] = {t: f"duplicate of {canon['record_id']}" for t in (other.get("retrieved_by") or [])}
    return dropped


def link(entries, prefer=None):
    """-> (kept entries, dropped duplicates, review rows, counts)."""
    entries = list(entries)
    prefer = prefer or {}
    atok = [tokens(e.get("abstract")) for e in entries]
    parent = list(range(len(entries)))
    why_edge, review, counts = {}, [], Counter()
    for i, j in sorted(candidate_pairs(entries)):
        verdict, ts, aj, why = decide(entries[i], entries[j], atok[i], atok[j])
        counts[verdict or "unrelated"] += 1
        if verdict == "same":
            a, b = _find(parent, i), _find(parent, j)
            if a != b:
                parent[b] = a
            why_edge[(i, j)] = why
        elif verdict == "borderline":
            review.append((i, j, ts, aj, why))
    groups = defaultdict(list)
    for i in range(len(entries)):
        groups[_find(parent, i)].append(i)
    kept, dropped = [], []
    member_of = {}
    for root, idx in groups.items():
        group = [entries[i] for i in idx]
        canon = canonical(group, prefer)
        for e in group:
            member_of[e["record_id"]] = canon["record_id"]
        kept.append(canon)
        for i in idx:
            e = entries[i]
            if e is canon:
                continue
            why = next((w for (a, b), w in why_edge.items() if {a, b} & {i}), "linked through another version")
            dropped.append(fold(canon, e, why))
    rows = []
    for i, j, ts, aj, why in review:
        a, b = entries[i], entries[j]
        if member_of[a["record_id"]] == member_of[b["record_id"]]:
            continue                                       # already linked through another pair
        rows.append({"record_id_a": a["record_id"], "record_id_b": b["record_id"],
                     "title_similarity": f"{ts:.2f}", "abstract_jaccard": "" if aj is None else f"{aj:.2f}",
                     "why": why, "title_a": a.get("title") or "", "title_b": b.get("title") or ""})
    return kept, dropped, rows, counts


def prefer_ids():
    """{record_id: rank} of the records whose id should survive a merge: labelled by the coders (4),
    in a full-text sample (3), kept by the screener (2), excluded by the screener (1). A kept
    version outranks an excluded one so that a paper one of its versions got through stays in."""
    out = {}
    # the screener's decisions come from its run stores, which keep every version ever screened
    # (decisions.jsonl only lists the records of the current pool)
    try:
        from .evaluate import load_decisions, run_dir
        from .prompts import load_prompt
        for version, model, effort in SCREENERS:
            d = run_dir(load_prompt(version, check=False), model, effort)    # the prompt as applied; criteria.md may have moved on
            if d.exists():
                for rid, dec in load_decisions(d).items():
                    out[rid] = max(out.get(rid, 0), 1 if dec["decision"]["excluded"] else 2)
    except (Exception, SystemExit) as e:  # noqa: BLE001 - a missing prompt or store (load_prompt exits) only weakens the preference
        print(f"   preference without screener decisions: {e}", file=sys.stderr)
    d = SCREEN / "decisions.jsonl"
    if d.exists():
        for line in d.open():
            r = json.loads(line)
            if r.get("status") == "excluded":
                out[r["record_id"]] = max(out.get(r["record_id"], 0), 1)
            elif r.get("status") == "kept":
                out[r["record_id"]] = max(out.get(r["record_id"], 0), 2)
    cal = SCREEN.parent / "fulltext" / "calibration_T1.csv"
    if cal.exists():
        for r in read_csv(cal):
            out[r["record_id"]] = max(out.get(r["record_id"], 0), 3)
    p = SCREEN / "labels_sample.csv"
    if p.exists():
        for r in read_csv(p):
            out[r["record_id"]] = 4
    return out


def write_review(rows):
    """The borderline pairs, kept apart, for information."""
    with BORDERLINE.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["record_id_a", "record_id_b", "title_similarity", "abstract_jaccard",
                                          "why", "title_a", "title_b"])
        w.writeheader()
        w.writerows(rows)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pool", default=str(ABSTRACTS / "pool.jsonl"))
    ap.add_argument("--apply", action="store_true", help="rewrite the pool files with duplicates merged")
    a = ap.parse_args()
    pool_path = Path(a.pool)
    entries = [json.loads(l) for l in pool_path.open(encoding="utf-8")]
    # duplicates an earlier run folded are put back first, so a rerun with other thresholds or
    # preferences starts from the same records
    dropped_path = pool_path.with_name(pool_path.stem + "_dropped.jsonl")
    other_dropped, restored = [], []
    if dropped_path.exists():
        for line in dropped_path.open(encoding="utf-8"):
            e = json.loads(line)
            if e.get("duplicate_of"):
                for k in ("duplicate_of", "drop_reason", "exclude_reason"):
                    e.pop(k, None)
                e["dropped_tiers"] = {}
                restored.append(e)
            else:
                other_dropped.append(e)
    have = {e["record_id"] for e in entries}
    entries += [e for e in restored if e["record_id"] not in have]
    prefer = prefer_ids()
    kept, dropped, review, counts = link(entries, prefer)
    print(f"{pool_path.name}: {len(entries):,} records -> {len(kept):,} papers; {len(dropped)} duplicates folded "
          f"({sum(1 for d in dropped if prefer.get(d['record_id'], 0) >= 4)} of them coder-labelled records, which only happens when both copies are labelled); "
          f"{len(review)} borderline pairs kept apart; candidate pairs {dict(counts)}")
    for d in dropped[:40]:
        print(f"   {d['record_id']} -> {d['duplicate_of']}  {d['drop_reason'].split(': ', 1)[1]:<36} {(d.get('title') or '')[:60]}")
    if len(dropped) > 40:
        print(f"   ... {len(dropped) - 40} more")
    write_review(review)
    print(f"borderline pairs -> {BORDERLINE.relative_to(SCREEN.parent.parent)}")
    if not a.apply:
        return 0
    from .build_pool import projection
    def dump(path, rows):
        with path.open("w", encoding="utf-8") as f:
            for e in sorted(rows, key=lambda e: e["record_id"]):
                f.write(json.dumps({k: v for k, v in e.items() if not k.startswith("_")}, ensure_ascii=False) + "\n")
    def append(path, rows):
        with path.open("a", encoding="utf-8") as f:
            for e in rows:
                f.write(json.dumps({k: v for k, v in e.items() if not k.startswith("_")}, ensure_ascii=False) + "\n")
    dump(pool_path, kept)
    dump(dropped_path, other_dropped + dropped)
    tiers = sorted({t for e in kept for t in e.get("retrieved_by") or []})
    merged_schema = isinstance(kept[0].get("sources_by_tier"), dict)
    if merged_schema:
        for t in tiers:
            dump(pool_path.with_name(f"{t}_pool.jsonl"), [projection(e, t) for e in kept if t in e["retrieved_by"]])
            tp = pool_path.with_name(f"{t}_pool_dropped.jsonl")
            prior_t = [json.loads(l) for l in tp.open(encoding="utf-8")] if tp.exists() else []
            prior_t = [e for e in prior_t if not e.get("duplicate_of")]
            dump(tp, prior_t + [dict(projection(d, t), drop_reason=d["drop_reason"]) for d in dropped if t in (d.get("retrieved_by") or [])])
        print("rewrote " + ", ".join(f"{t}_pool.jsonl" for t in tiers) + " and the duplicates in the dropped files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
