#!/usr/bin/env python3
"""Build dashboard/data/labor_market/t3_genai.json from enriched T3 GenAI CSVs."""

import csv
import json
import os
import collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PAPERS_CSV = os.path.join(ROOT, "labeling", "t3", "genai_enriched_papers.csv")
FINDINGS_CSV = os.path.join(ROOT, "labeling", "t3", "genai_enriched_findings.csv")
OUT_JSON = os.path.join(ROOT, "dashboard", "data", "labor_market", "t3_genai.json")


def main():
    with open(PAPERS_CSV, newline="", encoding="utf-8") as f:
        all_papers = list(csv.DictReader(f))
    with open(FINDINGS_CSV, newline="", encoding="utf-8") as f:
        all_findings = list(csv.DictReader(f))

    primary_papers = [p for p in all_papers if str(p.get("is_primary_empirical", "")).lower() == "true"]
    excluded_reviews = [p["title"] for p in all_papers if str(p.get("is_primary_empirical", "")).lower() != "true"]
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
            "data_source": [s.strip() for s in p["data_source"].split("|") if s.strip()],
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

    findings_out = []
    for x in primary_findings:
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
        })

    unique_countries = sorted({
        c for p in papers_out for c in p["countries"]
        if c not in ("Multi-country", "Not stated")
    })
    quote_verified = sum(1 for x in findings_out if x["quote_check"] not in ("not_found", "empty", ""))

    payload = {
        "meta": {
            "status": "ai_only",
            "scope_label": "Generative AI primary empirical studies (T3 first-pass enrichment)",
            "n_papers": len(papers_out),
            "n_findings": len(findings_out),
            "n_countries": len(unique_countries),
            "quote_verified_pct": round(100.0 * quote_verified / max(1, len(findings_out)), 1),
            "excluded_non_primary": excluded_reviews,
        },
        "papers": papers_out,
        "findings": findings_out,
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Wrote {OUT_JSON} ({os.path.getsize(OUT_JSON)//1024} KB): {len(papers_out)} papers, {len(findings_out)} main findings, {len(unique_countries)} countries")


if __name__ == "__main__":
    main()
