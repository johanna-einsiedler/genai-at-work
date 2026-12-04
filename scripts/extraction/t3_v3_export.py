#!/usr/bin/env python3
"""The labour-market record v3: from the three passes' answers to one record a paper. No model call.

    python3 -m scripts.extraction.t3_v3_export --disagree FILE   # papers whose two label readings differ and have no third -> FILE
    python3 -m scripts.extraction.t3_v3_export                   # the files under labeling/t3/v3/ listed below

What it does, in this order:

1. Labels (pass A), the first track's rule for repeated readings (the user, 4 Nov 2026, adopted for this track on
   4 Dec 2026): a coded cell on which two readings agree stands; where they differ a third reading decides, the majority
   is adopted and marked `settled`; without a majority the first reading is kept and the cell is `unsettled`, for a
   person. Free text (dataset names, countries as written, notes) is the first reading's and is not voted on.
2. Quotes: every quote is looked up on its page (screening/fulltext_judge.check_quote), and every number of pass B is
   looked up in its printed cell and on its page.
3. Linking: the three passes do not see each other, so each result of pass B is matched to an estimand of pass C by
   what both say in words and codes: the outcome concept, the outcome variable, the group, the career stage and the
   exposure. The best match is taken when it is good enough; the rest is listed in unlinked.csv, not dropped.
4. Fields computed from the others (team_notes/t3_v3_passes.md, section 6): the numbers parsed, significance from the
   p-value, the stars read with the paper's own legend, the interval or the standard error; the economic direction
   from the sign or the authors' words and the outcome's polarity; the paper's channel, remote-work flag, confounders
   addressed and months after the shock; countries and data providers under one name each; pairs of entry-level and
   senior results from one specification.

Files: records.jsonl (everything, one line a paper), papers.csv, estimands.csv, results.csv, specifications.csv,
labels_runs.csv (every voted cell with its readings), unlinked.csv, summary.json.
"""
import argparse
import csv
import difflib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import t3_record as R  # noqa: E402
from . import t3_v3 as V  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = V.OUT
VOTED = list(R.SHARED) + ["primary_data_source", "document_type", "is_primary_empirical", "ai_scope", "ai_role", "sector_focus", "fits",
                          "period_start", "period_end", "sample_size", "n_observations"]
LINK_MIN = 0.45          # the least a result's best match must score to count as linked
SIGNED = ("coefficient", "percent_change", "percentage_point_change", "elasticity")


def answers(rid):
    """{pass: {run: answer}} from the caches."""
    from .llm import Cache
    out = {}
    for p in V.PASSES:
        c = Cache(V.store(p) / f"{rid}.jsonl")
        for run in V.RUNS:
            hit = c.get(V.key(p, run))
            if hit:
                out.setdefault(p, {})[run] = hit["answer"]
    return out


def cell(v):
    """A label value in a form two readings can be compared in."""
    if isinstance(v, list):
        return tuple(sorted(str(x) for x in v))
    return str(v).strip().lower() if isinstance(v, str) else v


def vote(vals):
    """(adopted value, status, dissent) over the readings given in order (r1, r2, r3; missing ones left out)."""
    if len(vals) == 1:
        return vals[0], "one_reading", None
    if cell(vals[0]) == cell(vals[1]):
        return vals[0], "agree", (vals[2] if len(vals) > 2 and cell(vals[2]) != cell(vals[0]) else None)
    if len(vals) == 2:
        return vals[0], "differs", vals[1]
    for i, j, k in ((0, 2, 1), (1, 2, 0)):
        if cell(vals[i]) == cell(vals[j]):
            return vals[i], "settled", vals[k]
    return vals[0], "unsettled", [vals[1], vals[2]]


def labels(A):
    runs = [A[r] for r in V.RUNS if r in A]
    out, cells = dict(runs[0]), {}
    for f in VOTED:
        v, st, dis = vote([x.get(f) for x in runs])
        out[f] = v
        cells[f] = {"status": st, "readings": [x.get(f) for x in runs], **({"dissent": dis} if dis is not None else {})}
    return out, cells


def num(x):
    if x in (None, "", []):
        return None
    s = str(x).replace("−", "-").replace("–", "-").replace(",", "").replace("%", "").strip()
    m = re.search(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", s)
    try:
        return float(m.group(0)) if m else None
    except ValueError:
        return None


WORD = re.compile(r"[a-z0-9]+")
STOP = {"log", "ln", "the", "of", "a", "an", "in", "for", "and", "to", "per", "by", "on", "number", "count", "share", "rate", "all"}


def words(s):
    return [w for w in WORD.findall(str(s or "").lower()) if w not in STOP]


def sim(a, b):
    wa, wb = words(a), words(b)
    if not wa or not wb:
        return 0.0
    return max(difflib.SequenceMatcher(None, " ".join(wa), " ".join(wb)).ratio(), len(set(wa) & set(wb)) / max(1, min(len(set(wa)), len(set(wb)))) * 0.9)


def link_score(r, e):
    s = 0.45 * sim(r["outcome_variable"], e["outcome_variable"]) + 0.25 * sim(r["group"], e["group"])
    s += 0.15 * sim(r["exposure"], " ".join([e["contrast"], e["treatment_intensity_detail"], e["shock_event"].replace("_", " ")]))
    s += 0.10 * (r["career_stage"] == e["career_stage"]) + 0.15 * (r["outcome_concept"] == e["outcome_concept"])
    return round(s, 3)


def link(results, estimands):
    for r in results:
        cand = sorted(((link_score(r, e), e["estimand_id"]) for e in estimands), reverse=True)
        best, second = (cand[0] if cand else (0.0, "")), (cand[1] if len(cand) > 1 else (0.0, ""))
        r["estimand_id"] = best[1] if best[0] >= LINK_MIN else ""
        r["link_score"] = best[0]
        # two estimands that score alike are a real doubt only when they would give the result another reading: another
        # polarity, scope or career stage. Otherwise the result takes the first and what is computed from it is the same
        by = {e["estimand_id"]: e for e in estimands}
        alike = bool(second[1]) and best[0] - second[0] < 0.03
        differ = alike and any(by[best[1]][k] != by[second[1]][k] for k in ("outcome_polarity", "effect_scope", "career_stage", "outcome_concept"))
        r["link_status"] = ("no_estimand" if not cand else "unlinked" if best[0] < LINK_MIN else "ambiguous" if differ else "linked_one_of_alike" if alike else "linked")


LEGEND = [re.compile(r"(\*{1,3})\s*[:=]?\s*(?:denotes?|indicates?)?\s*(?:significan\w*\s*(?:at)?)?\s*p?\s*(?:-value)?\s*[<≤]\s*(0?\.\d+)", re.I),
          re.compile(r"p\s*[<≤]\s*(0?\.\d+)\s*[:=]?\s*(\*{1,3})(?!\*)", re.I),
          re.compile(r"(\*{1,3})[^*\d%]{0,40}?(\d+(?:\.\d+)?)\s*(?:%|percent)", re.I)]


def star_map(legend):
    """{number of stars: threshold} from the paper's own legend; {} when it prints none that can be read."""
    out = {}
    for i, rx in enumerate(LEGEND):
        for m in rx.finditer(legend or ""):
            stars, thr = (m.group(2), m.group(1)) if i == 1 else (m.group(1), m.group(2))
            t = float(thr) / (100 if i == 2 else 1)
            if 0 < t < 0.5:
                out.setdefault(len(stars), t)
    return out


def significance(r, legend):
    """(stat_sig, what it rests on)."""
    if r["kind"] in ("level", "share") and not any(r.get(k) for k in ("p_value", "stars", "se", "ci_low", "t_or_z")):
        return "not_tested_descriptive", ""
    p = num(r["p_value"])
    if p is not None and 0 <= p <= 1:
        return ("significant_p05" if p < 0.05 else "marginal_p10" if p < 0.10 else "null_not_sig"), "p-value"
    n_stars = (r["stars"] or "").count("*") or len(re.findall(r"\*", r["cell_as_printed"] or ""))
    if legend and r["source_kind"] == "table":
        if n_stars in legend:
            t = legend[n_stars]
            return ("significant_p05" if t <= 0.05 else "marginal_p10" if t <= 0.10 else "null_not_sig"), "stars with the paper's legend"
        if n_stars == 0 and num(r["value"]) is not None:
            return "null_not_sig", "no star under the paper's legend"
    lo, hi = num(r["ci_low"]), num(r["ci_high"])
    if lo is not None and hi is not None and r["kind"] in SIGNED and (num(r["ci_level"]) in (None, 95.0)):
        return ("significant_p05" if lo > 0 or hi < 0 else "null_not_sig"), "interval"
    t, v, se = num(r["t_or_z"]), num(r["value"]), num(r["se"])
    z = abs(t) if t is not None else (abs(v / se) if v is not None and se else None)
    if z is not None and r["kind"] in SIGNED + ("other",):
        return ("significant_p05" if z >= 1.96 else "marginal_p10" if z >= 1.645 else "null_not_sig"), ("test statistic" if t is not None else "value over standard error")
    return "not_reported", ("stars without a legend" if n_stars else "")


def direction(r, e, sig):
    """(economic_direction, a flag when the sign and the authors' words disagree)."""
    v = num(r["value"])
    sign = None
    if v is not None and r["kind"] in SIGNED:
        sign = "increase" if v > 0 else "decrease" if v < 0 else "no_clear_change"
    elif v is not None and r["kind"] == "ratio":
        sign = "increase" if v > 1 else "decrease" if v < 1 else "no_clear_change"
    said = r["direction_as_stated"] if r["direction_as_stated"] in ("increase", "decrease", "no_clear_change", "mixed") else None
    flag = "sign_differs_from_statement" if sign in ("increase", "decrease") and said in ("increase", "decrease") and sign != said else ""
    d = said or sign
    pol = (e or {}).get("outcome_polarity")
    if (e or {}).get("effect_scope") == "descriptive_share_or_level" or r["kind"] in ("level", "share") or pol == "reallocation_or_neutral":
        return "reallocation_or_descriptive", flag
    if d is None:
        return "not_determined", flag
    if d == "mixed":
        return "mixed", flag
    if sig == "null_not_sig" or d == "no_clear_change":
        return "no_clear_change", flag
    if pol is None:
        return "polarity_unknown", flag
    up = (d == "increase") == (pol == "higher_is_more_work_or_pay")
    return ("expansion_or_gain" if up else "contraction_or_loss"), flag


COUNTRY = {"us": "United States", "usa": "United States", "u.s.": "United States", "u.s.a.": "United States", "united states of america": "United States",
           "the united states": "United States", "uk": "United Kingdom", "u.k.": "United Kingdom", "great britain": "United Kingdom", "england": "United Kingdom",
           "south korea": "South Korea", "korea": "South Korea", "republic of korea": "South Korea", "the netherlands": "Netherlands", "russian federation": "Russia",
           "people's republic of china": "China", "mainland china": "China", "uae": "United Arab Emirates", "czech republic": "Czechia"}
REGION = re.compile(r"^(europe|european union|eu|eu-?27|oecd|global|worldwide|world|international|many|multiple countries|several countries|asia|africa|americas|"
                    r"latin america|middle east.*|north america|south america|nordic countries|scandinavia|euro area|eurozone|g7|g20|brics)$", re.I)
PROVIDER = [("Lightcast", r"lightcast|burning glass"), ("Revelio Labs", r"revelio"), ("Indeed", r"\bindeed\b"), ("Glassdoor", r"glassdoor"), ("LinkedIn", r"linkedin"),
            ("Upwork", r"upwork"), ("Freelancer.com", r"freelancer\.com|\bfreelancer\b"), ("CPS", r"current population survey|\bcps\b"),
            ("ACS", r"american community survey|\bacs\b"), ("BLS OEWS", r"\boews\b|occupational employment (and wage )?statistics|\boes\b"), ("QCEW", r"\bqcew\b"),
            ("JOLTS", r"\bjolts\b"), ("ADP", r"\badp\b"), ("Compustat", r"compustat"), ("CRSP", r"\bcrsp\b"), ("Anthropic Economic Index", r"anthropic economic index"),
            ("O*NET", r"o\*?net"), ("BOSS Zhipin", r"boss zhipin"), ("Stack Overflow", r"stack ?overflow"), ("GitHub", r"github"), ("Crunchbase", r"crunchbase"),
            ("Eurostat", r"eurostat|\beu-?lfs\b"), ("Fiverr", r"fiverr")]


def harmonise(lab):
    names, regions = [], []
    for c in lab.get("countries") or []:
        k = re.sub(r"\s+", " ", str(c)).strip()
        if not k:
            continue
        (regions if REGION.match(k) else names).append(COUNTRY.get(k.lower(), k))
    text = " ; ".join(lab.get("data_names") or [])
    prov = [name for name, rx in PROVIDER if re.search(rx, text, re.I)]
    return sorted(set(names)), sorted(set(regions)), prov


def months_between(a, b):
    def ym(s):
        m = re.match(r"(\d{4})(?:-(\d{1,2}))?", str(s or ""))
        return (int(m.group(1)), int(m.group(2) or 12)) if m else None
    x, y = ym(a), ym(b)
    return (y[0] - x[0]) * 12 + (y[1] - x[1]) if x and y else None


def build(rid, title, ans, J):
    lab, cells = labels(ans["A"])
    C = (ans.get("C") or {}).get("r1") or {"estimands": []}
    B = (ans.get("B") or {}).get("r1") or {"specifications": [], "results": []}
    _, pages = J.load_text(rid)
    raw = J.raw_pages(rid)[1]
    quotes = Counter()

    def chk(q):
        st = J.check_quote((q or {}).get("quote"), int((q or {}).get("page") or 0), pages) if (q or {}).get("quote") else "empty"
        quotes["found" if st in J.FOUND else "none given" if st == "empty" else "not found"] += 1
        return st
    lab_quotes = {k: chk(lab.get(k)) for k in ("quote_ai_role", "quote_data", "quote_design")}
    ests = []
    for i, e in enumerate(C["estimands"], 1):
        ests.append({"estimand_id": f"E{i}", **e, "quote_check": chk(e.get("quote"))})
    specs = [{**s, "quote_check": chk(s.get("quote"))} for s in B["specifications"]]
    spec_of = {s["spec_id"]: s for s in specs}
    legend = star_map(B.get("star_legend"))
    results = [{"result_id": f"R{i}", **r} for i, r in enumerate(B["results"], 1)]
    link(results, ests)
    # what the matcher in code left open is placed by a model's answer where there is one (t3_v3_link.py): the answer is
    # taken only for a result that was asked about and an estimand that exists; `link_status_code` keeps the code's finding
    from . import t3_v3_link as L
    for r in results:
        r["link_status_code"], r["link_reason"] = r["link_status"], ""
    asked = {r["result_id"] for r in results if r["link_status"] in ("unlinked", "ambiguous")}
    said = L.answer(rid) if asked and ests else {}
    for r in results:
        if r["result_id"] in asked and r["result_id"] in said:
            eid, why = said[r["result_id"]]
            if eid in {e["estimand_id"] for e in ests}:
                r["estimand_id"], r["link_status"], r["link_reason"] = eid, "linked_by_model", why
            elif eid == "":
                r["estimand_id"], r["link_status"], r["link_reason"] = "", "no_estimand_fits", why
    est_of = {e["estimand_id"]: e for e in ests}
    for r in results:
        e = est_of.get(r["estimand_id"])
        v = num(r["value"])
        r["value_num"] = v
        lit = re.sub(r"^[-+−–]", "", (r["value"] or "").strip())
        r["value_in_cell"] = bool(lit) and lit in (r["cell_as_printed"] or "").replace(",", "")
        body = raw.get(int(r.get("page") or 0), "")
        r["value_on_page"] = bool(lit) and lit in body.replace(",", "")
        r["text_quote_check"] = J.check_quote(r["text_quote"], int(r.get("text_page") or 0), pages) if r.get("text_quote") else "empty"
        quotes["found" if r["text_quote_check"] in J.FOUND else "none given" if r["text_quote_check"] == "empty" else "not found"] += 1
        r["stat_sig"], r["stat_sig_from"] = significance(r, legend)
        r["economic_direction"], r["flag"] = direction(r, e, r["stat_sig"])
        r["n_obs"] = (spec_of.get(r["spec_id"]) or {}).get("n_obs") or ""
    # an entry-level result and the senior result of the same specification and outcome
    for r in results:
        r["paired_result_id"] = ""
    for a in results:
        if a["career_stage"] != "entry_level_junior":
            continue
        mates = [b for b in results if b["career_stage"] == "senior_experienced" and b["spec_id"] == a["spec_id"] and b["outcome_concept"] == a["outcome_concept"]
                 and sim(a["outcome_variable"], b["outcome_variable"]) >= 0.6]
        if mates:
            b = max(mates, key=lambda x: sim(a["outcome_variable"], x["outcome_variable"]))
            a["paired_result_id"], b["paired_result_id"] = b["result_id"], a["result_id"]
    main = next((e for e in ests if e["is_main"]), ests[0] if ests else None)
    pref = [s for s in specs if s["is_preferred"]] or specs[:1]
    controls = sorted({c for s in pref for c in s["controls_confounders"]})
    checks = set(B.get("robustness_checks") or [])
    remote = ("yes_main_mechanism" if B.get("remote_work_is_tested_mechanism") else "yes_controlled" if "remote_work_wfh" in controls
              else "robustness_only" if "exclude_remote_capable" in checks else "no" if specs else "not_applicable")
    addressed = set(controls) - {"other"}
    addressed |= {"covid_rebound"} if "exclude_covid_period" in checks else set()
    addressed |= {"remote_work_wfh"} if "exclude_remote_capable" in checks else set()
    addressed |= {"interest_rates_tech_cycle"} if "exclude_tech_or_it" in checks else set()
    chans = {e["channel"] for e in ests} - {"general_undifferentiated"}
    names, regions, prov = harmonise(lab)
    paper = {"exposure_channel": "both_tested_separately" if len(chans) > 1 else (next(iter(chans)) if chans else "general_undifferentiated"),
             "shock_event": (main or {}).get("shock_event", ""), "shock_date": (main or {}).get("shock_date", ""), "treatment_timing": (main or {}).get("treatment_timing", ""),
             "treatment_intensity_type": (main or {}).get("treatment_intensity_type", ""), "treatment_intensity_detail": (main or {}).get("treatment_intensity_detail", ""),
             "post_shock_months": months_between((main or {}).get("shock_date"), lab.get("period_end")),
             "controls_confounders": controls, "fixed_effects": sorted({c for s in pref for c in s["fixed_effects"]}), "controls_remote_work": remote,
             "confounders_addressed": sorted(addressed), "main_spec_varies": len([s for s in specs if s["is_preferred"]]) > 1,
             "pre_trends_tested": B.get("pre_trends_tested", ""), "robustness_checks": sorted(checks), "robustness_result": B.get("robustness_result", ""),
             "star_legend": B.get("star_legend", ""), "countries_harmonised": names, "regions_named": regions, "data_providers_harmonised": prov,
             "pre_trends_quote_check": chk(B.get("pre_trends_quote")), "robustness_quote_check": chk(B.get("robustness_quote"))}
    return {"record_id": rid, "title": title, "prompts": {p: V.phash(p) for p in V.PASSES}, "readings": {p: sorted(ans.get(p) or {}) for p in V.PASSES},
            "labels": lab, "label_cells": cells, "label_quote_checks": lab_quotes, "paper": paper, "estimands": ests, "specifications": specs, "results": results,
            "quotes": dict(quotes)}


def flat(v):
    return "|".join(str(x) for x in v) if isinstance(v, list) else ("" if v is None else int(v) if isinstance(v, bool) else v)


def write_csv(name, rows):
    if not rows:
        return
    cols = list(dict.fromkeys(k for r in rows for k in r))
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--disagree", help="write the ids of papers whose two label readings differ in a voted cell and that have no third reading")
    a = ap.parse_args()
    os.environ.setdefault("FULLTEXT_TIER", "T3")
    from ..screening import fulltext_judge as J
    J.TXT = R.TXT
    inc = R.included()
    if a.disagree:
        ids, two = [], 0
        for r in inc:
            A = answers(r["record_id"]).get("A") or {}
            if "r1" in A and "r2" in A:
                two += 1
                if "r3" not in A and any(cell(A["r1"].get(f)) != cell(A["r2"].get(f)) for f in VOTED):
                    ids.append(r["record_id"])
        Path(a.disagree).write_text("\n".join(ids) + ("\n" if ids else ""))
        print(f"{two} papers with two label readings; {len(ids)} differ in a voted cell and have no third reading -> {a.disagree}")
        return 0
    recs = []
    for r in inc:
        ans = answers(r["record_id"])
        if not all(p in ans and "r1" in ans[p] for p in V.PASSES):
            continue
        recs.append(build(r["record_id"], r["title"], ans, J))
    if not recs:
        print("no paper with all three passes yet"); return 0
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "records.jsonl").open("w", encoding="utf-8") as f:
        for x in recs:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    skip = ("quote_ai_role", "quote_data", "quote_design")
    write_csv("papers.csv", [{"record_id": x["record_id"], "title": x["title"], **{k: flat(v) for k, v in x["labels"].items() if k not in skip},
                              **{k: flat(v) for k, v in x["paper"].items()}, "n_estimands": len(x["estimands"]), "n_results": len(x["results"]),
                              "n_results_linked": sum(1 for r in x["results"] if r["estimand_id"]),
                              "label_cells_settled": sum(1 for c in x["label_cells"].values() if c["status"] == "settled"),
                              "label_cells_unsettled": sum(1 for c in x["label_cells"].values() if c["status"] == "unsettled"),
                              "label_cells_differ_no_third": sum(1 for c in x["label_cells"].values() if c["status"] == "differs")} for x in recs])
    write_csv("estimands.csv", [{"record_id": x["record_id"], **{k: (flat(v) if k != "quote" else v.get("quote")) for k, v in e.items()}, "page": (e.get("quote") or {}).get("page"),
                                 "n_results": sum(1 for r in x["results"] if r["estimand_id"] == e["estimand_id"])} for x in recs for e in x["estimands"]])
    write_csv("results.csv", [{"record_id": x["record_id"], **{k: flat(v) for k, v in r.items()}} for x in recs for r in x["results"]])
    write_csv("specifications.csv", [{"record_id": x["record_id"], **{k: (flat(v) if k != "quote" else v.get("quote")) for k, v in s.items()}, "page": (s.get("quote") or {}).get("page")}
                                     for x in recs for s in x["specifications"]])
    write_csv("labels_runs.csv", [{"record_id": x["record_id"], "field": f, "status": c["status"], "adopted": flat(x["labels"][f]),
                                   **{f"r{i + 1}": flat(v) for i, v in enumerate(c["readings"])}} for x in recs for f, c in x["label_cells"].items()])
    write_csv("unlinked.csv", [{"record_id": x["record_id"], "result_id": r["result_id"], "link_status": r["link_status"], "link_score": r["link_score"], "link_reason": r["link_reason"],
                                "outcome_concept": r["outcome_concept"], "outcome_variable": r["outcome_variable"], "group": r["group"], "exposure": r["exposure"],
                                "cell_as_printed": r["cell_as_printed"], "source": f"{r['source_label']} {r['source_row']} / {r['source_column']}".strip(), "page": r["page"]}
                               for x in recs for r in x["results"] if not r["link_status"].startswith("linked")])
    res = [r for x in recs for r in x["results"]]
    cells = [c for x in recs for c in x["label_cells"].values()]
    q = Counter()
    for x in recs:
        q.update(x["quotes"])
    summary = {"papers": len(recs), "of_included": len(inc), "prompts": recs[0]["prompts"],
               "label_readings": dict(Counter(len(x["readings"]["A"]) for x in recs)), "label_cells": dict(Counter(c["status"] for c in cells)),
               "fits": dict(Counter(x["labels"]["fits"] for x in recs).most_common()), "ai_role": dict(Counter(x["labels"]["ai_role"] for x in recs).most_common()),
               "estimands": sum(len(x["estimands"]) for x in recs), "specifications": sum(len(x["specifications"]) for x in recs), "results": len(res),
               "results_link": dict(Counter(r["link_status"] for r in res).most_common()),
               "results_source": dict(Counter(r["source_kind"] for r in res).most_common()),
               "results_value_in_cell": sum(1 for r in res if r["value_in_cell"]), "results_value_on_page": sum(1 for r in res if r["value_on_page"]),
               "stat_sig": dict(Counter(r["stat_sig"] for r in res).most_common()), "stat_sig_from": dict(Counter(r["stat_sig_from"] or "none" for r in res).most_common()),
               "economic_direction": dict(Counter(r["economic_direction"] for r in res).most_common()),
               "sign_differs_from_statement": sum(1 for r in res if r["flag"]), "paired_results": sum(1 for r in res if r["paired_result_id"]) // 2,
               "quotes": dict(q)}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
