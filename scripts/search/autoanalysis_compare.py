"""AutoAnalysis (auto-analysis.dev, Vaccaro, Almaatouq & Malone's living meta-analysis; arXiv:2610.42001) against our pipeline
(the user, 28 Nov 2026): its included papers (data/search/autoanalysis/studies.json, downloaded 28 Nov 2026, data of 27 Oct 2026)
matched to our pool by DOI, then by title (exact, then a token prefilter and a ratio of 0.92), and each match placed at the stage
where it left our Work-experiments flow. Writes team_notes/autoanalysis_comparison.csv.

    python3 -m scripts.search.autoanalysis_compare
"""
import json, csv, re, sys, unicodedata
from difflib import SequenceMatcher
from collections import Counter, defaultdict
from scripts.search import paper_tables as PT
from scripts.extraction.same_study import DUPLICATES, EXCLUDED_ON_REVIEW, SAME_STUDY, EXCLUDED_ON_REVIEW as EOR
ROOT = PT.ROOT; S = str(ROOT / "data/search")
def norm(t):
    t = unicodedata.normalize("NFKD", str(t or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]+", " ", t).strip()
def ndoi(d):
    d = str(d or "").lower().strip(); d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d); return d or None
theirs = json.load(open(ROOT / "data/search/autoanalysis/studies.json"))
pool = [json.loads(l) for l in open(ROOT / "data/abstracts/pool.jsonl")]
by_doi = {}; by_title = {}
for p in pool:
    for d in [p.get("doi")] + list(p.get("dois") or []):
        if ndoi(d): by_doi.setdefault(ndoi(d), p)
    by_title.setdefault(norm(p["title"]), p)
titles = list(by_title)
STOP = {"the", "of", "and", "a", "in", "on", "for", "to", "with", "an", "at", "by", "from", "how", "do", "does", "is", "are", "ai", "evidence", "generative", "artificial", "intelligence", "study", "experiment", "effects", "effect", "human", "humans"}
by_tok = defaultdict(set)
for x in titles:
    for w in set(x.split()) - STOP: by_tok[w].add(x)
t1_pool = {json.loads(l)["record_id"] for l in (PT.POOL / "T1_pool.jsonl").open()}
dec = {d["record_id"]: d for d in (json.loads(l) for l in (ROOT / "screening/abstract/decisions.jsonl").open())}
v2 = {r["record_id"]: r for r in csv.DictReader((PT.GATE / "n_first_routing_v2.csv").open())}
sf = ROOT / "screening/fulltext/T1/other_criteria/fulltext_scores.csv"
sc = {r["record_id"]: (min(float(r[k + "_judge"]) for k in ("t1_ai_treatment", "t1_work_outcome", "t1_design")), r) for r in csv.DictReader(sf.open()) if r["status"] == "done"}
aud = {r["record_id"]: r for r in csv.DictReader((ROOT / "screening/fulltext/T1/other_criteria/audit/labels_reference.csv").open())}
missing = {r["record_id"] for r in csv.DictReader((ROOT / "screening/fulltext/T1/pdf_missing.csv").open())}
rd = {r["record_id"]: r for r in csv.DictReader((PT.GATE / "labels_reference.csv").open()) if r["role"] == "decision"}
fc = PT.flow_counts(); included = set(fc["included_ids"])
def stage(rid):
    d = dec.get(rid)
    if rid not in t1_pool: return "in our pool, not in the Work-experiments tier (other tier / dropped)", ""
    if d and d.get("status") == "excluded": return "excluded at the abstract", d.get("exclusion_code") or ""
    if rid in missing: return "kept at the abstract, PDF not retrieved", ""
    if rid in v2 and v2[rid]["verdict_v2"] == "exclude": return "excluded at full text: sample size ≤ 200 (gate)", v2[rid].get("group", "")
    if rid in rd and rd[rid]["outcome"].startswith("exclude"): return "excluded at full text: sample size (reader)", rd[rid]["outcome"]
    if rid in EOR: return "excluded on review (criterion 1, both arms AI)", ""
    if rid in aud and aud[rid].get("full_text_decision") == "exclude": return "excluded at full text: " + (aud[rid].get("failing_criterion") or "criteria 1/2/4"), ""
    if rid in sc and sc[rid][0] < 0.05: return "excluded at full text: judge below the cut on criteria 1/2/4", ",".join(k for k in ("t1_ai_treatment", "t1_work_outcome", "t1_design") if float(sc[rid][1][k + "_judge"]) < 0.05)
    if rid in SAME_STUDY: return "included (another report of an included study)", SAME_STUDY[rid]
    if rid in included: return "included", ""
    if rid in v2: return "at full text, undecided", ""
    return "kept at the abstract, status unclear", ""
rows = []; buckets = Counter()
for t in theirs:
    p = by_doi.get(ndoi(t.get("doi"))); how = "doi"
    if not p:
        nt = norm(t["title"]); p = by_title.get(nt); how = "title"
        if not p:
            toks = set(nt.split()) - STOP
            cands = Counter()
            for w in toks:
                for x in by_tok.get(w, ()): cands[x] += 1
            top = [x for x, c in cands.most_common(30) if c >= max(2, len(toks) // 2)]
            best = max(((SequenceMatcher(None, nt, x).ratio(), x) for x in top), default=(0, None))
            if best[0] >= 0.92: p = by_title[best[1]]; how = f"title~{best[0]:.2f}"
    if not p:
        st, det = "not in our pool (never retrieved)", ""; rid = ""
    else:
        rid = p["record_id"]; st, det = stage(rid)
    buckets[st] += 1
    rows.append({"their_title": t["title"], "their_authors": t["authors"][:60], "year": t["year"], "venue": (t.get("venue") or "")[:60], "doi": t.get("doi"), "match": how if p else "", "record_id": rid, "our_stage": st, "detail": det})
with open(ROOT / "team_notes/autoanalysis_comparison.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(f"{len(theirs)} AutoAnalysis papers; matched {sum(1 for r in rows if r['record_id'])}")
for k, v in buckets.most_common(): print(f"  {v:>4}  {k}")
print("\nabstract exclusion codes among theirs:", Counter(r["detail"] for r in rows if r["our_stage"] == "excluded at the abstract").most_common(12))
print("\nyears of theirs not in our pool:", sorted(Counter(r["year"] for r in rows if r["our_stage"].startswith("not in our pool")).items()))
print("venues of theirs not in our pool (top):", Counter(r["venue"][:40] for r in rows if r["our_stage"].startswith("not in our pool")).most_common(8))
# the reverse: our included reports not in theirs
their_dois = {ndoi(t.get("doi")) for t in theirs if ndoi(t.get("doi"))}; their_titles = {norm(t["title"]) for t in theirs}
ours_not = []
for rid in included:
    p = next((x for x in pool if x["record_id"] == rid), None)
    if not p: continue
    if ndoi(p.get("doi")) in their_dois or norm(p["title"]) in their_titles: continue
    ours_not.append((rid, p.get("year") or str(p.get("date") or "")[:4], (p.get("venue") or "")[:40], p["title"][:80]))
print(f"\nour included reports: {len(included)}; not among theirs: {len(ours_not)}")
print("venues of ours not in theirs:", Counter(v for _, _, v, _ in ours_not).most_common(10))
