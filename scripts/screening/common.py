#!/usr/bin/env python3
"""Shared definitions for the screening stage: criteria, decision rule, statistics.

    python3 -m scripts.screening.common --selftest

Everything that both humans and the model answer is listed once here, in the
order used by the label sheets and by the model's output schema, so the two
cannot drift apart. The decision rule lives here too, because it is applied to
the model's aggregated answers and to the human reference labels alike.

Three-valued answers: "true" (criterion met), "false" (clearly not met), and
"unclear" (the text does not let you decide). Unclear keeps a paper in.

Decision rule, per tier:
  criterion over runs   all true -> true; all false -> false; otherwise unclear
  tier verdict          all criteria true -> include (directly)
                        any criterion false -> exclude
                        otherwise -> full_text
  record                excluded only if every tier excludes it
"""

import argparse
import csv
import json
import math
import os
import sys
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT))
    __package__ = "scripts.screening"
# Mock runs point this at a scratch directory so the real sheets are never touched.
from ..paths import ABSTRACT as SCREEN, ABSTRACTS, CRITERIA as CRITERIA_FILE, PDFS, FULLTEXT_T1  # noqa: E402,F401

TIERS = ["T1", "T2", "T3"]
CRITERIA = {
    "T1": ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design"],
    "T2": ["t2_construct", "t2_unit_work", "t2_measurement_contribution", "t2_quantitative"],
    "T3": ["t3_ai_treatment_exposure", "t3_labour_outcome", "t3_data", "t3_mapped_units"],
}
ALL_CRITERIA = [c for t in TIERS for c in CRITERIA[t]]
# Recorded, never judged: the sample size (an integer, -1 if not stated). The
# size criterion (more than 200 people) is the sample-size gate's (n_first.py). Who did the task is an
# extraction variable (sample population type), not a screening field.
RECORDED = ["t1_n"]
# The abstract-stage sample-size gate (the user, 24 Nov 2026): a record is excluded from T1 when every run reads a
# sample of N_GATE_ABSTRACT people or fewer, the full-text rule's threshold; a run that reads no number (-1) blocks the
# gate (the judge gives no certainty; the agreement of the runs stands in for it). Checked against the 675 records the
# abstract stage kept (scripts/screening/n_gate_check.py): it would have dropped 299, 279 of which were read in full and
# 278 failed the full-text gate or were routed; one of the 122 included papers would have been lost, whose abstract
# names the 124 students of its two main arms and whose full text analyses 246. In force for records screened from
# N_GATE_SINCE on (evaluate.py applies it by the date of the runs), so the pool screened in October 2026 keeps its
# record and its flow figure.
N_GATE_ABSTRACT = 200
N_GATE_SINCE = "2026-11-24"
PARTICIPANTS = ["workers_professionals", "students", "online_or_crowd_participants",
                "patients_or_consumers", "no_humans", "other", "unclear"]
TRI = ("true", "false", "unclear")
LABEL_COLS = ALL_CRITERIA + RECORDED

# The first "false" criterion names the exclusion reason. The codes come from
# the table in criteria.md; a three-valued answer cannot separate E1/E2/E10
# (all criterion 1) or E4/E13 (criterion 4), so those map to the umbrella code.
EXCLUSION_CODE = {
    "t1_ai_treatment": "E1_not_ai", "t1_work_outcome": "E3_no_work_outcome",
    "t1_per_person_team": "E16_not_per_person_or_team",
    "t1_design": "E13_no_comparison_design",
    "t1_n": "E17_small_sample",                      # the abstract-stage gate (abstract_n_gate), not a judged criterion
    "t2_construct": "E14_no_measure", "t2_unit_work": None,
    "t2_measurement_contribution": "E14_no_measure", "t2_quantitative": "E4_no_empirics",
    "t3_ai_treatment_exposure": "E1_not_ai", "t3_labour_outcome": "E15_not_labour_outcome",
    "t3_data": "E4_no_empirics", "t3_mapped_units": None,
}

_TRI_ALIASES = {"t": "true", "true": "true", "y": "true", "yes": "true", "1": "true",
                "f": "false", "false": "false", "n": "false", "no": "false", "0": "false",
                "u": "unclear", "unclear": "unclear", "unknown": "unclear",
                "unclear/unknown": "unclear", "?": "unclear"}


# ------------------------------------------------------------ answers, decisions

def tri(value):
    """Normalise a human or model answer to true / false / unclear; blank -> None."""
    s = (value or "").strip().lower()
    if not s:
        return None
    if s not in _TRI_ALIASES:
        raise ValueError(f"not a true/false/unclear answer: {value!r}")
    return _TRI_ALIASES[s]


def aggregate(values):
    """One answer from several runs: unanimity for true and for false, else unclear."""
    vals = [v for v in values if v]
    if not vals:
        return None
    if all(v == "true" for v in vals):
        return "true"
    if all(v == "false" for v in vals):
        return "false"
    return "unclear"


def tier_verdict(agg, tier):
    answers = [agg.get(c) for c in CRITERIA[tier]]
    if any(a == "false" for a in answers):
        return "exclude"
    if all(a == "true" for a in answers):
        return "include"
    return "full_text"


def first_false(agg, tier):
    return next((c for c in CRITERIA[tier] if agg.get(c) == "false"), None)


def abstract_n_gate(ns, cutoff=N_GATE_ABSTRACT):
    """True when every run states a sample of `cutoff` people or fewer (ns: one t1_n per run, -1 = not stated)."""
    ns = [n for n in ns if isinstance(n, int)]
    return bool(ns) and all(0 <= n <= cutoff for n in ns)


def decide(agg, tiers=TIERS, n_gate=False):
    """Verdicts for the tiers assessed and the record-level consequence. n_gate: the abstract-stage sample-size gate
    fires (abstract_n_gate), which excludes the record from T1 with reason t1_n unless a criterion already does."""
    verdicts = {t: tier_verdict(agg, t) for t in tiers}
    reasons = {t: first_false(agg, t) for t in tiers if verdicts[t] == "exclude"}
    if n_gate and "T1" in tiers and verdicts["T1"] != "exclude":
        verdicts["T1"], reasons["T1"] = "exclude", "t1_n"
    code = next((EXCLUSION_CODE.get(reasons[t]) or reasons[t] for t in tiers if t in reasons),
                None)
    return {"verdicts": verdicts,
            "included_tiers": [t for t in tiers if verdicts[t] == "include"],
            "fulltext_tiers": [t for t in tiers if verdicts[t] == "full_text"],
            "excluded": all(v == "exclude" for v in verdicts.values()),
            "reasons": reasons,
            "exclusion_code": code if all(v == "exclude" for v in verdicts.values()) else None}


def reference_agg(row):
    """A label-sheet row -> {criterion: true/false/unclear} (blank cells stay absent)."""
    out = {}
    for c in ALL_CRITERIA:
        v = tri(row.get(c))
        if v:
            out[c] = v
    return out


# Stop-at-first-false. Coders stop assessing a tier once one of its criteria is
# false (the tier is excluded whatever the rest says). So a tier counts as labelled
# when every criterion has a value OR at least one is false, and the rule-applied
# copy of a labelling blanks every non-false criterion of a tier that holds a false.
def tier_labelled(agg, tier):
    answers = [agg.get(c) for c in CRITERIA[tier]]
    return any(a == "false" for a in answers) or all(answers)


def record_labelled(agg, tiers):
    return bool(tiers) and all(tier_labelled(agg, t) for t in tiers)


def apply_stop_rule(agg, tiers=TIERS):
    """{criterion: value} -> copy where, per tier, a false blanks the other criteria."""
    out = dict(agg)
    for t in tiers:
        if any(agg.get(c) == "false" for c in CRITERIA[t]):
            for c in CRITERIA[t]:
                if agg.get(c) and agg[c] != "false":
                    del out[c]
    return out


def row_tiers(row):
    """The tiers a sheet row answers for: its `tiers` column, else all."""
    return [t for t in (row.get("tiers") or "").split("|") if t] or list(TIERS)


def parse_n(value):
    """t1_n as typed: integer, blank or '-1' -> -1."""
    if isinstance(value, (int, float)):
        return int(value)
    s = (value or "").strip().replace(",", "")
    if not s:
        return -1
    return int(float(s))


# ----------------------------------------------------------------- statistics

def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 3
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return p, max(0.0, c - h), min(1.0, c + h)


def kappa(a, b, classes=TRI):
    """Cohen's kappa for two raters over the same items."""
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in classes)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def pabak(po, k=3):
    """Prevalence- and bias-adjusted kappa: (k*po - 1) / (k - 1)."""
    return (k * po - 1) / (k - 1)


def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs) if xs else float("nan")


# ------------------------------------------------------------------ files

def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, cols):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def read_jsonl(path):
    return [json.loads(line) for line in Path(path).open(encoding="utf-8") if line.strip()]


def write_jsonl(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def load_pool(path=None):
    """The merged pool (pool.jsonl), or the T1 pool wrapped in the merged shape."""
    p = Path(path) if path else ABSTRACTS / "pool.jsonl"
    if not p.exists() and not path:
        p = ABSTRACTS / "T1_pool.jsonl"
    out = {}
    for e in read_jsonl(p):
        if "retrieved_by" not in e:                 # a single-tier pool file
            tier = p.name.split("_")[0] if p.name[:2] in ("T1", "T2", "T3") else "T1"
            e = dict(e, retrieved_by=[tier], matched={tier: e.get("matched")})
        out[e["record_id"]] = e
    return out


def load_papers():
    """The pool and, beside it, the papers of the widened search that go on to a release, in the pool's shape
    (screening/scopes/no_design/release_meta.jsonl, written by scripts/screening/widened_meta.py: authors, venue and kind
    of document looked up by DOI). For the steps after the extraction: the import, the study pages, a paper's name.
    Screening reads load_pool(), which holds the first pool only."""
    out = dict(load_pool())
    p = ROOT / "screening" / "scopes" / "no_design" / "release_meta.jsonl"
    if p.exists():
        for e in read_jsonl(p):
            out.setdefault(e["record_id"], e)
    return out


def load_sample():
    """labels_sample.csv keyed by record_id (stratum, weight, split, tiers)."""
    p = SCREEN / "labels_sample.csv"
    if not p.exists():
        return {}
    rows = read_csv(p)
    for r in rows:
        r["weight"] = float(r["weight"] or 1)
    return {r["record_id"]: r for r in rows}


def load_reference():
    """The reference labels keyed by record_id: labels_reference.csv (the first batch, from
    adjudicate.py) plus the reference of every later labelling batch
    (screening/abstract/labels_reference_batch<k>.csv, from batch_reference.py);
    {} before any adjudication is done."""
    out = {}
    for p in [SCREEN / "labels_reference.csv"] + sorted(SCREEN.glob("labels_reference_batch*.csv")):
        if p.exists():
            out.update({r["record_id"]: r for r in read_csv(p)})
    return out


# -------------------------------------------------------------------- selftest

def _selftest():
    agg = {"t1_ai_treatment": "true", "t1_work_outcome": "false", "t1_design": "true"}
    assert tier_labelled(agg, "T1") and not tier_labelled({"t1_ai_treatment": "true"}, "T1")
    assert apply_stop_rule(agg, ["T1"]) == {"t1_work_outcome": "false"}
    assert apply_stop_rule({"t1_ai_treatment": "true"}, ["T1"]) == {"t1_ai_treatment": "true"}
    assert record_labelled(agg, ["T1"]) and not record_labelled(agg, ["T1", "T3"])
    assert aggregate(["true", "true"]) == "true"
    assert aggregate(["false", "false"]) == "false"
    assert aggregate(["true", "false"]) == "unclear"
    assert aggregate(["unclear", "unclear"]) == "unclear"
    assert aggregate([]) is None
    t1 = {c: "true" for c in CRITERIA["T1"]}
    assert tier_verdict(t1, "T1") == "include"
    assert tier_verdict(dict(t1, t1_design="false"), "T1") == "exclude"
    assert tier_verdict(dict(t1, t1_design="unclear"), "T1") == "full_text"
    allf = {c: "false" for c in ALL_CRITERIA}
    d = decide(allf)
    assert d["excluded"] and d["included_tiers"] == [] and d["fulltext_tiers"] == []
    assert d["reasons"]["T1"] == "t1_ai_treatment" and d["exclusion_code"] == "E1_not_ai"
    d = decide(dict(allf, **t1))
    assert not d["excluded"] and d["included_tiers"] == ["T1"] and d["exclusion_code"] is None
    t3 = {c: "true" for c in CRITERIA["T3"]}
    d = decide(dict(allf, **dict(t3, t3_data="unclear")))
    assert not d["excluded"] and d["fulltext_tiers"] == ["T3"] and d["included_tiers"] == []
    d = decide(dict(allf, t1_ai_treatment="true", t1_work_outcome="false"))
    assert d["reasons"]["T1"] == "t1_work_outcome" and d["exclusion_code"] == "E3_no_work_outcome"
    row = {c: "T" for c in ALL_CRITERIA}
    row["t2_unit_work"] = "U"
    assert reference_agg(row)["t2_unit_work"] == "unclear"
    assert tri("yes") == "true" and tri(" F ") == "false" and tri("") is None
    try:
        tri("x")
        raise AssertionError("tri('x') should raise")
    except ValueError:
        pass
    assert parse_n("") == -1 and parse_n("1,204") == 1204 and parse_n("-1") == -1
    assert kappa(["true", "false", "unclear"], ["true", "false", "unclear"]) == 1.0
    assert abs(pabak(1.0) - 1.0) < 1e-12 and abs(pabak(1 / 3)) < 1e-12
    assert math.isnan(wilson(0, 0)[0])
    p, lo, hi = wilson(5, 10)
    assert abs(p - 0.5) < 1e-9 and abs(lo - 0.237) < 0.002 and abs(hi - 0.763) < 0.002
    print("common: selftest ok")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        _selftest()
    return 0


if __name__ == "__main__":
    sys.exit(main())


REJECTED = PDFS / "rejected_pdfs.csv"


def rejected_pdfs():
    """{(record_id, sha256)} of PDFs found to be the wrong document (another paper, a
    registration, a supplement): importers and the fetcher never place them again."""
    if not REJECTED.exists():
        return set()
    return {(r["record_id"], r["sha256"]) for r in read_csv(REJECTED)}


def sha256_bytes(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()
