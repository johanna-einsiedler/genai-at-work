#!/usr/bin/env python3
"""Build dashboard/data/labor_market/t3_genai.json from enriched T3 GenAI CSVs."""

import csv
import glob
import json
import os
import re
import collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PAPERS_CSV = os.path.join(ROOT, "labeling", "t3", "genai_enriched_papers.csv")
FINDINGS_CSV = os.path.join(ROOT, "labeling", "t3", "genai_enriched_findings.csv")
# Hand review of the enriched records: exclusions (with ai_role / reason) and field recodes.
REVIEW_CSV = os.path.join(ROOT, "labeling", "t3", "genai_review.csv")
# Agent pass over the v2 quotes: ai_role and the one data source the main outcomes come from.
ROLE_CSV = os.path.join(ROOT, "labeling", "t3", "genai_ai_role.csv")
SMALL_SAMPLE_MAX = 200
# What the page holds back until a person has looked (3 Dec 2026): a finding whose quote is not found in the paper's text, and
# the number of a finding whose quote does not contain it. Both are listed here for review; the build writes the file anew.
EVIDENCE_REVIEW_CSV = os.path.join(ROOT, "labeling", "t3", "genai_evidence_review.csv")
QUOTE_MISSING = ("not_found", "empty", "")
# Coded under countries but no country: left out of the count of named countries (a study on them still counts as multi-country
# or under its own tag in the charts).
NOT_A_COUNTRY = ("Multi-country", "Not stated", "Europe", "European Union")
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


def main():
    with open(PAPERS_CSV, newline="", encoding="utf-8") as f:
        all_papers = list(csv.DictReader(f))
    with open(FINDINGS_CSV, newline="", encoding="utf-8") as f:
        all_findings = list(csv.DictReader(f))

    excl, recode = load_review()
    role = {}
    if os.path.exists(ROLE_CSV):
        with open(ROLE_CSV, newline="", encoding="utf-8") as f:
            role = {r["record_id"]: r for r in csv.DictReader(f)}
    known = {p["record_id"] for p in all_papers}
    missing = (set(excl) | set(recode)) - known
    if missing:
        raise ValueError(f"review rows for unknown record_ids: {sorted(missing)}")

    primary_all = [p for p in all_papers if str(p.get("is_primary_empirical", "")).lower() == "true"]
    excluded_reviews = [p["title"] for p in all_papers if str(p.get("is_primary_empirical", "")).lower() != "true"]
    # Sample-size rule, as T1's E17_small_sample: studies of individuals with 200 people or fewer are left out.
    for p in primary_all:
        try:
            n = int(float(p.get("sample_size") or -1))
        except ValueError:
            n = -1
        if p["record_id"] not in excl and p["unit_of_analysis"] == "individual" and 0 < n <= SMALL_SAMPLE_MAX:
            excl[p["record_id"]] = ("small_sample", "none", f"Study of {n} individuals (rule: {SMALL_SAMPLE_MAX} or fewer, as T1's E17_small_sample).")
    excluded_on_review = [
        {"id": p["record_id"], "title": p["title"], "category": excl[p["record_id"]][0],
         "route": excl[p["record_id"]][1], "reason": excl[p["record_id"]][2]}
        for p in primary_all if p["record_id"] in excl
    ]
    primary_papers = [p for p in primary_all if p["record_id"] not in excl]
    prim_ids = {p["record_id"] for p in primary_papers}

    primary_findings = [x for x in all_findings if x["record_id"] in prim_ids]

    # Compact paper list for client-side filtering and aggregation
    papers_out = []
    for p in primary_papers:
        papers_out.append({
            "id": p["record_id"],
            "title": p["title"],
            "doi": p["doi"],
            "authors": p.get("authors", ""),
            "pub_date": p.get("pub_date", ""),
            "url": p.get("url", ""),
            "scale": p["scale"],
            "design": p["research_design"],
            "id_strategy": p["identification_strategy"],
            "unit": p["unit_of_analysis"],
            "data_source": recode.get(p["record_id"]) or [s.strip() for s in p["data_source"].split("|") if s.strip()],
            "primary_data_source": role.get(p["record_id"], {}).get("primary_data_source", ""),
            "ai_role": role.get(p["record_id"], {}).get("ai_role", ""),
            "providers": [s.strip() for s in p["data_providers_harmonised"].split("|") if s.strip()],
            "countries": [s.strip() for s in p["countries_harmonised"].split("|") if s.strip()],
            "ai_measure": p["ai_measure"],
            "exposure_measure": p["exposure_measure"],
            "shock_event": p["shock_event"],
            "treatment_timing": p["treatment_timing"],
            "treatment_intensity_type": p["treatment_intensity_type"],
            "treatment_intensity_detail": p["treatment_intensity_detail"],
            "instrument": p["instrument"],
            "controls_remote_work": p.get("controls_remote_work", "needs_full_text"),
            "controls_confounders": [s.strip() for s in p.get("controls_confounders", "needs_full_text").split("|") if s.strip()],
            "fixed_effects": [s.strip() for s in p.get("fixed_effects", "needs_full_text").split("|") if s.strip()],
            "pre_trends_tested": p.get("pre_trends_tested", "needs_full_text"),
            "sector_focus": p["sector_focus"],
            "exposure_channel": p["exposure_channel"],
            "focus_topic": p["focus_topic"],
            "period_start": int(p["period_start_year"]) if p["period_start_year"].isdigit() else 0,
            "period_end": int(p["period_end_year"]) if p["period_end_year"].isdigit() else 0,
            "document_type": p["document_type"],
        })

    title_of = {p["record_id"]: p["title"] for p in primary_papers}
    review_rows = []          # what a person should look at: findings left off the page, and numbers held back
    findings_out = []
    for x in primary_findings:
        held = ""
        if x["quote_check"] in QUOTE_MISSING:
            review_rows.append({"record_id": x["record_id"], "finding": x["finding"], "reason": "quote_not_found",
                                "on_the_page": "finding left out", "estimate": x["estimate"], "estimate_unit": x["estimate_unit"],
                                "page": x["page"], "quote_check": x["quote_check"], "quote": x["quote"], "title": title_of[x["record_id"]]})
            continue
        if x["estimate"].strip() and not number_in_quote(x["estimate"], x["quote"]):
            held = "number_not_in_quote"
            review_rows.append({"record_id": x["record_id"], "finding": x["finding"], "reason": held,
                                "on_the_page": "finding shown without its number", "estimate": x["estimate"], "estimate_unit": x["estimate_unit"],
                                "page": x["page"], "quote_check": x["quote_check"], "quote": x["quote"], "title": title_of[x["record_id"]]})
        if held:
            x = {**x, "estimate": "", "estimate_unit": "none", "uncertainty": ""}
        findings_out.append({
            "pid": x["record_id"],
            "idx": int(x["finding"]),
            "type": x["finding_type"],
            "outcome": x["outcome_measure"],
            "population": x["population"],
            "comparison": x["comparison"],
            "raw_dir": x["direction"],
            "econ_dir": x["economic_direction"],
            "polarity": x["outcome_polarity"],
            "estimate": x["estimate"],
            "unit": x["estimate_unit"],
            "uncertainty": x["uncertainty"],
            "horizon": x["horizon"],
            "page": x["page"],
            "quote": x["quote"],
            "quote_check": x["quote_check"],
            "career_stage": x["career_stage"],
            "seniority_def": x["seniority_definition_type"],
            "seniority_cutoff": x["seniority_cutoff"],
            "job_scope": x["job_scope"],
            "effect_scope": x["effect_scope"],
            "channel": x["finding_channel"],
            "stat_sig": x["stat_sig"],
            "number_held": bool(held),
        })

    unique_countries = sorted({
        c for p in papers_out for c in p["countries"]
        if c not in NOT_A_COUNTRY
    })
    on_page = sum(1 for x in findings_out if x["quote_check"] == "page")
    n_left_out = sum(1 for r in review_rows if r["reason"] == "quote_not_found")
    n_held = sum(1 for r in review_rows if r["reason"] == "number_not_in_quote")
    by_category = collections.Counter(e["category"] for e in excluded_on_review)
    # the kept records of the track still without a full text: the rows of the latest list of missing PDFs
    lists = sorted(glob.glob(os.path.join(ROOT, "screening", "abstract", "T3", "pdfs", "missing_pdf_2*.csv")))
    n_missing_pdf = None
    if lists:
        with open(lists[-1], newline="", encoding="utf-8") as f:
            n_missing_pdf = sum(1 for _ in csv.DictReader(f))

    payload = {
        "meta": {
            "status": "ai_only",
            "scope_label": "Generative AI primary empirical studies (T3 first-pass enrichment)",
            "n_papers": len(papers_out),
            "n_findings": len(findings_out),
            "n_countries": len(unique_countries),
            # every finding on the page has its quote in the paper's text; this is the share found on the page the record cites
            "quote_on_page_pct": round(100.0 * on_page / max(1, len(findings_out)), 1),
            "n_quotes_on_page": on_page,
            "n_findings_left_out": n_left_out,           # quote not found in the text: off the page, listed for review
            "n_numbers_held": n_held,                    # number not in its quote: finding shown without it, listed for review
            "n_genai_records": len(all_papers),          # the records this page starts from
            "n_missing_pdf": n_missing_pdf,              # kept at the abstract, no full text yet
            "excluded_non_primary": excluded_reviews,
            "excluded_on_review": excluded_on_review,
            "excluded_by_category": dict(by_category.most_common()),
        },
        "papers": papers_out,
        "findings": findings_out,
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    cols = ["record_id", "finding", "reason", "on_the_page", "estimate", "estimate_unit", "page", "quote_check", "quote", "title",
            "decision", "corrected_estimate", "note"]                      # the last three are the reviewer's
    with open(EVIDENCE_REVIEW_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in sorted(review_rows, key=lambda r: (r["reason"], r["record_id"], int(r["finding"]))):
            w.writerow({**r, "decision": "", "corrected_estimate": "", "note": ""})
    print(f"Wrote {OUT_JSON} ({os.path.getsize(OUT_JSON)//1024} KB): {len(papers_out)} papers, {len(findings_out)} main findings, {len(unique_countries)} countries")
    print(f"  for review -> {os.path.relpath(EVIDENCE_REVIEW_CSV, ROOT)}: {n_left_out} findings left out (quote not found in the text), "
          f"{n_held} numbers held back (not in the quote); {on_page} of {len(findings_out)} quotes on the cited page")


if __name__ == "__main__":
    main()
