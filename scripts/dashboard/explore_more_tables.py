#!/usr/bin/env python3
"""The Exploratory tab's tables for the site's two other data sets (the user, 4 Dec 2026): the labour-market studies and
the occupational exposure measures.

    python3 -m scripts.dashboard.explore_more_tables

Like the experiments' tables (explore_tables.py), these hold nothing but what the site's own pages show, so a query a
language model writes cannot leave the pages' rules. They are read from the two files the pages draw from:

  dashboard/data/labor_market/t3_genai.json   the Labor Market Impacts page: its studies and their findings, each with the
                                              passage it was read from (scripts/dashboard/build_labor_market_data.py). A
                                              number the page holds back for a check is held back here too.
  dashboard/data/adoption/exposure_panel.json the Adoption & Exposure page: the published exposure indices by occupation
                                              and the page's composites (scripts/exposure/build.py).

  explore_service/data/lm_findings.json       one row per finding, with the properties of its study a question may group by
  explore_service/data/lm_papers.json         one row per study
  explore_service/data/lm_evidence.json       per finding, the passage it was read from (200 characters) and its page
  explore_service/data/exposure_scores.json   one row per occupation and measure, at six levels of occupation: the score
  explore_service/data/exposure_occupations.json  one row per occupation and level: title, major group, employment
  explore_service/data/exposure_measures.json one row per measure: its paper, year, kind, scale and what it measures
                                              (the service joins the three into its table `exposure`, engine.py)
  explore_service/data/exposure_correlations.json        the page's correlations between two measures over occupations
  explore_service/data/exposure_usage_correlations.json  the page's correlations of a measure with observed AI usage
  explore_service/data/tables.json            gains `datasets`: counts and the columns with their meaning and values
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DASH = ROOT / "dashboard"
OUT = ROOT / "explore_service" / "data"
LM = DASH / "data" / "labor_market" / "t3_genai.json"
EXPO = DASH / "data" / "adoption" / "exposure_panel.json"
LABELS_JS = DASH / "js" / "labor_shared.js"
QUOTE_CHARS = 200          # as the experiments' passages (publishers' text-mining terms)
LM_STATUS = "Preliminary: extracted by a language model, not yet audited by a person"

# ── the labour-market studies ───────────────────────────────────────────────────────────────────────────────────────────
LM_COLUMNS = {
    "finding_id": "the finding's id (study id, a colon, the result's label in the study's record, e.g. '0d026eed1880:R3'); unique",
    "pid": "the study's id", "study": "the study's short reference, e.g. 'Impink & Raj (2024)'", "year": "year of the paper",
    "outcome_type": "the kind of labour-market outcome (code)", "outcome_type_label": "the kind of labour-market outcome (label)",
    "outcome": "the outcome as the paper measures it (free text)", "population": "the workers, firms, jobs or occupations the finding is about (free text)",
    "comparison": "what is compared with what (free text)",
    "direction": "what the outcome did, in the authors' words",
    "economic_direction": "the same read for workers",
    "significance": "the test of the finding, read from the p-value, stars, interval or test statistic the paper prints",
    "estimate": "the number as the paper prints it, with its stars (text: units differ between findings, so it is shown, never averaged); NULL when the paper "
                "gives none or when the page holds the number back for a check",
    "estimate_unit": "the unit of the estimate",
    "uncertainty": "the standard error, interval or p-value as the paper prints it (text)", "horizon": "the period the finding is about, where the paper says",
    "number_held": "true when the paper prints a number that the page holds back until a person has checked it (the passage the finding was read from does not contain it)",
    "career_stage": "whose jobs",
    "job_scope": "which jobs",
    "effect_scope": "what kind of statement the finding is",
    "channel": "the channel the paper reads the finding through",
    "design": "the study's research design (code)",
    "identification": "how the study makes its comparison (code)",
    "scale": "the level the study looks at", "unit_of_analysis": "the unit of the study's data",
    "data_source": "the one source the study's main outcomes come from (code)", "data_source_label": "the source (label)",
    "ai_measure": "how AI enters the study",
    "exposure_type": "how exposure or treatment is measured (code)", "exposure_type_label": "how exposure or treatment is measured (label)",
    "shock_event": "the event the study uses, e.g. chatgpt_nov2022; none for a study without one (code)", "shock_event_label": "the event (label)",
    "sector": "the sector the study is about (code)", "sector_label": "the sector (label)", "focus_topic": "the topic of the paper's question",
    "document_type": "the kind of document",
    "countries": "the places the study's data cover, a list: the countries the study names (e.g. ['United States'], or several). A study of more than one country, or of a region "
                 "or the whole world, also carries the entry 'Multi-country' (alone when it names no country); a study that names no place has the one entry 'Not stated'. These two "
                 "entries are no country: leave them out (`country NOT IN ('Multi-country', 'Not stated')`) when the question is how many countries, and keep them as rows when it is "
                 "which places the studies cover. A single-country study is one without the entry 'Multi-country'. "
                 "Test with list_contains(countries, 'United States'); count by country with unnest(countries)",
    "period_start": "first year of the study's data", "period_end": "last year of the study's data",
}
# The codes of the columns a question filters on, with a word on those that need one. The meaning of such a column names the
# codes that occur in the page's data file, and only those (in the order of how many findings have them): a code the record
# no longer uses leaves the text, a new one enters it, and the script says so when it has no word for it here. None of this is
# guessed: the words follow scripts/extraction/t3_v3_export.py (significance, direction) and team_notes/t3_v3_extraction_spec.md.
LM_NULL = "NULL where the record links the finding to no estimand"
LM_CODES = {
    "direction": {"increase": "", "decrease": "", "no_clear_change": "", "mixed": "", "not_stated": "the authors give no direction in words"},
    "economic_direction": {"expansion_or_gain": "more work, pay or demand", "contraction_or_loss": "less work, pay or demand",
                           "reallocation_or_descriptive": "a shift between tasks, skills or groups, or a described level or share",
                           "no_clear_change": "not significant, or described as no change", "mixed": "the authors call it mixed",
                           "polarity_unknown": "a direction is stated, but the record does not say whether more of this outcome is a gain for workers",
                           "not_determined": "neither the authors' words nor a signed number give a direction"},
    "significance": {"significant_p05": "", "marginal_p10": "", "null_not_sig": "", "not_tested_descriptive": "a level or share without a test",
                     "not_reported": "no test that can be read from what the paper prints"},
    "estimate_unit": {"percent": "", "percentage_points": "", "log_points": "", "level": "", "standard_deviations": "", "share": "", "other": "",
                      "none": "no number is shown: the paper gives none, or the page holds it back"},
    "career_stage": {"all_workers": "", "entry_level_junior": "", "junior_vs_senior_gap": "the gap, a ratio or the junior share relative to senior", "senior_experienced": "",
                     "mid_career": "", "other": ""},
    "job_scope": {"overall_market": "", "exposed_or_specific_roles": "", "ai_specific_jobs_or_skills": "", "complementary_or_augmented_roles": ""},
    "effect_scope": {"relative_comparison": "more exposed against less exposed, treated against control", "aggregate_level": "", "descriptive_share_or_level": ""},
    "channel": {"automation_substitution": "", "augmentation_complementarity": "", "general_undifferentiated": "the paper does not separate the two"},
    "design": {"natural_experiment": "exposure from an outside event such as the release of ChatGPT", "observational": "AI use or exposure as it occurs, no assignment and no outside event",
               "descriptive": "no comparison", "field_rct": "", "other": ""},
    "identification": {"difference_in_differences": "", "regression_adjustment": "", "none": "", "interrupted_time_series": "", "pre_post": "", "instrumental_variable": "",
                       "random_assignment": "", "regression_discontinuity": "", "matching": "", "other": ""},
    "scale": {"macro": "labour markets, occupations, regions", "meso": "firms", "micro": "workers"},
    "unit_of_analysis": {"occupation": "", "individual": "", "firm": "", "region_or_country": "", "other": ""},
    "ai_measure": {"exposure": "an index or score of potential exposure", "adoption": "actual use by firms or workers", "ai_skill_demand": "AI skills asked for in job advertisements",
                   "observed_usage": "use observed in logs of an AI tool", "experimental_access": ""},
    "document_type": {"journal_article": "", "working_paper_or_preprint": "", "conference_paper": "", "thesis": "", "other": ""},
}
LM_LISTED = ["outcome_type", "direction", "economic_direction", "significance", "estimate_unit", "career_stage", "job_scope", "effect_scope", "channel", "design",
             "identification", "scale", "unit_of_analysis", "data_source", "ai_measure", "exposure_type", "shock_event", "sector", "focus_topic", "document_type"]
LM_PAPER_COLUMNS = (("pid", "the study's id"), ("study", "short reference"), ("title", "title"), ("authors", "the authors"), ("year", "year"), ("doi", "DOI"), ("url", "link"),
                    ("document_type", "kind of document"), ("exposure_measure", "the exposure or adoption measure, in the paper's words"), ("providers", "the data providers, a list"))


def js_labels():
    """The labels of the labour-market page's codes, read from the page's own file (js/labor_shared.js)."""
    out = {}
    for m in re.finditer(r'^\s+([a-z0-9_]+):\s*"([^"]+)",?\s*$', LABELS_JS.read_text(encoding="utf-8"), re.M):
        out.setdefault(m.group(1), m.group(2))
    return out


def code_meaning(name, rows):
    """A coded column's meaning: its lead text, then the codes that occur in `rows`, most frequent first, each with its word."""
    known, seen = LM_CODES[name], Counter(r[name] for r in rows if r[name] is not None)
    new = [c for c in seen if c not in known]
    if new:
        print(f"explore_more_tables: no word in LM_CODES for {name} = {', '.join(sorted(new))} (named in the column's meaning without one)", file=sys.stderr)
    codes = ", ".join(c + (f" ({known[c]})" if known.get(c) else "") for c, _ in seen.most_common())
    return f"{LM_COLUMNS[name]}: {codes}" + (f"; {LM_NULL}" if any(r[name] is None for r in rows) else "")


def title_ref(title, words):
    """The first words of a title, for a study without authors: 'The Most Exposed Sector Meets…'."""
    w = " ".join(str(title or "").split()).split(" ")
    return (" ".join(w[:words]).rstrip(" :;,.-–—") + ("…" if len(w) > words else "")) if w and w[0] else "Untitled study"


def surname(name):
    name = " ".join(str(name).split())
    return name.split(",")[0].strip() if "," in name else (name.split(" ")[-1] if name else "")


def short_ref(authors, year, title="", words=5):
    """'Impink & Raj (2024)' from the authors as the page lists them ('Given Family; …' or 'Family, G.; …'). A study without
    authors is named by the first words of its title: '"The Most Exposed Sector Meets…" (2026)'."""
    au = [surname(a) for a in str(authors or "").split(";") if a.strip() and a.strip().lower() != "et al."]
    who = au[0] if len(au) == 1 else f"{au[0]} & {au[1]}" if len(au) == 2 else f"{au[0]} et al." if au else f"\u201c{title_ref(title, words)}\u201d"
    return f"{who} ({year})" if year else who


def _year(v):
    m = re.match(r"(\d{4})", str(v or ""))
    return int(m.group(1)) if m else None


def labour_market():
    d = json.loads(LM.read_text(encoding="utf-8"))
    lab = js_labels()
    refs = Counter()
    papers, by = [], {}
    for p in d["papers"]:
        year = _year(p.get("pub_date"))
        ref = short_ref(p.get("authors"), year, p.get("title"))
        if not str(p.get("authors") or "").strip():                 # by title: more of the title where five words are not enough to tell two studies apart
            for words in (5, 8, 12):
                ref = short_ref("", year, p.get("title"), words)
                if not refs[ref]:
                    break
        refs[ref] += 1
        row = {"pid": p["id"], "study": ref, "title": p.get("title"), "authors": p.get("authors") or None, "year": year, "doi": p.get("doi") or None, "url": p.get("url") or None,
               "document_type": p.get("document_type") or None, "exposure_measure": p.get("exposure_measure") or None, "providers": list(p.get("providers") or [])}
        papers.append(row); by[p["id"]] = (p, row)
    seen = Counter()
    for row in papers:                                    # two studies with one reference: a, b … in the order of the page's file
        if refs[row["study"]] > 1:
            seen[row["study"]] += 1
            base = row["study"]
            row["study"] = re.sub(r"\((\d{4})\)$", lambda m: f"({m.group(1)}{'abcdefghijklmnop'[seen[base] - 1]})", base) if re.search(r"\(\d{4}\)$", base) else f"{base} [{seen[base]}]"
    code = lambda v: (str(v).strip() or None) if v is not None else None
    # the places a study covers: the countries it names (`countries_named`; the page's own `countries` holds one country or
    # 'Multi-country' only), with the page's 'Multi-country' or 'Not stated' kept as an entry, so that a question can find a
    # study by any country it covers and can still tell a single-country study from the others
    def places(p):
        page = list(p.get("countries") or [])
        named = list(p.get("countries_named") or []) if "countries_named" in p else [c for c in page if c not in ("Multi-country", "Not stated")]
        return named + [c for c in page if c in ("Multi-country", "Not stated") and c not in named] if named else page
    findings, evidence = [], {}
    for f in d["findings"]:
        p, prow = by[f["pid"]]
        fid = f"{f['pid']}:{f['idx']}"
        held = bool(f.get("number_held"))
        est = code(f.get("estimate"))
        row = {"finding_id": fid, "pid": f["pid"], "study": prow["study"], "year": prow["year"],
               "outcome_type": code(f.get("type")), "outcome_type_label": lab.get(f.get("type"), str(f.get("type") or "").replace("_", " ")),
               "outcome": code(f.get("outcome")), "population": code(f.get("population")), "comparison": code(f.get("comparison")),
               "direction": code(f.get("raw_dir")), "economic_direction": code(f.get("econ_dir")), "significance": code(f.get("stat_sig")),
               "estimate": None if held else est, "estimate_unit": code(f.get("unit")), "uncertainty": None if held else code(f.get("uncertainty")), "horizon": code(f.get("horizon")),
               "number_held": held, "career_stage": code(f.get("career_stage")), "job_scope": code(f.get("job_scope")), "effect_scope": code(f.get("effect_scope")), "channel": code(f.get("channel")),
               "design": code(p.get("design")), "identification": code(p.get("id_strategy")), "scale": code(p.get("scale")), "unit_of_analysis": code(p.get("unit")),
               "data_source": code(p.get("primary_data_source")), "data_source_label": lab.get(p.get("primary_data_source"), str(p.get("primary_data_source") or "").replace("_", " ")),
               "ai_measure": code(p.get("ai_measure")),
               "exposure_type": code(p.get("treatment_intensity_type")), "exposure_type_label": lab.get(p.get("treatment_intensity_type"), str(p.get("treatment_intensity_type") or "").replace("_", " ")),
               "shock_event": code(p.get("shock_event")), "shock_event_label": lab.get(p.get("shock_event"), str(p.get("shock_event") or "").replace("_", " ")),
               "sector": code(p.get("sector_focus")), "sector_label": lab.get(p.get("sector_focus"), str(p.get("sector_focus") or "").replace("_", " ")),
               "focus_topic": code(p.get("focus_topic")), "document_type": code(p.get("document_type")), "countries": places(p),
               "period_start": _year(p.get("period_start")), "period_end": _year(p.get("period_end"))}
        findings.append(row)
        q = " ".join(str(f.get("quote") or "").split())
        pg = str(f.get("page") or "").strip()
        evidence[fid] = [{"text": q[:QUOTE_CHARS], "page": int(pg) if pg.isdigit() else (pg or None), "source": None}] if q else []
    ids = [f["finding_id"] for f in findings]
    assert len(set(ids)) == len(ids), "finding ids are not unique"
    assert len({p["study"] for p in papers}) == len(papers), "study references are not unique"
    cols = []
    for name in findings[0]:
        c = {"name": name, "meaning": code_meaning(name, findings) if name in LM_CODES else LM_COLUMNS.get(name, "")}
        if name in LM_LISTED:
            label = name + "_label" if name + "_label" in findings[0] else None
            seen_v = {}
            for f in findings:
                v = f[name]
                if v is None:
                    continue
                seen_v.setdefault(v, {"value": v, "label": f[label] if label else None, "studies": set()})["studies"].add(f["pid"])
            c["values"] = sorted(({"value": x["value"], **({"label": x["label"]} if x["label"] else {}), "studies": len(x["studies"])} for x in seen_v.values()), key=lambda x: -x["studies"])
        cols.append(c)
    countries = Counter(c for p in d["papers"] for c in places(p))
    meta = {"source": "dashboard/data/labor_market/t3_genai.json", "status": LM_STATUS, "findings": len(findings), "studies": len(papers),
            "with_number": sum(1 for f in findings if f["estimate"]), "numbers_held": sum(1 for f in findings if f["number_held"]), "with_passage": sum(1 for v in evidence.values() if v),
            "columns": cols, "paper_columns": [{"name": k, "meaning": m} for k, m in LM_PAPER_COLUMNS],
            "countries": [{"value": k, "studies": n} for k, n in countries.most_common()]}
    return findings, papers, evidence, meta


# ── the exposure measures ───────────────────────────────────────────────────────────────────────────────────────────────
LEVELS = (  # (level, key in the page's file, the row's code, the code of its top group, in words)
    ("soc_major", "major_soc", "major_soc", "major_soc", "the 22 major groups of the US SOC 2018"),
    ("soc_broad", "broad_soc", "broad_soc", "major_soc", "the broad occupations of the US SOC 2018"),
    ("soc_detailed", "detailed_soc", "soc2018", "major_soc", "the detailed occupations of the US SOC 2018"),
    ("isco_major", "isco08_major", "isco08_1d", "isco08_1d", "the 9 major groups of ISCO-08"),
    ("isco_2digit", "isco08_2digit", "isco08_2d", "isco08_1d", "the sub-major groups of ISCO-08"),
    ("isco_4digit", "isco08", "isco08", "isco08_1d", "the unit groups of ISCO-08"),
)
COMPOSITES = (
    ("composite_pre_genai", "pre_genai_pctile", "Pre-GenAI composite", "pre_genai",
     "the page's composite of the indices from before generative AI: the mean of an occupation's percentile ranks on them (at least two)"),
    ("composite_post_genai", "post_genai_pctile", "Post-GenAI composite", "post_genai",
     "the page's composite of the indices of the generative-AI era, the observed-usage index left out: the mean of an occupation's percentile ranks on them (at least two)"),
    ("composite_all", "all_exposure_pctile", "All-indices composite", "all",
     "the page's composite of all indices but the observed-usage one: the mean of an occupation's percentile ranks on them (at least two)"),
)
EXPO_COLUMNS = {
    "level": "the level of occupation the row is at; always put one level in `where`",
    "code": "the occupation's code at that level", "occupation": "the occupation's title",
    "major_group_code": "the code of the major group the occupation belongs to (SOC major group, or ISCO-08 major group)", "major_group": "that major group's title",
    "employment": "US employment of the occupation (BLS OEWS 2021), the weight the page rolls scores up with; NULL where the page has none",
    "measure": "the exposure measure (code); see the list of measures", "measure_label": "the measure's short name",
    "era": "pre_genai (indices from before generative AI), post_genai, robotics, or all (the composite of all indices)",
    "category": "the kind of measure: task_llm (tasks rated for what a language model can do), ability, patent, benchmark, automation, ml_rubric, rl, observed "
                "(from observed AI usage), robotics, composite",
    "score": "the occupation's score on the measure, on the measure's own scale (see `scale` in `measures`): scores of different measures are not comparable. "
             "A composite's score is a percentile from 0 to 100",
}
MEASURE_COLUMNS = (("measure", "the measure's code"), ("measure_label", "short name"), ("label", "full name"), ("paper", "the paper it comes from"), ("year", "year of the paper"),
                   ("era", "pre_genai, post_genai, robotics or all"), ("category", "the kind of measure"), ("scale", "the scale of its scores"), ("description", "what it measures"),
                   ("native_taxonomies", "the occupation classification it was published in, a list"))


CORR_LEVELS = (("soc2018", "soc_detailed"), ("broad_soc", "soc_broad"), ("isco08", "isco_4digit"), ("detailed_soc", "soc_detailed"))   # the page's key, the level
USAGE = {"anth_global": "Anthropic Economic Index (global usage)", "oai_global": "OpenAI Signals (global usage)", "atlas_global": "Google ATLAS (global usage)",
         "adoption_mean_pctile": "the mean percentile of the three usage sources"}
CORR_COLUMNS = (("level", "the level of occupation the correlation is computed over: soc_detailed, soc_broad or isco_4digit"), ("measure_a", "one measure (code)"), ("measure_b", "the other measure (code)"),
                ("occupations", "the number of occupations that have both"), ("pearson", "the Pearson correlation of the two scores"), ("spearman", "the Spearman rank correlation"))
USAGE_COLUMNS = (("level", "soc_detailed or soc_broad"), ("measure", "the exposure measure (code)"), ("usage_source", "the source of observed AI usage by occupation (code)"),
                 ("usage_source_label", "the source (label)"), ("occupations", "the number of occupations that have both"), ("pearson", "the Pearson correlation of exposure score and usage share"),
                 ("spearman", "the Spearman rank correlation"))


def correlations(d):
    """The page's own correlations, as rows: between two measures, and between a measure and observed usage."""
    level = dict(CORR_LEVELS)
    pairs = [{"level": level[k], "measure_a": a, "measure_b": b, "occupations": v.get("n"), "pearson": v.get("pearson"), "spearman": v.get("spearman")}
             for k, m in (d.get("exposure_matrix") or {}).items() if k in level for a, row in m.items() for b, v in row.items() if a != b and isinstance(v, dict)]
    usage = [{"level": level[k], "measure": a, "usage_source": u, "usage_source_label": USAGE[u], "occupations": v.get("n"), "pearson": v.get("pearson"), "spearman": v.get("spearman")}
             for k, m in (d.get("exposure_vs_adoption") or {}).items() if k in level for a, row in m.items() for u, v in row.items() if u in USAGE and isinstance(v, dict)]
    return pairs, usage


def exposure():
    d = json.loads(EXPO.read_text(encoding="utf-8"))
    specs = d["meta"]["measures"]
    measures = [{"measure": m["id"], "measure_label": m["short_label"], "label": m["label"], "paper": m["paper"], "year": int(m["year"]) if str(m.get("year") or "").isdigit() else None,
                 "era": m["era"], "category": m["category"], "scale": m["scale"], "description": m["description"], "native_taxonomies": list(m.get("native_taxonomies") or [])} for m in specs]
    measures += [{"measure": mid, "measure_label": label, "label": label, "paper": "this site (Adoption & Exposure page)", "year": None, "era": era, "category": "composite",
                  "scale": "0–100 mean percentile", "description": what, "native_taxonomies": []} for mid, _, label, era, what in COMPOSITES]
    of = {m["measure"]: m for m in measures}
    titles = {lv: {r[code]: r["title"] for r in d[key]} for lv, key, code, _, _ in LEVELS}
    rows, occupations, counts = [], [], {}
    for lv, key, code, top, _ in LEVELS:
        top_titles = titles["soc_major"] if lv.startswith("soc") else titles["isco_major"]
        counts[lv] = len(d[key])
        for r in d[key]:
            occupations.append({"level": lv, "code": str(r[code]), "occupation": r["title"], "major_group_code": str(r[top]), "major_group": top_titles.get(r[top]), "employment": r.get("emp")})
            vals = [(mid, v) for mid, v in (r.get("scores") or {}).items()] + [(mid, r.get(k)) for mid, k, *_ in COMPOSITES]
            for mid, v in vals:
                if v is None or mid not in of:
                    continue
                rows.append({"level": lv, "code": str(r[code]), "measure": mid, "score": v})
    assert len({(o["level"], o["code"]) for o in occupations}) == len(occupations), "an occupation code stands twice at one level"
    cover = Counter((r["level"], r["measure"]) for r in rows)
    for m in measures:
        m["occupations"] = {lv: cover.get((lv, m["measure"]), 0) for lv, *_ in LEVELS}
    cols = [{"name": k, "meaning": v} for k, v in EXPO_COLUMNS.items()]
    pairs, usage = correlations(d["correlations"])
    known = {m["measure"] for m in measures}
    pairs = [x for x in pairs if x["measure_a"] in known and x["measure_b"] in known]; usage = [x for x in usage if x["measure"] in known]
    meta = {"source": "dashboard/data/adoption/exposure_panel.json", "rows": len(rows), "measures": len(specs), "composites": len(COMPOSITES),
            "correlations": len(pairs), "usage_correlations": len(usage),
            "correlation_columns": [{"name": k, "meaning": m} for k, m in CORR_COLUMNS], "usage_correlation_columns": [{"name": k, "meaning": m} for k, m in USAGE_COLUMNS],
            "usage_sources": [{"value": k, "label": v} for k, v in USAGE.items()],
            "weights": d["meta"].get("weight_note"), "levels": [{"value": lv, "what": what, "occupations": counts[lv]} for lv, _, _, _, what in LEVELS],
            "columns": cols, "measure_columns": [{"name": k, "meaning": m} for k, m in MEASURE_COLUMNS],
            "measure_list": [{k: m[k] for k in ("measure", "label", "era", "category", "scale", "description")} | {"occupations_soc_detailed": m["occupations"]["soc_detailed"], "occupations_isco_4digit": m["occupations"]["isco_4digit"]}
                             for m in measures]}
    return rows, occupations, measures, pairs, usage, meta


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    findings, papers, evidence, lm_meta = labour_market()
    rows, occupations, measures, pairs, usage, ex_meta = exposure()
    dump = lambda name, obj: (OUT / name).write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
    dump("lm_findings.json", findings); dump("lm_papers.json", papers); dump("lm_evidence.json", evidence)
    dump("exposure_scores.json", rows); dump("exposure_occupations.json", occupations); dump("exposure_measures.json", measures)
    dump("exposure_correlations.json", pairs); dump("exposure_usage_correlations.json", usage)
    f = OUT / "tables.json"
    meta = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    meta["datasets"] = {"labour_market": lm_meta, "exposure": ex_meta}
    f.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"labour market: {lm_meta['findings']} findings of {lm_meta['studies']} studies ({lm_meta['with_number']} with a number, {lm_meta['numbers_held']} held, {lm_meta['with_passage']} with a passage)")
    print(f"exposure: {ex_meta['rows']:,} scores of {ex_meta['measures']} measures and {ex_meta['composites']} composites at {len(ex_meta['levels'])} levels: "
          + ", ".join(f"{x['value']} {x['occupations']}" for x in ex_meta["levels"]) + f"; {len(pairs):,} correlations between measures, {len(usage)} with observed usage")
    return 0


if __name__ == "__main__":
    sys.exit(main())
