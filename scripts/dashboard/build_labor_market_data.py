#!/usr/bin/env python3
"""Build dashboard/data/labor_market/t3_genai.json from the T3 record v3 (labeling/t3/v3/, 4 Dec 2026)."""

import csv
import glob
import json
import os
import re
import collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
V3 = os.path.join(ROOT, "labeling", "t3", "v3")
V3_PAPERS, V3_ESTIMANDS, V3_RESULTS = (os.path.join(V3, f"{n}.csv") for n in ("papers", "estimands", "results"))
V2_PAPERS = os.path.join(ROOT, "labeling", "t3", "papers.csv")
# Hand corrections of single v3 results (4 Dec 2026): a direction or career stage v3 coded against its own table or text.
CORRECTIONS_CSV = os.path.join(ROOT, "labeling", "t3", "v3_corrections.csv")
# The kind of change each task-shift study describes, with a one-line summary written from its v3 findings (4 Dec 2026; read by
# a model, not yet checked by a person): job_mix, job_content, tasks_within, repositioning. `group` is the row of the page's
# task chart, assigned by hand (new_tasks, rebalancing, shrinking, growing, other); a row without a kind is a study that v3
# does not tag as task shift and that was added to the chart by hand. A study without a group is not on the chart.
TASK_SHIFT_CSV = os.path.join(ROOT, "labeling", "t3", "v3_task_shift_kinds.csv")
# A result whose treatment is not AI (the remote-work or routine-task coefficient a paper sets beside the AI one) is not an
# effect of AI: it is left off the charts and listed for review. "Non-routine" is not caught, and neither is an exposure
# that names AI itself ("AI exposure × routine share" is an effect of AI).
NOT_AI_TREATMENT = re.compile(r"\b(wfh|remote|telework|work[- ]from[- ]home|interest rates?|(?<!non-)(?<!non )routine)\b", re.I)
NAMES_AI = re.compile(r"\b(ai|genai|gpt|chatgpt|llms?|generative)\b", re.I)
# authors, date and link of the 112 studies of 3 Dec (scripts/dashboard/t3_paper_meta.py); the v3 record has no bibliography
PAPERS_CSV = os.path.join(ROOT, "labeling", "t3", "genai_enriched_papers.csv")
# the same fields for every generative-AI record of v3, from the screening pool (scripts/dashboard/t3_paper_meta.py --v3): it
# fills what the two tables above leave empty, which is every study that v2 did not code as generative AI
V3_META_CSV = os.path.join(ROOT, "labeling", "t3", "v3_paper_meta.csv")
# Hand review of the enriched records: exclusions (with ai_role / reason) and field recodes.
REVIEW_CSV = os.path.join(ROOT, "labeling", "t3", "genai_review.csv")
SMALL_SAMPLE_MAX = 200
# What the page holds back until a person has looked (3 Dec 2026; kept as it is for v3, the user, 4 Dec 2026): a finding whose
# quote is not found in the paper's text, and the number of a finding whose quote does not contain it. That the number stands
# on the cited page does not change either: it is noted in the list for the reviewer. Both are listed here for review; the
# build writes the file anew.
EVIDENCE_REVIEW_CSV = os.path.join(ROOT, "labeling", "t3", "genai_evidence_review.csv")
QUOTE_MISSING = ("not_found", "empty", "")
# Coded under countries but no country: a region, as "Europe" or "America" (v3 harmonises "America" from a list of
# continents). Such an entry counts with the regions a study names, never as a country.
NOT_A_COUNTRY = ("Multi-country", "Not stated", "Europe", "European Union", "America")
_NUM = re.compile(r"\d+(?:[.,]\d+)*")


def _numbers(text):
    """The numbers of a text as floats; thousands separators dropped, a decimal comma read as a point."""
    out = []
    for m in _NUM.findall(str(text or "").replace("\u2212", "-")):
        s = m
        if re.fullmatch(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", s):
            s = s.replace(",", "")
        else:
            s = s.replace(",", ".")
        if s.count(".") > 1:
            continue
        try:
            out.append(float(s))
        except ValueError:
            pass
    return out


def number_in_quote(estimate, quote):
    """True when every number of the estimate stands in the quote, as printed or as the same value in percent (0.041 and
    4.1). An estimate without a number has nothing to check."""
    want = _numbers(estimate)
    if not want:
        return True
    have = _numbers(quote)
    same = lambda a, b: abs(a - b) <= 1e-9 + 1e-6 * max(abs(a), abs(b))
    return all(any(same(w, h) or same(w * 100, h) or same(w, h * 100) for h in have) for w in want)


def load_review():
    """Return ({record_id: (category, route, reason)} to exclude, {record_id: data_source list} to recode)."""
    excl, recode = {}, {}
    if not os.path.exists(REVIEW_CSV):
        return excl, recode
    with open(REVIEW_CSV, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["action"] == "exclude":
                excl[r["record_id"]] = (r["value"], r.get("route", ""), r["reason"])
            elif r["action"] == "set_data_source":
                recode[r["record_id"]] = [s.strip() for s in r["value"].split("|") if s.strip()]
            else:
                raise ValueError(f"unknown review action {r['action']!r} for {r['record_id']}")
    return excl, recode
OUT_JSON = os.path.join(ROOT, "dashboard", "data", "labor_market", "t3_genai.json")


def _split(v):
    return [x.strip() for x in str(v or "").split("|") if x.strip()]


def _year(v):
    m = re.match(r"(\d{4})", str(v or ""))
    return int(m.group(1)) if m else 0


def _none(p, code):
    """The value of an empty list of controls, fixed effects or checks: not applicable in a study without a regression
    (descriptive, or no identification strategy), else the code for 'none'."""
    return "not_applicable" if p["research_design"] == "descriptive" or p["identification_strategy"] == "none" else code


def _places(p):
    """(the countries a study names, the regions it names), from the v3 record. An entry of NOT_A_COUNTRY among the
    countries is a region."""
    coded = _split(p["countries_harmonised"])
    return [c for c in coded if c not in NOT_A_COUNTRY], _split(p["regions_named"]) + [c for c in coded if c in NOT_A_COUNTRY]


def _country_of(p):
    """What the page's charts read: the one country of a single-country study; "Multi-country" when a study names more
    than one country, or a region (alone or beside a country: "United States" with "global" is a global platform, not a
    study of the United States); "Not stated" when it names no place."""
    named, regions = _places(p)
    return named if len(named) == 1 and not regions else ["Multi-country"] if named or regions else ["Not stated"]


def _uncertainty(r):
    """The printed uncertainty of a v3 result as one short string: standard error, interval, p-value or stars."""
    out = []
    if r.get("se"):
        out.append(f"SE {r['se']}")
    if r.get("ci_low") and r.get("ci_high"):
        out.append(f"{r.get('ci_level') or '95'}% CI [{r['ci_low']}, {r['ci_high']}]")
    if r.get("p_value"):
        out.append(f"p = {r['p_value']}")
    elif r.get("stars"):
        out.append(r["stars"])
    return "; ".join(out)


def main():
    # v3 (4 Dec 2026): the papers, estimands and results of labeling/t3/v3/ (scripts/extraction/t3_v3_export.py); the
    # bibliographic fields the v3 record does not carry come from the v2 tables
    with open(V3_PAPERS, newline="", encoding="utf-8") as f:
        v3_papers = list(csv.DictReader(f))
    with open(V3_ESTIMANDS, newline="", encoding="utf-8") as f:
        estimands = {(e["record_id"], e["estimand_id"]): e for e in csv.DictReader(f)}
    with open(V3_RESULTS, newline="", encoding="utf-8") as f:
        v3_results = list(csv.DictReader(f))
    bib = {}
    # v2 for every paper (doi, exposure measure), enriched for authors and date, then the pool's fields for what is still empty
    for path in (V2_PAPERS, PAPERS_CSV, V3_META_CSV):
        if os.path.exists(path):
            with open(path, newline="", encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    b = bib.setdefault(r["record_id"], {})
                    for k in ("doi", "authors", "pub_date", "url", "exposure_measure"):
                        if r.get(k) and not b.get(k):
                            b[k] = r[k]
    instrument = {}
    for (rid, _), e in estimands.items():
        if e.get("instrument") and e["instrument"] not in ("not_applicable", "not_reported") and rid not in instrument:
            instrument[rid] = e["instrument"]

    excl, recode = load_review()
    # who left a study out: a person (the hand review of 3 Dec), the model's own label of fit or of the role of AI (no
    # person has reviewed these), or a rule (thesis, no result, small sample)
    source = {rid: "hand_review" for rid in excl}
    genai = [p for p in v3_papers if p["ai_scope"] == "generative_ai"]
    excluded_reviews = [p["title"] for p in genai if p["is_primary_empirical"] != "1"]
    primary_all = [p for p in genai if p["is_primary_empirical"] == "1"]
    # the scope, in this order: the hand review (labeling/t3/genai_review.csv), the record's own fit, its ai_role, then
    # the sample-size rule (as T1's E17_small_sample: studies of individuals with 200 people or fewer)
    for p in primary_all:
        rid = p["record_id"]
        if rid in excl:
            continue
        if p["fits"] != "yes":
            excl[rid] = (f"fits_{p['fits'] or 'unknown'}", "none", f"The v3 record's own fit: {p['fits']}. {p.get('fit_note', '')}".strip())
            source[rid] = "model_fit_label"
        elif p["ai_role"] != "production_technology":
            source[rid] = "model_role_label"
            excl[rid] = (p["ai_role"] or "unknown_role", "T2" if p["ai_role"] == "adoption_or_use_only" else "T1" if p["ai_role"] in ("no_labour_market_outcome", "applicant_side_ai") else "none",
                         f"v3 ai_role: {p['ai_role']}.")
        elif p["document_type"] == "thesis":
            excl[rid] = ("thesis", "none", "A thesis: left out, as in the first track's document check.")
            source[rid] = "rule"
        elif p["n_results"] == "0":
            excl[rid] = ("no_results", "none", "The v3 record holds no result for this paper.")
            source[rid] = "rule"
        else:
            try:
                n = int(float(p.get("sample_size") or -1))
            except ValueError:
                n = -1
            if p["unit_of_analysis"] == "individual" and 0 < n <= SMALL_SAMPLE_MAX:
                excl[rid] = ("small_sample", "none", f"Study of {n} individuals (rule: {SMALL_SAMPLE_MAX} or fewer, as T1's E17_small_sample).")
                source[rid] = "rule"
    excluded_on_review = [
        {"id": p["record_id"], "title": p["title"], "category": excl[p["record_id"]][0], "source": source[p["record_id"]],
         "route": excl[p["record_id"]][1], "reason": excl[p["record_id"]][2]}
        for p in primary_all if p["record_id"] in excl
    ]
    primary_papers = [p for p in primary_all if p["record_id"] not in excl]
    prim_ids = {p["record_id"] for p in primary_papers}

    task_shift = {}
    if os.path.exists(TASK_SHIFT_CSV):
        with open(TASK_SHIFT_CSV, newline="", encoding="utf-8") as f:
            task_shift = {r["record_id"]: r for r in csv.DictReader(f)}
    papers_out = []
    for p in primary_papers:
        rid, b = p["record_id"], bib.get(p["record_id"], {})
        papers_out.append({
            "id": rid,
            "title": p["title"],
            "doi": b.get("doi", ""),
            "authors": b.get("authors", ""),
            "pub_date": b.get("pub_date", ""),
            "url": b.get("url", ""),
            "scale": p["scale"],
            "design": p["research_design"],
            "id_strategy": p["identification_strategy"],
            "unit": p["unit_of_analysis"],
            "data_source": recode.get(rid) or _split(p["data_source"]),
            "primary_data_source": p["primary_data_source"],
            "ai_role": p["ai_role"],
            "providers": _split(p["data_providers_harmonised"]),
            # v3 names every country a study covers (one lists 163) and the regions ("global", "Asia"); the page's charts read
            # one country a study or "Multi-country" (_country_of), and the full lists are kept beside it
            "countries": _country_of(p),
            "regions_named": _places(p)[1],
            "countries_named": _places(p)[0],
            "ai_measure": p["ai_measure"],
            "exposure_measure": b.get("exposure_measure", "") or p["treatment_intensity_detail"],
            "shock_event": p["shock_event"],
            "shock_date": p["shock_date"],
            "treatment_timing": p["treatment_timing"],
            "treatment_intensity_type": p["treatment_intensity_type"],
            "treatment_intensity_detail": p["treatment_intensity_detail"],
            "post_shock_months": p["post_shock_months"],
            "instrument": instrument.get(rid, "not_applicable"),
            # an empty list in v3 is a regression without them, or no regression at all (a descriptive study): said so, so that
            # every study has a value in the charts. Remote work likewise: "no" in a study without a regression and without
            # controls is not applicable, as in the other fields, not "not controlled"
            "controls_remote_work": ("not_applicable" if p["controls_remote_work"] == "no" and not _split(p["controls_confounders"])
                                     and _none(p, "") == "not_applicable" else p["controls_remote_work"]),
            "controls_confounders": _split(p["controls_confounders"]) or [_none(p, "none_stated")],
            "fixed_effects": _split(p["fixed_effects"]) or [_none(p, "none")],
            "pre_trends_tested": p["pre_trends_tested"],
            "robustness_checks": _split(p["robustness_checks"]) or [_none(p, "none_reported")],
            "robustness_result": p["robustness_result"] or "not_applicable",
            "sector_focus": p["sector_focus"],
            "exposure_channel": p["exposure_channel"],
            "focus_topic": p["focus_topic"],
            "period_start": _year(p["period_start"]),
            "period_end": _year(p["period_end"]),
            "document_type": p["document_type"],
            "task_shift_kind": task_shift.get(rid, {}).get("kind", ""),
            "task_shift_summary": task_shift.get(rid, {}).get("summary", ""),
            "task_shift_group": task_shift.get(rid, {}).get("group", ""),
        })

    corrections = collections.defaultdict(dict)
    if os.path.exists(CORRECTIONS_CSV):
        with open(CORRECTIONS_CSV, newline="", encoding="utf-8") as f:
            for c in csv.DictReader(f):
                corrections[(c["record_id"], c["result_id"])][c["field"]] = c["value"]
    title_of = {p["record_id"]: p["title"] for p in primary_papers}
    review_rows = []          # what a person should look at: findings left off the page, and numbers held back
    findings_out = []
    corrected_shown = []      # the results on the page with a field set by hand (v3_corrections.csv)
    # the findings of the page are the results the paper presents as main; each takes its estimand's polarity, scope and
    # channel, and its own career stage, group and direction
    for r in v3_results:
        if r["record_id"] not in prim_ids or r["is_main"] != "1":
            continue
        if (r["record_id"], r["result_id"]) in corrections:
            r = {**r, **corrections[(r["record_id"], r["result_id"])]}
        e = estimands.get((r["record_id"], r["estimand_id"]), {})
        estimate = r["cell_as_printed"] or r["value"]
        where = ", ".join(x for x in (r["source_label"], r["source_row"] and f"row {r['source_row']}", r["source_column"] and f"column {r['source_column']}") if x)
        # the evidence rule of 3 Dec 2026, on v3 as on v2: a result whose quote is not found in the paper's text is left
        # out; a result whose quote does not contain its number is shown without the number. The quote is the record's own
        # (text_quote) and nothing else: a table result without one is left out, its table cell is not shown as a quotation
        quote = r["text_quote"]
        quote_found = r["text_quote_check"] not in QUOTE_MISSING
        # for the reviewer only: where the number was read from, and whether it stands on the cited page
        row = {"record_id": r["record_id"], "finding": r["result_id"], "estimate": estimate, "estimate_unit": r["unit"],
               "page": r["page"], "quote_check": r["text_quote_check"], "quote": quote or (f"[no quote in the record; read from {where}]" if where else ""),
               "number_on_cited_page": "yes" if r["value_on_page"] == "1" else "no", "title": title_of[r["record_id"]]}
        if NOT_AI_TREATMENT.search(r["exposure"] or "") and not NAMES_AI.search(r["exposure"] or ""):
            review_rows.append({**row, "reason": "not_an_ai_effect", "on_the_page": f"left out: the effect of {r['exposure']}"})
            continue
        if not quote_found:
            review_rows.append({**row, "reason": "quote_not_found", "on_the_page": "finding left out"})
            continue
        held = ""
        if estimate.strip() and not number_in_quote(estimate, quote):
            held = "number_not_in_quote"
            review_rows.append({**row, "reason": held, "on_the_page": "finding shown without its number"})
        elif r["flag"] == "sign_differs_from_statement":
            held = "sign_differs_from_statement"
            review_rows.append({**row, "reason": held, "on_the_page": "finding shown without its number: its sign differs from the text"})
        findings_out.append({
            "pid": r["record_id"],
            "idx": r["result_id"],
            "type": r["outcome_concept"],
            "outcome": r["outcome_variable"] or e.get("outcome_variable", ""),
            "population": r["group"] or e.get("group", ""),
            "comparison": r["exposure"] or e.get("contrast", ""),
            "raw_dir": r["direction_as_stated"],
            "econ_dir": r["economic_direction"],
            "polarity": e.get("outcome_polarity", ""),
            "estimate": "" if held else estimate,
            "unit": "none" if held else r["unit"],
            "kind": r["kind"],
            "uncertainty": "" if held else _uncertainty(r),
            "horizon": r["horizon"],
            "page": r["text_page"] or r["page"],
            "quote": quote,
            "quote_check": r["text_quote_check"],
            "source": r["source_kind"],
            "career_stage": r["career_stage"] or e.get("career_stage", ""),
            "seniority_def": e.get("seniority_definition_type", ""),
            "seniority_cutoff": e.get("seniority_cutoff", ""),
            "job_scope": e.get("job_scope", ""),
            "effect_scope": e.get("effect_scope", ""),
            "channel": e.get("channel", ""),
            "stat_sig": r["stat_sig"],
            "paired_with": r["paired_result_id"],
            "number_held": bool(held),
        })
        if (r["record_id"], r["result_id"]) in corrections:
            corrected_shown.append((r["record_id"], r["result_id"]))

    unique_countries = sorted({
        c for p in papers_out for c in p["countries"]
        if c not in NOT_A_COUNTRY
    })
    on_page_n = sum(1 for x in findings_out if x["quote_check"] == "page")
    n_left_out = sum(1 for r in review_rows if r["reason"] == "quote_not_found")
    n_held = sum(1 for r in review_rows if r["reason"] in ("number_not_in_quote", "sign_differs_from_statement"))
    n_not_ai = sum(1 for r in review_rows if r["reason"] == "not_an_ai_effect")
    by_category = collections.Counter(e["category"] for e in excluded_on_review)
    by_source = collections.defaultdict(collections.Counter)
    for e in excluded_on_review:
        by_source[e["source"]][e["category"]] += 1
    with_finding = {x["pid"] for x in findings_out}
    # the kept records of the track still without a full text: the rows of the latest list of missing PDFs
    lists = sorted(glob.glob(os.path.join(ROOT, "screening", "abstract", "T3", "pdfs", "missing_pdf_2*.csv")))
    n_missing_pdf = None
    if lists:
        with open(lists[-1], newline="", encoding="utf-8") as f:
            n_missing_pdf = sum(1 for _ in csv.DictReader(f))

    payload = {
        "meta": {
            "status": "ai_only",
            "record_version": "t3_record_v3",
            "scope_label": "Generative AI primary empirical studies (T3 record v3)",
            "n_papers": len(papers_out),
            "n_findings": len(findings_out),
            "n_countries": len(unique_countries),         # distinct countries with a single-country study (a multi-country study adds none)
            # every finding on the page has its quote in the paper's text; this is the share whose quote is found on the
            # page the record cites
            "quote_on_page_pct": round(100.0 * on_page_n / max(1, len(findings_out)), 1),
            "n_quotes_on_page": on_page_n,
            "n_findings_left_out": n_left_out,           # quote not found in the text: off the page, for review
            "n_numbers_held": n_held,                    # number not in its quote, or its sign differs from the text: shown without it, for review
            "n_numbers_shown": sum(1 for x in findings_out if x["estimate"].strip()),
            "n_not_ai_effects": n_not_ai,                # the effect of another variable (remote work, routine tasks): off the charts
            "n_hand_corrected": len(corrected_shown),    # results on the page with a direction or career stage set by hand (v3_corrections.csv)
            "n_papers_without_findings": sum(1 for p in papers_out if p["id"] not in with_finding),
            "n_findings_unlinked": sum(1 for x in findings_out if not x["channel"]),   # no estimand: no channel, job scope or seniority definition
            "n_genai_records": len(genai),               # the records this page starts from
            "n_missing_pdf": n_missing_pdf,              # kept at the abstract, no full text yet
            "excluded_non_primary": excluded_reviews,
            "excluded_on_review": excluded_on_review,
            "excluded_by_category": dict(by_category.most_common()),
            # the same, by who left the study out: hand_review (a person), model_fit_label and model_role_label (the v3
            # record's own labels, not reviewed by a person), rule (thesis, no result, small sample)
            "excluded_by_source": {k: dict(by_source[k].most_common()) for k in ("hand_review", "model_fit_label", "model_role_label", "rule") if by_source[k]},
        },
        "papers": papers_out,
        "findings": findings_out,
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    cols = ["record_id", "finding", "reason", "on_the_page", "estimate", "estimate_unit", "page", "quote_check", "quote",
            "number_on_cited_page", "title", "decision", "corrected_estimate", "note"]      # the last three are the reviewer's
    with open(EVIDENCE_REVIEW_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in sorted(review_rows, key=lambda r: (r["reason"], r["record_id"], str(r["finding"]))):
            w.writerow({**r, "decision": "", "corrected_estimate": "", "note": ""})
    print(f"Wrote {OUT_JSON} ({os.path.getsize(OUT_JSON)//1024} KB): {len(papers_out)} papers, {len(findings_out)} main findings, {len(unique_countries)} countries")
    print(f"  left out of scope: {dict(by_category.most_common())}")
    print(f"  for review -> {os.path.relpath(EVIDENCE_REVIEW_CSV, ROOT)}: {n_left_out} findings left out (quote not found in the text), "
          f"{n_held} numbers held back, {n_not_ai} results that are not an effect of AI; {on_page_n} of {len(findings_out)} quotes on the cited page")
    print(f"  {payload['meta']['n_numbers_shown']} numbers shown; {payload['meta']['n_hand_corrected']} results corrected by hand are on the page; "
          f"{payload['meta']['n_papers_without_findings']} studies without a main finding; {payload['meta']['n_findings_unlinked']} findings without an estimand")


if __name__ == "__main__":
    main()
