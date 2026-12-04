#!/usr/bin/env python3
"""The screening funnel of the Methods page: records in, kept and excluded (with the reason) at each step, read from the
same files as Figure 1 (scripts.search.paper_tables.flow_counts) -> dashboard/data/screening.json.

    python3 -m scripts.dashboard.screening_flow
"""
import csv
import glob
import json
import os
import sys
from collections import Counter
from datetime import date
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..paths import ROOT  # noqa: E402
from ..search.paper_tables import POOL, RESULTS, ROWS, SOURCES, flow_counts  # noqa: E402
from ..search.render import frozen_entry, load_blocks  # noqa: E402

OUT = ROOT / "dashboard" / "data" / "screening.json"
FT = ROOT / "screening" / "fulltext" / "T1"
ABSTRACT_REASON = {"E1_not_ai": "no generative AI as the treatment", "E3_no_work_outcome": "no work outcome",
                   "E13_no_comparison_design": "no experimental or quasi-experimental comparison",
                   "E16_not_per_person_or_team": "outcome not measured per person, team or firm",
                   "E17_small_sample": "200 people or fewer stated in the abstract (a rule in force since 24 Nov 2026)"}
JUDGE_REASON = {"t1_ai_treatment": "no generative AI as the treatment", "t1_work_outcome": "no work outcome",
                "t1_design": "no experimental or quasi-experimental comparison"}
FULL_READ_REASON = {"sample size": "200 people or fewer, or no count at the work unit", "work outcome": "no work outcome",
                    "AI treatment": "no generative AI as the treatment", "design": "no experimental or quasi-experimental comparison"}   # the reviews of 27 Nov 2026 name the AI treatment: the script had stopped on them since


RETRIEVAL_REASON = {"inaccessible": "inaccessible: the site asks for a human check, or a paywall or login", "not retrievable": "the site or the link fails, or no PDF at the source",
                    "no paper to retrieve: a registration or preregistration": "no paper exists: a trial registration or preregistration",
                    "no paper to retrieve: data, code or supplementary files": "no paper exists: a data or code deposit",
                    "no paper to retrieve: an abstract, a poster or a talk": "no paper exists: an abstract, a poster or a talk",
                    "no paper to retrieve: another kind of record": "no paper exists: another kind of record", "not looked up yet": "not looked up yet",
                    "a file was downloaded and is not the paper": "the downloaded file is not the paper"}
DOCUMENT_REASON = {"excluded: not in English": "not in English", "excluded: no results (a registration, a protocol or a proposal)": "no results: a registration, a protocol or a proposal",
                   "excluded: an abstract, a poster or slides": "an abstract, a poster or slides, not the paper", "excluded: a thesis": "a thesis",
                   "wrong file: a whole volume or another document": "the file is not the paper (a whole volume or another document)",
                   "excluded: not a paper (news, an editorial, front matter or the like)": "not a paper: news, an editorial, front matter or the like"}

ROLE = {key: role for role, _, key in ROWS}
ROLE["T1_A_assist"] = "Technology, AI assistance (added 17 October 2026)"


def search_detail(c, variant="T1.primary"):
    """The search behind the first step, for the Methods page's 'more details': the terms of the variant as it ran (one row per
    block, the blocks of a group joined by OR), the records each source returned (the paper's sources table) and the counts of
    the de-duplication."""
    blocks = load_blocks()
    terms = [{"role": ROLE.get(key, key), "group": i, "terms": blocks["blocks"][key]["terms"]}
             for i, grp in enumerate(blocks["variants"][variant]["groups"]) for key in grp.split("|")]
    sources, dates = [], []
    for group, rows in SOURCES:
        for name, access, keys in rows:
            files = [max(fs, key=os.path.getmtime) for fs in (glob.glob(str(RESULTS / f"{k}_{variant}_*.json")) for k in keys) if fs]
            found = noabs = 0
            for f in files:
                d = json.load(open(f))
                found += len(d["records"]) + len(d.get("unverified", [])); noabs += len(d.get("unverified", []))
                dates.append(d["run_at"][:10])
            sources.append({"group": group, "name": name, "access": access,
                            "records": found if files else None, "no_abstract": noabs if files else None})
    fz = frozen_entry(variant, blocks) or {}
    return {"window": list(fz.get("window") or []), "searched": [min(dates), max(dates)] if dates else [],
            "amended": fz.get("note", ""), "terms": terms, "sources": sources,
            "found": c["raw"], "unique": c["unique"], "dropped_terms": c["dropped"] - c["dropped_duplicates"],
            "dropped_duplicates": c["dropped_duplicates"], "no_abstract": c["na"], "screened": c["screened"]}


def release_note(c):
    """How the included reports differ from the studies in the data the site shows (the release was cut before the latest
    full texts and the document check): {"note": …} or {}."""
    cfg = ROOT / "dashboard" / "data" / "config.json"
    try:
        rel = json.loads(cfg.read_text())["release"]
        shown = set(json.loads((ROOT / "dashboard" / "data" / rel / "studies.json").read_text())["studies"])
    except (OSError, KeyError, ValueError):
        return {}
    # the papers of the second, widened search (ids nd…; screening/scopes/no_design) are in the release since 3 Dec 2026 and are not
    # counted by the stages above, which describe the first search
    wide = {r for r in shown if r.startswith("nd")}
    first = shown - wide
    new = len(c["included_ids"] - first - _duplicates())
    gone = len(first - c["included_ids"])
    from ..extraction.same_study import WRONG_FILE
    moved = len((c["included_ids"] & set(WRONG_FILE)) - first)       # the file under the record is another paper's; that paper is in under the widened search's record
    parts = (([f"{new} included since are not extracted yet"] if new else []) + ([f"{gone} still shown have since left the screening"] if gone else [])
             + ([f"{moved} included record{' was' if moved == 1 else 's were'} read from another paper's file, and that paper is shown under the widened search's record"] if moved else []))
    from ..extraction.same_study import EXCLUDED_AFTER_EXTRACTION
    after = len((c["included_ids"] & set(EXCLUDED_AFTER_EXTRACTION)) - first)     # flagged on a criterion by the record and excluded: read by a person, or by the rule that reading settled
    parts += [f"{after} included record{' was' if after == 1 else 's were'} excluded after extraction, on a criterion their record flags"] if after else []
    note = ""
    if wide:
        nd = ROOT / "screening" / "scopes" / "no_design"
        try:
            w = json.loads((nd / "wider_summary.json").read_text()); ft = json.loads((nd / "fulltext" / "fulltext_summary.json").read_text())
            how = f" ({w['screened']:,} further records screened by the same steps, {w['kept']:,} kept at the abstract, {ft['papers_with_a_pdf_read']:,} full texts read)"
        except (OSError, KeyError, ValueError):
            how = ""
        flagged = sum(1 for r in csv.DictReader((ROOT / "labeling" / "review_flagged" / "flagged.csv").open(encoding="utf-8")) if r["set"] == "widened" and r["record_id"] in wide) if (ROOT / "labeling" / "review_flagged" / "flagged.csv").exists() else 0
        note = (f"the figures on this site rest on {len(shown)} papers: {len(first)} of the search described here and {len(wide)} of a second, widened search, "
                f"the same terms without the words for a study design{how}" + (f"; {flagged} of these {len(wide)} are flagged and wait for a reader" if flagged else ""))
    elif parts:
        note = f"the figures on this site rest on {len(shown)} studies"
    if not note:
        return {}
    return {"note": note + (": " if not wide else "; of the first search, ") * bool(parts) + " and ".join(parts)}


def _duplicates():
    """Included records the release does not hold by design: other reports of a study, and a record whose file is another
    paper's (that paper is in under the widened search's record)."""
    from ..extraction.same_study import DUPLICATES, EXCLUDED_AFTER_EXTRACTION, WRONG_FILE
    return set(DUPLICATES) | set(WRONG_FILE) | set(EXCLUDED_AFTER_EXTRACTION)


def reasons(counter):
    return [{"reason": k, "n": n} for k, n in counter.most_common()]


def _stages():
    """(the funnel's steps, the flow counts): records in, kept and excluded with the reason at each step."""
    c = flow_counts()
    pool = {json.loads(l)["record_id"] for l in (POOL / "T1_pool.jsonl").open()}
    dec = [json.loads(l) for l in (ROOT / "screening" / "abstract" / "decisions.jsonl").open()]
    abs_out = Counter(ABSTRACT_REASON.get(d.get("exclusion_code"), "other") for d in dec if d["record_id"] in pool and d.get("status") == "excluded")
    assert sum(abs_out.values()) == c["abs_excluded"]

    gone = set(c["doc_out"])                           # taken out by the document check, the stage before the gate (3 Dec 2026)
    v2 = [r for r in csv.DictReader((FT / "sample_size" / "n_first_routing_v2.csv").open()) if r["record_id"] not in gone]
    gate_out = Counter("statistics per recipient or document, not per worker" if r["group"] == "B" else "200 people or fewer"
                       for r in v2 if r["verdict_v2"] == "exclude")
    assert sum(gate_out.values()) == c["gate_excluded"]

    # the other criteria: the judge's exclusions the audit did not pass on (by the criterion it scored lowest), the routed
    # papers the reader settled at 200 or fewer, and the papers read in full that fail a criterion
    surv = {r["record_id"] for r in v2 if r["verdict_v2"] != "exclude"}
    sc = {r["record_id"]: r for r in csv.DictReader((FT / "other_criteria" / "fulltext_scores.csv").open()) if r["status"] == "done" and r["record_id"] in surv}
    aud = {r["record_id"]: r for r in csv.DictReader((FT / "other_criteria" / "audit" / "labels_reference.csv").open()) if r["record_id"] not in gone}
    crit_out = Counter()
    for rid, r in sc.items():
        k = min(JUDGE_REASON, key=lambda k: float(r[k + "_judge"]))
        if float(r[k + "_judge"]) < 0.05 and aud.get(rid, {}).get("passed_on") != "yes":
            crit_out[JUDGE_REASON[k]] += 1
    crit_out["200 people or fewer, or no count at the work unit"] += c["routed_settled"]
    for r in aud.values():
        if r["full_text_decision"] == "exclude":
            crit_out[FULL_READ_REASON[r["failing_criterion"]]] += 1
    reports = len(c["included_ids"])
    assert sum(crit_out.values()) == len(sc) - reports, (sum(crit_out.values()), len(sc), reports)

    found, screened = c["raw"], c["screened"]
    search_out = Counter({"duplicate records across the sources": found - c["unique"] + c["dropped_duplicates"],
                          "outside the search terms once the abstract was filled in": c["dropped"] - c["dropped_duplicates"],
                          "no abstract retrievable": c["na"]})
    assert sum(search_out.values()) == found - screened
    stages = [
        {"id": "search", "name": "Search", "in": found, "kept": screened, "out": reasons(search_out)},
        {"id": "abstract", "name": "Abstract screening", "in": screened, "kept": c["kept"], "out": reasons(abs_out)},
        {"id": "retrieval", "name": "Full text retrieved", "in": c["kept"], "kept": c["read"],
         "out": reasons(Counter({RETRIEVAL_REASON.get(k, k): n for k, n in c["not_retrieved"].items()})) if sum(c["not_retrieved"].values()) == c["kept"] - c["read"]
         else [{"reason": "no PDF found", "n": c["kept"] - c["read"]}]},
        {"id": "document", "name": "Document check", "in": c["read"], "kept": c["gate_in"], "out": reasons(Counter(DOCUMENT_REASON.get(d, d) for d in c["doc_out"].values()))},
        {"id": "gate", "name": "Sample size", "in": c["gate_in"], "kept": c["gate_in"] - c["gate_excluded"], "out": reasons(gate_out),
         "note": f"{c['gate_passed']} passed, {c['routed']} sent on with the sample size open"},
        {"id": "criteria", "name": "Design, AI and work outcome", "in": len(sc), "kept": reports, "out": reasons(crit_out)},
        {"id": "studies", "name": "Included", "in": reports, "kept": reports - c["duplicates"],
         "out": [{"reason": "another report of an included study", "n": c["duplicates"]}], **release_note(c)},
    ]
    for a, b in zip(stages, stages[1:]):
        assert a["kept"] == b["in"], (a["id"], b["id"])
    for st in stages:
        assert sum(o["n"] for o in st["out"]) == st["in"] - st["kept"], (st["id"], st["in"], st["kept"], st["out"])
    return stages, c


def main():
    stages, c = _stages()
    found = c["raw"]
    OUT.write_text(json.dumps({"built": date.today().isoformat(), "unit": "records", "stages": stages,
                               "search": search_detail(c)}, indent=1) + "\n")
    print(f"{len(stages)} steps: {found:,} found -> {stages[-1]['kept']} studies -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
