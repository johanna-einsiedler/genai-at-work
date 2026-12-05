#!/usr/bin/env python3
"""The screening funnels of the Methods page: records in, kept and excluded (with the reason) at each step.

- the experiments (T1): read from the same files as Figure 1 (scripts.search.paper_tables.flow_counts) ->
  dashboard/data/screening.json, with the counts the page's text quotes (`counts`: the release's papers, the records'
  tasks, arms, estimands, estimates and quotes, the papers that wait for a reader, the validation draws);
- the labour-market studies (T3): from the T3 pool, the abstract decisions, the full-text decisions, the v3 record and the
  labour-market page's data file -> dashboard/data/screening_t3.json, in the same shape.

    python3 -m scripts.dashboard.screening_flow            # both
    python3 -m scripts.dashboard.screening_flow --only t3  # one of them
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
OUT_T3 = ROOT / "dashboard" / "data" / "screening_t3.json"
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


def _dropped(rel):
    """The papers of the release that the page leaves out (its exclusions sidecar, scripts/dashboard/exclusions.py): the site
    shows the release without them, so the counts here leave them out too (5 Dec 2026: the Otis magazine piece)."""
    try:
        ex = json.loads((ROOT / "dashboard" / "data" / rel / "exclusions.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    return set(ex.get("dropped") or {}) | set(ex.get("auto") or {})


def search_detail(c, variant="T1.primary", citation=True):
    """The search behind the first step, for the Methods page's 'more details': the terms of the variant as it ran (one row per
    block, the blocks of a group joined by OR), the records each source returned (the paper's sources table) and the counts of
    the de-duplication."""
    blocks = load_blocks()
    terms = [{"role": ROLE.get(key, key), "group": i, "terms": blocks["blocks"][key]["terms"]}
             for i, grp in enumerate(blocks["variants"][variant]["groups"]) for key in grp.split("|")]
    sources, dates = [], []
    for group, rows in SOURCES:
        if group == "Citation search" and not citation:      # a tier with no citation search has no such row
            continue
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
        shown = set(json.loads((ROOT / "dashboard" / "data" / rel / "studies.json").read_text())["studies"]) - _dropped(rel)
    except (OSError, KeyError, ValueError):
        return {}
    # the papers of the second, widened search (ids nd…; screening/scopes/no_design) are in the release since 3 Dec 2026 and are not
    # counted by the stages above, which describe the first search
    wide = {r for r in shown if r.startswith("nd")}
    first = shown - wide
    from ..extraction.same_study import DUPLICATES
    final = c["final_ids"] - set(DUPLICATES)             # the studies the funnel ends with
    new = len(final - first)
    gone = len(first - final)
    parts = ([f"{new} included since are not extracted yet"] if new else []) + ([f"{gone} still shown have since left the screening"] if gone else [])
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
                f"the same terms with a wider set of words for a study design{how}" + (f"; {flagged} of these {len(wide)} are flagged and wait for a reader" if flagged else ""))
    elif parts:
        note = f"the figures on this site rest on {len(shown)} studies"
    if not note:
        return {}
    return {"note": note + (": " if not wide else "; of the first search, ") * bool(parts) + " and ".join(parts)}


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
    by_judge = sum(crit_out.values())                     # who decided (the slide of the screening steps): the model's cut,
    crit_out["200 people or fewer, or no count at the work unit"] += c["routed_settled"]   # a person's count of the open sample sizes,
    by_read = 0                                           # and the authors' own full reads (the calibration set)
    for r in aud.values():
        if r["full_text_decision"] == "exclude":
            crit_out[FULL_READ_REASON[r["failing_criterion"]]] += 1
            by_read += 1
    extracted = len(c["included_ids"])
    assert sum(crit_out.values()) == len(sc) - extracted, (sum(crit_out.values()), len(sc), extracted)
    # the check after the extraction: the criterion the record flags, in the words of the full-text reads; and the record
    # whose file was another paper's
    after_out = Counter(FULL_READ_REASON[k] for k in c["after_extraction"].values())
    if c["wrong_file"]:
        after_out["the file read was another paper's, which the second search includes"] = len(c["wrong_file"])
    reports = len(c["final_ids"])
    by_rule = len(c["after_extraction"]) - c["after_read"]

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
         "note": f"{c['gate_passed']} passed, {c['routed']} sent on with the sample size open", "passed": c["gate_passed"], "open": c["routed"]},
        {"id": "criteria", "name": "Design, AI and work outcome", "in": len(sc), "kept": extracted, "out": reasons(crit_out),
         "by": {"model": by_judge, "sample_size_read": c["routed_settled"], "full_read": by_read}},
        {"id": "record", "name": "Check after extraction", "in": extracted, "kept": reports, "out": reasons(after_out),
         "note": f"{c['after_read']} excluded by a reader, {by_rule} by the rule the reading settled"},
        {"id": "studies", "name": "Included", "in": reports, "kept": reports - c["duplicates"],
         "out": [{"reason": "another report of an included study", "n": c["duplicates"]}], **release_note(c)},
    ]
    for a, b in zip(stages, stages[1:]):
        assert a["kept"] == b["in"], (a["id"], b["id"])
    for st in stages:
        assert sum(o["n"] for o in st["out"]) == st["in"] - st["kept"], (st["id"], st["in"], st["kept"], st["out"])
    return stages, c


def counts():
    """The numbers the Methods page's text quotes about the experiments, so that none of them is typed by hand: the papers
    of the release and where they come from, what the records of those papers hold, the papers that wait for a reader and
    the draws for the coders' checks."""
    out = {}
    try:
        cfg = json.loads((ROOT / "dashboard" / "data" / "config.json").read_text())
        shown = sorted(set(json.loads((ROOT / "dashboard" / "data" / cfg["release"] / "studies.json").read_text())["studies"]) - _dropped(cfg["release"]))
    except (OSError, KeyError, ValueError):
        return out
    wide = [r for r in shown if r.startswith("nd")]
    out["release"] = {"number": cfg.get("release_number"), "papers": len(shown), "first_search": len(shown) - len(wide), "widened_search": len(wide)}
    nd = ROOT / "screening" / "scopes" / "no_design"
    try:
        w = json.loads((nd / "wider_summary.json").read_text()); ft = json.loads((nd / "fulltext" / "fulltext_summary.json").read_text())
        out["widened"] = {"screened": w["screened"], "kept": w["kept"], "read": ft["papers_with_a_pdf_read"]}
    except (OSError, KeyError, ValueError):
        pass
    # what the records of the release's papers hold (labeling/split/<rid>/): the units as extracted, and the quote checks
    split = ROOT / "labeling" / "split"
    n = Counter()
    for rid in shown:
        try:
            rec = json.loads((split / rid / "record.json").read_text(encoding="utf-8"))
            n["estimands"] += len(json.loads((split / rid / "estimands.json").read_text(encoding="utf-8"))["estimands"])
            n["estimates"] += len(json.loads((split / rid / "estimates.json").read_text(encoding="utf-8"))["estimates"])
        except (OSError, KeyError, ValueError):
            n["no_record"] += 1
            continue
        n["quotes"] += rec["quotes_total"]; n["quotes_failed"] += rec["quotes_failed"]
    u = cfg.get("units") or {}
    if not n["no_record"] and n["quotes"]:
        out["extraction"] = {"papers": len(shown), "tasks": u.get("entries"), "arms": u.get("arms"), "estimands": n["estimands"],
                             "estimates": n["estimates"], "quotes": n["quotes"],
                             "quotes_found_pct": round(100 * (1 - n["quotes_failed"] / n["quotes"]))}
    # the papers that wait for a reader (labeling/review_flagged/flagged.csv), by what flagged them
    fl = ROOT / "labeling" / "review_flagged" / "flagged.csv"
    if fl.exists():
        kind = Counter("headline" if "triage_headline" in r["flags"] else "no_text" if "no_text" in r["flags"] else "judge"
                       for r in csv.DictReader(fl.open(encoding="utf-8")))
        out["flagged"] = {"papers": sum(kind.values()), "headline": kind["headline"], "judge": kind["judge"], "no_text": kind["no_text"]}
    # the draws for the coders' checks (labeling/metalens/validation_draw.csv)
    vd = ROOT / "labeling" / "metalens" / "validation_draw.csv"
    if vd.exists():
        d = Counter((r["batch"], r["workflow"]) for r in csv.DictReader(vd.open(encoding="utf-8")))
        out["draws"] = {"round1_judgment": d[("r1", "judgment")], "round1_check": d[("r1", "check")], "december_judgment": d[("dec", "judgment")]}
    return out


# ---- the labour-market studies (T3) ----
T3_ABSTRACT_REASON = {"E15_not_labour_outcome": "no labor-market outcome", "E4_no_empirics": "no quantitative evidence from data",
                      "E1_not_ai": "no AI as the treatment or exposure"}
T3_JUDGE_REASON = {"1. AI as the treatment or exposure": "no AI as the treatment or exposure", "2. A labour-market outcome": "no labor-market outcome",
                   "3. Quantitative evidence from data": "no quantitative evidence from data", "4. Mapped to work units": "not mapped to work units"}
T3_SCOPE = {"ai_and_machine_learning": "AI and machine learning in general", "automation_or_robots_with_an_ai_measure": "automation or robots, with an AI measure",
            "other": "another kind of AI variable"}


def _t3():
    """(the T3 funnel's steps, its search detail, the numbers the page's text quotes): the search, the abstract, the full
    text (its criteria and the record's generative-AI label, one step), the checks of the labour-market page on the record,
    and one version a study.
    The steps carry the ids of the experiments' funnel where the step is the same one (search, abstract, retrieval,
    criteria, record, studies), so that the Methods page can show the two reviews in one overview."""
    from ..search.paper_tables import _found, _tier_stats
    st, found = _tier_stats("T3"), _found("T3.primary")
    screened = st["screen"]
    search_out = Counter({"duplicate records across the sources": found - st["unique"] + st["dropped_duplicates"],
                          "outside the search terms once the abstract was filled in": st["dropped_terms"],
                          "no abstract retrievable": st["na"]})
    dec = [json.loads(l) for l in (ROOT / "screening" / "abstract" / "T3" / "decisions.jsonl").open()]
    assert len(dec) == screened, (len(dec), screened)
    abs_out = Counter(T3_ABSTRACT_REASON.get(d.get("exclusion_code"), "other") for d in dec if d["status"] == "excluded")
    kept = [d for d in dec if d["status"] == "kept"]
    met = sum(1 for d in kept if d.get("included_tiers") == "T3")

    ft = list(csv.DictReader((ROOT / "screening" / "fulltext" / "T3" / "fulltext_decisions.csv").open(encoding="utf-8")))
    assert {r["record_id"] for r in ft} <= {d["record_id"] for d in kept}
    judged = [r for r in ft if r["state"] == "judged"]
    src = Counter(r["source"] for r in ft)
    ret_out = Counter({"no full text in hand yet": len(kept) - len(ft), "a scan without a readable text, for a reader": len(ft) - len(judged)})
    crit_out = Counter(T3_JUDGE_REASON[r["decision"].split(": ", 1)[1]] for r in judged if r["decision"].startswith("excluded"))
    included = [r for r in judged if r["decision"].startswith("included")]

    v3 = list(csv.DictReader((ROOT / "labeling" / "t3" / "v3" / "papers.csv").open(encoding="utf-8")))
    assert {r["record_id"] for r in v3} == {r["record_id"] for r in included}, "the v3 records are not the papers included at full text"
    scope = Counter(r["ai_scope"] for r in v3)
    genai = scope.pop("generative_ai")
    # one step for the criteria at full text and the generative-AI label of the record (the user, 5 Dec 2026: the result is
    # the same as in the experiments, where generative AI is one of the criteria); the flags count among those that went on
    on_genai = {r["record_id"] for r in v3 if r["ai_scope"] == "generative_ai"}
    flagged = sum(1 for r in included if "flagged" in r["decision"] and r["record_id"] in on_genai)
    crit_out = crit_out + Counter({f"not about generative AI: {T3_SCOPE.get(k, k)}": n for k, n in scope.items()})
    m = json.loads((ROOT / "dashboard" / "data" / "labor_market" / "t3_genai.json").read_text())["meta"]
    assert m["n_genai_records"] == genai, (m["n_genai_records"], genai)
    by = m["excluded_by_source"]
    hand = dict(by.get("hand_review") or {})
    versions = hand.pop("other_version_of_study", 0)
    # what the record shows after extraction (the page's checks), then one version a study: the earlier versions passed
    # every check of the record (they were on the page until 4 Dec 2026), so they leave at the last step, as in the experiments
    record_out = Counter({"not a primary empirical study: a review or an essay": len(m["excluded_non_primary"]),
                          "the record's own label says the paper does not fit, or fits only partly (the model's label, not reviewed by a person)": sum((by.get("model_fit_label") or {}).values()),
                          "left out by a person in a review of scope (adoption or use of AI only, no labor-market outcome, AI used by job applicants or in hiring)": sum(hand.values()),
                          "a rule: no result in the record, a thesis, or 200 or fewer individuals": sum((by.get("rule") or {}).values()),
                          "the record's label of the role of AI: a hiring tool, or adoption only (the model's label)": sum((by.get("model_role_label") or {}).values())})
    record_out = Counter({k: v for k, v in record_out.items() if v})
    reports = m["n_papers"] + versions
    stages = [
        {"id": "search", "name": "Search", "in": found, "kept": screened, "out": reasons(search_out)},
        {"id": "abstract", "name": "Abstract screening", "in": screened, "kept": len(kept), "out": reasons(abs_out),
         "note": f"{met:,} met every criterion, {len(kept) - met:,} were left for the full text to decide"},
        {"id": "retrieval", "name": "Full text retrieved", "in": len(kept), "kept": len(judged), "out": reasons(ret_out), "out_word": "not read",
         "note": f"of the {len(ft):,} full texts in hand, {src['fetched']:,} were fetched by script and {src['by hand']:,} downloaded by hand"},
        {"id": "criteria", "name": "Criteria at full text", "in": len(judged), "kept": genai, "out": reasons(crit_out),
         "note": f"{len(included):,} met the criteria, {genai:,} of them on generative AI; {flagged} of those that went on carry a flag for a reader"},
        {"id": "record", "name": "Check after extraction", "in": genai, "kept": reports, "out": reasons(record_out), "out_word": "left out"},
        {"id": "studies", "name": "Included", "in": reports, "kept": m["n_papers"],
         "out": reasons(Counter({"an earlier version of an included study (the published version is kept, else the newest)": versions})) if versions else [],
         "out_word": "left out",
         "note": f"{m['n_findings']} main findings: {m['n_numbers_shown']} with their number, {m['n_numbers_held']} with the number held for a check"},
    ]
    for a, b in zip(stages, stages[1:]):
        assert a["kept"] == b["in"], (a["id"], b["id"])
    for s in stages:
        assert sum(o["n"] for o in s["out"]) == s["in"] - s["kept"], (s["id"], s["in"], s["kept"], s["out"])
    c = {"raw": found, "unique": st["unique"], "dropped": st["dropped"], "dropped_duplicates": st["dropped_duplicates"], "na": st["na"], "screened": screened}
    # the numbers the page's text quotes: the v3 record over every included paper (labeling/t3/v3/summary.json) and the
    # labour-market page's own counts (the meta of its data file)
    s = json.loads((ROOT / "labeling" / "t3" / "v3" / "summary.json").read_text())
    cells, link, q = s["label_cells"], s["results_link"], s["quotes"]
    n_cells = sum(cells.values()); linked = link["linked"] + link["linked_one_of_alike"] + link["linked_by_model"]
    share = lambda a, b: round(100 * a / b, 1)
    record = {"papers": s["papers"], "label_cells": n_cells, "cells_agree_pct": share(cells["agree"], n_cells), "cells_settled_pct": share(cells["settled"], n_cells),
              "cells_unsettled": cells["unsettled"], "third_reading_papers": s["label_readings"].get("3", 0),
              "estimands": s["estimands"], "specifications": s["specifications"], "results": s["results"], "results_from_table": s["results_source"]["table"],
              "results_linked": linked, "results_linked_pct": share(linked, s["results"]), "results_linked_by_code": link["linked"] + link["linked_one_of_alike"],
              "results_linked_by_model": link["linked_by_model"], "results_unlinked": link["no_estimand_fits"] + link["no_estimand"],
              "quotes": q["found"] + q["not found"], "quotes_found": q["found"], "fits_yes": s["fits"]["yes"], "fits_partly": s["fits"].get("partly", 0), "fits_no": s["fits"]["no"]}
    page = {k: m[k] for k in ("n_papers", "n_findings", "n_countries", "n_quotes_on_page", "quote_on_page_pct", "n_findings_left_out", "n_numbers_held",
                              "n_numbers_shown", "n_not_ai_effects", "n_hand_corrected", "n_papers_without_findings", "n_missing_pdf")}
    return stages, search_detail(c, "T3.primary", citation=False), {"record": record, "page": page}


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--only", choices=["t1", "t3"], help="write one of the two files (default: both)")
    a = ap.parse_args()
    if a.only != "t3":
        stages, c = _stages()
        OUT.write_text(json.dumps({"built": date.today().isoformat(), "unit": "records", "stages": stages,
                                   "search": search_detail(c), "counts": counts()}, indent=1) + "\n")
        print(f"{len(stages)} steps: {c['raw']:,} found -> {stages[-1]['kept']} studies -> {OUT.relative_to(ROOT)}")
    if a.only != "t1":
        stages, search, n = _t3()
        OUT_T3.write_text(json.dumps({"built": date.today().isoformat(), "unit": "records", "stages": stages, "search": search, "counts": n}, indent=1) + "\n")
        print(f"{len(stages)} steps: {stages[0]['in']:,} found -> {stages[-1]['kept']} studies on the page -> {OUT_T3.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
