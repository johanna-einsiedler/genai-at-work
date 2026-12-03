#!/usr/bin/env python3
"""Paper-level routing after the extraction (the user's rule, 18 Nov 2026): a paper goes to a coder only when its record
contradicts an inclusion criterion deterministically, when a headline estimate scores high on the triage, or when a coder
flagged it for full review. Everything else is included as extracted; the estimate-level flags live in the check and
routed workflows and the dashboard.

Criteria on the record (sizes ignore null and -1):
  C1_no_noai_reference      arms present, none of them a reference arm with a no-AI control type (coder_checks.NO_AI)
  C2_no_performance_outcome no outcome of class performance (pass-2 outcomes and the record's rows)
  C4_not_identified         research_design descriptive, or identification_strategy none
  C5_all_sizes_below_200    at least one positive size (study.sample_size, arm n_arm, row n) and the largest at 200 or under
  C5_size_unknown           no size anywhere — recorded as info, not routed
  C5_size_not_settled       a paper whose sample size the screening gate left open, and whose record does not settle it
  C5_size_settled_by_record the same kind of paper, settled by its record — recorded as info, not routed
  C5_excluded_200_or_under_in_every_reading
                            the same kind of paper, excluded by its record — recorded as info, not routed (below)

The sample size the gate left open (the user, 2 Dec 2026). A paper the sample-size gate routes (no count in a run,
runs that disagree, mixed units: screening/README.md) and the judge keeps is no longer read by a person before the
extraction: it is extracted like every included paper, and its record answers the question. The size is settled, and
the paper stays in, when the record states a study sample size over 200, no other reading of the record puts it at 200
or under, no run of the gate read a count at 200 or under, and the record has an arm of people doing the work (not
only recipients of it). In every other case (no size in the record, a size at 200 or under, a count the gate read
that contradicts it, recipients only) the paper goes to a coder with the reason. Papers a reader settled before this
rule (the first pool's 38) keep the reader's verdict and are not looked at again.

Excluded by the record (the user, 3 Dec 2026): when all three readings of the paper put the study sample at 200 or
under and no gate run counted more than 200, the paper is excluded on sample size without a coder. Of the 38 widened
papers whose record said 200 or under, 33 are of this kind; the others (a gate run over 200, or a reading that states
no size) go to a coder. The same day the user added the case of no size at all: when none of the three readings finds
a study sample size, and no arm, result row or gate run carries more than 200, the paper is excluded on sample size as
well (C5_excluded_no_size_in_any_reading), as a reader's "cannot tell" excluded a routed paper of the first pool.
Other sources: triage_headline (a headline estimate with triage score >= --threshold), coder_flag (full_review = yes or a
flagged record in a .check.json correction).

    python3 -m scripts.extraction.route --write [--threshold 6]     # labeling/split/routed.csv
    python3 -m scripts.extraction.route --status
    python3 -m scripts.extraction.route --selftest
"""
import argparse
import csv
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from .checks import value_of  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .same_study import OUT_OF_ANALYSIS as DUPLICATES  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SPLIT = ROOT / "labeling" / "split"
CORRECTIONS = ROOT / "labeling" / "corrections"
ROUTED = SPLIT / "routed.csv"
NO_AI = {"no_ai_concurrent", "no_ai_prior", "no_ai_after", "placebo_tool"}        # coder_checks.NO_AI
THRESHOLD = 6
CUTOFF = 200                                                                      # the criterion: more than 200 people (n_first.CUTOFF)
GATE_FILES = (ROOT / "screening" / "fulltext" / "T1" / "sample_size" / "n_first_routing_v2.csv",                       # the pool's gate
              ROOT / "screening" / "scopes" / "no_design" / "fulltext" / "sample_size" / "n_first_routing_v2.csv")     # the widened search's
READER = ROOT / "screening" / "fulltext" / "T1" / "sample_size" / "labels_reference.csv"                              # the reader's verdicts on routed papers (role decision)
COLS = ["record_id", "source", "code", "detail", "written_at"]
INFO = {"C5_size_unknown", "C5_size_settled_by_record", "C5_excluded_200_or_under_in_every_reading", "C5_excluded_no_size_in_any_reading"}   # recorded, not routed to a coder
SIZE_CODE = {"settled": "C5_size_settled_by_record", "excluded": "C5_excluded_200_or_under_in_every_reading", "excluded_no_size": "C5_excluded_no_size_in_any_reading",
             "open": "C5_size_not_settled"}


def _num(x):
    x = value_of(x)
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) and x not in (-1,) and x > 0 else None


def noai_reference(a):
    """A reference arm in which people worked without the AI: a no-AI control type, or a baseline arm whose AI role is none and
    whose control type is not another AI or the AI alone (a prior cohort coded `other`, as in Das et al. 2025)."""
    ct = value_of(a.get("control_type"))
    return value_of(a.get("is_baseline")) is True and (ct in NO_AI or (ct not in ("other_ai", "ai_alone") and value_of(a.get("ai_role")) == "none"))


def noai_compared(a):
    """An arm in which people worked without the AI that is not the reference: the group a ban or a withdrawal took the AI
    from, set against a group that kept it (the user, 1 Dec 2026: such a comparison is an effect of the AI read the other way
    round, scripts/dashboard/estimates.reversed_contrast)."""
    return value_of(a.get("is_baseline")) is not True and value_of(a.get("ai_role")) == "none" and value_of(a.get("control_type")) not in ("other_ai", "ai_alone") \
        and not T.ai_alone_arm(a)


def both_arms_ai(rec):
    """True when the record has arms and none of them is a group of people working without the AI (a no-AI reference, or the
    arm that lost the AI): criterion 1 is not met when both arms use AI (screening/criteria.md). The automatic filter of
    27 Nov 2026 (the user): such a paper leaves the analysis, listed as pending review."""
    arms = [a for t in (rec.get("tasks") or []) for a in (t.get("arms") or [])]
    return bool(arms) and not any(noai_reference(a) or noai_compared(a) for a in arms)


def gate_open():
    """{record id: the gate's row} for the papers whose sample size the gate left open (verdict route) and no reader settled."""
    read = {r["record_id"] for r in csv.DictReader(READER.open(encoding="utf-8")) if r.get("role") == "decision"} if READER.exists() else set()
    out = {}
    for f in GATE_FILES:
        if f.exists():
            out.update({r["record_id"]: r for r in csv.DictReader(f.open(encoding="utf-8")) if r["verdict_v2"] == "route" and r["record_id"] not in read})
    return out


def _count(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return x if x > 0 else None


def size_open(rec, gate):
    """For a paper whose size the gate left open: (state, words), the state "settled", "excluded" or "open". Settled when the
    record states a study sample size over CUTOFF that neither another reading of the record nor a count the gate read
    contradicts, and has an arm of people doing the work. Excluded when all three readings put the sample at CUTOFF or
    under and no gate run counted more. Open otherwise: for a coder."""
    study = rec.get("study") or {}
    arms = [a for t in (rec.get("tasks") or []) for a in (t.get("arms") or [])]
    n = _num(study.get("sample_size"))
    why = f"the gate left the sample size open ({gate.get('route_reason') or 'routed'})"
    runs = study.get("_runs") or {}
    alt = [_count(v) for v, _ in (runs.get("alt") or {}).get("sample_size") or []]          # what the other readings gave where they differ (None: no size)
    counts = [x for x in (_count(gate.get("n_max_r1")), _count(gate.get("n_max_r2"))) if x is not None]
    if n is None:
        # the user, 3 Dec 2026: when none of the three readings finds a study sample size, the paper is excluded on sample size,
        # as a reader's "cannot tell" excluded it; unless a size over CUTOFF stands elsewhere (an arm, a result row, a gate run)
        sizes = [x for x in [_num(a.get("n_arm")) for a in arms] + [_num(r.get("n")) for t in (rec.get("tasks") or []) for r in (t.get("results") or [])] if x is not None]
        if runs.get("of") == 3 and not any(x is not None for x in alt) and not any(x > CUTOFF for x in sizes + counts):
            return "excluded_no_size", f"{why}; none of the three readings of the paper finds a study sample size, and no arm, result row or gate run has more than {CUTOFF}"
        return "open", f"{why} and the record states no study sample size" + (
            f"; another reading gave {', '.join(f'{x:g}' for x in alt if x is not None)}" if any(x is not None for x in alt) else
            f"; an arm, a result row or a gate run has more than {CUTOFF}" if any(x > CUTOFF for x in sizes + counts) else "; fewer than three readings")
    if n <= CUTOFF:
        if runs.get("of") == 3 and all(x is not None and x <= CUTOFF for x in alt) and not any(x > CUTOFF for x in counts):
            vals = ", ".join(f"{x:g}" for x in [n] + alt) if alt else f"{n:g} in each"
            return "excluded", f"{why}; all three readings of the paper put the study sample at {CUTOFF} or under ({vals}), and no gate run counted more"
        return "open", f"{why} and the record's study sample size is {n:g}, not over {CUTOFF}" + (
            f"; a gate run counted {', '.join(f'{x:g}' for x in counts if x > CUTOFF)}" if any(x > CUTOFF for x in counts) else "; not every reading states a size")
    other = [x for x in alt if x is not None and x <= CUTOFF]
    if other:
        return "open", f"{why}; the record's study sample size is {n:g}, another reading of the paper gave {', '.join(f'{x:g}' for x in other)}"
    low = [x for x in counts if x <= CUTOFF]
    if low:
        return "open", f"{why}; the record's study sample size is {n:g}, a gate run counted {', '.join(f'{x:g}' for x in low)} at the work unit"
    if arms and not any(value_of(a.get("sample_population_type")) != "recipients" and not T.ai_alone_arm(a) for a in arms):
        return "open", f"{why}; the record's study sample size is {n:g}, but none of its arms is of people doing the work"
    return "settled", f"{why}; the record's study sample size is {n:g}"


def criteria(rec, es=None, gate=None):
    """[(code, detail)] for one record (record.json's `record`) and its pass-2 estimands file. `gate`: the gate's row when
    it left the paper's sample size open and no reader settled it (gate_open); the record then has to."""
    out = []
    study = rec.get("study") or {}
    tasks = rec.get("tasks") or []
    arms = [a for t in tasks for a in (t.get("arms") or [])]
    if both_arms_ai(rec):
        kinds = sorted({str(value_of(a.get("control_type"))) for a in arms if value_of(a.get("is_baseline")) is True})
        out.append(("C1_no_noai_reference", f"no reference arm with a no-AI control type (reference arms: {', '.join(kinds) or 'none'})"))
    classes = {value_of(r.get("outcome_class")) for t in tasks for r in (t.get("results") or [])}
    classes |= {o.get("outcome_class") for o in ((es or {}).get("outcomes") or [])}
    if classes - {None} and "performance" not in classes:
        out.append(("C2_no_performance_outcome", f"outcome classes: {', '.join(sorted(str(c) for c in classes - {None}))}"))
    rd, ident = value_of(study.get("research_design")), value_of(study.get("identification_strategy"))
    if rd == "descriptive" or ident == "none":
        out.append(("C4_not_identified", f"research_design {rd!r}, identification_strategy {ident!r}"))
    sizes = [_num(study.get("sample_size"))] + [_num(a.get("n_arm")) for a in arms] + [_num(r.get("n")) for t in tasks for r in (t.get("results") or [])]
    sizes = [s for s in sizes if s is not None]
    if gate is not None:
        state, words = size_open(rec, gate)
        out.append((SIZE_CODE[state], words))
    elif sizes and max(sizes) <= CUTOFF:                           # the criterion is more than 200 (until 2 Dec 2026 a record at exactly 200 was let through; none was)
        out.append(("C5_all_sizes_below_200", f"largest extracted size {max(sizes):g} (study sample_size {value_of(study.get('sample_size'))})"))
    elif not sizes:
        out.append(("C5_size_unknown", "no sample size, arm size or row n anywhere in the record"))
    return out


def triage_rows(threshold=THRESHOLD):
    """{rid: [(estimate_id, score)]} for headline estimates at or above the threshold (labeling/split/triage.csv + headlines.json)."""
    f = SPLIT / "triage.csv"
    if not f.exists():
        return {}
    scores = defaultdict(dict)
    for r in csv.DictReader(f.open(encoding="utf-8")):
        scores[r["record_id"]][r["estimate_id"]] = int(float(r["score"] or 0))
    out = {}
    for rid, by in scores.items():
        h = SPLIT / rid / "headlines.json"
        heads = set(json.loads(h.read_text(encoding="utf-8")).get("headlines") or []) if h.exists() else set()
        hits = sorted(((e, s) for e, s in by.items() if e in heads and s >= threshold), key=lambda x: -x[1])
        if hits:
            out[rid] = hits
    return out


def coder_flags():
    """{rid: [detail]} from the extraction-check corrections: full_review = yes or a flagged record."""
    out = defaultdict(list)
    for f in sorted(CORRECTIONS.glob("*.check.json")) if CORRECTIONS.exists() else []:
        try:
            c = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        rid = c.get("record_id") or f.name.split(".")[0]
        rev = ((c.get("human") or {}).get("review") or {})
        if str(rev.get("full_review")).lower() == "yes" or c.get("status") == "flagged":
            out[rid].append(f"{c.get('coder', 'a coder')}: full review — {rev.get('full_review_why') or 'no reason given'}")
    return out


def routing(threshold=THRESHOLD, rids=None):
    rows, at = [], time.strftime("%Y-%m-%dT%H:%M:%S")
    tri, flags, gate = triage_rows(threshold), coder_flags(), gate_open()
    for d in sorted(SPLIT.iterdir()):
        rid = d.name
        if rids and rid not in rids or not (d / "record.json").exists() or rid in DUPLICATES:   # another report of a study included under another id
            continue
        rec = json.loads((d / "record.json").read_text(encoding="utf-8"))["record"]
        es = json.loads((d / "estimands.json").read_text(encoding="utf-8")) if (d / "estimands.json").exists() else None
        for code, detail in criteria(rec, es, gate.get(rid)):
            rows.append({"record_id": rid, "source": "info" if code in INFO else "criterion", "code": code, "detail": detail, "written_at": at})
        for eid, score in tri.get(rid, []):
            rows.append({"record_id": rid, "source": "triage", "code": "triage_headline", "detail": f"headline estimate {eid} scores {score}", "written_at": at})
        for detail in flags.get(rid, []):
            rows.append({"record_id": rid, "source": "coder", "code": "coder_flag", "detail": detail, "written_at": at})
    return rows


def routed_ids(rows=None):
    rows = rows if rows is not None else (list(csv.DictReader(ROUTED.open(encoding="utf-8"))) if ROUTED.exists() else [])
    return sorted({r["record_id"] for r in rows if r["source"] != "info"})


def selftest():
    rec = {"study": {"sample_size": {"value": 137}, "research_design": {"value": "online_rct"}, "identification_strategy": {"value": "random_assignment"}},
           "tasks": [{"arms": [{"arm_id": "C", "is_baseline": True, "control_type": {"value": "other_ai"}, "n_arm": {"value": 60}}, {"arm_id": "T", "is_baseline": False}],
                      "results": [{"outcome_class": {"value": "subjective"}, "n": 70}]}]}
    codes = dict(criteria(rec, {"outcomes": [{"outcome_class": "subjective"}]}))
    assert set(codes) == {"C1_no_noai_reference", "C2_no_performance_outcome", "C5_all_sizes_below_200"}, codes
    rec["tasks"][0]["arms"][0]["control_type"] = {"value": "no_ai_concurrent"}; rec["tasks"][0]["results"][0]["n"] = 240
    rec["tasks"][0]["results"][0]["outcome_class"] = {"value": "performance"}
    assert criteria(rec) == [], criteria(rec)
    rec["study"]["sample_size"] = {"value": -1}; rec["tasks"][0]["arms"][0]["n_arm"] = None; rec["tasks"][0]["results"][0]["n"] = None
    assert criteria(rec) == [("C5_size_unknown", "no sample size, arm size or row n anywhere in the record")]
    # a paper whose size the gate left open: the record settles it, or the paper goes to a coder
    g = {"route_reason": "no count", "n_max_r1": "-1", "n_max_r2": "-1"}
    arms = [{"arm_id": "C", "is_baseline": True, "control_type": {"value": "no_ai_concurrent"}, "ai_role": {"value": "none"}, "sample_population_type": {"value": "students"}}]
    rec = {"study": {"sample_size": {"value": 320}}, "tasks": [{"arms": arms, "results": []}]}
    assert size_open(rec, g)[0] == "settled" and dict(criteria(rec, None, g)).keys() >= {"C5_size_settled_by_record"}
    assert size_open(rec, {**g, "n_max_r2": "150"})[0] == "open"                             # a gate run counted 150
    assert size_open({**rec, "study": {"sample_size": {"value": 200}}}, g)[0] == "open"      # 200 is not over 200; one reading only
    assert size_open({**rec, "study": {"sample_size": {"value": -1}}}, g)[0] == "open"       # no size, one reading only
    none3 = {"study": {"sample_size": {"value": -1}, "_runs": {"found": 3, "of": 3, "alt": {}}}, "tasks": [{"arms": arms, "results": []}]}
    assert size_open(none3, g)[0] == "excluded_no_size"                                      # no reading finds a size
    assert size_open(none3, {**g, "n_max_r2": "225"})[0] == "open"                           # a gate run counted 225
    assert size_open({**none3, "study": {"sample_size": {"value": -1}, "_runs": {"of": 3, "alt": {"sample_size": [["150", 1]]}}}}, g)[0] == "open"   # a reading states 150
    assert size_open({**none3, "tasks": [{"arms": [{**arms[0], "n_arm": {"value": 310}}], "results": []}]}, g)[0] == "open"   # an arm of 310
    assert size_open({**rec, "study": {"sample_size": {"value": 320}, "_runs": {"alt": {"sample_size": [["99", 1]]}}}}, g)[0] == "open"   # another reading says 99
    assert size_open({"study": {"sample_size": {"value": 320}}, "tasks": [{"arms": [{**arms[0], "sample_population_type": {"value": "recipients"}}]}]}, g)[0] == "open"
    three = {"study": {"sample_size": {"value": 90}, "_runs": {"found": 2, "of": 3, "alt": {"sample_size": [["85", 1]]}}}, "tasks": [{"arms": arms, "results": []}]}
    assert size_open(three, g)[0] == "excluded"                                              # 90, 85 and 90: every reading at 200 or under
    assert size_open(three, {**g, "n_max_r1": "976"})[0] == "open"                           # a gate run counted 976
    assert size_open({**three, "study": {"sample_size": {"value": 90}, "_runs": {"of": 3, "alt": {"sample_size": [["-1", 1]]}}}}, g)[0] == "open"   # a reading states no size
    assert "C5_size_not_settled" in dict(criteria({**rec, "study": {"sample_size": {"value": 90}}}, None, g))
    rec200 = {"study": {"sample_size": {"value": 200}}, "tasks": [{"arms": arms, "results": []}]}
    assert "C5_all_sizes_below_200" in dict(criteria(rec200))                                # exactly 200 fails the criterion
    print("selftest ok")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true"); ap.add_argument("--status", action="store_true"); ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--threshold", type=int, default=THRESHOLD); ap.add_argument("--rid", action="append")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    rows = routing(a.threshold, set(a.rid) if a.rid else None)
    if a.write and a.rid:
        raise SystemExit("--write takes every paper: with --rid the file would be cut down to the papers named")
    if a.write:
        with ROUTED.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
        print(f"{len(rows)} rows -> {ROUTED.relative_to(ROOT)}")
    by = Counter(r["code"] for r in rows)
    print(f"routed papers: {len(routed_ids(rows))} | by code: " + ", ".join(f"{k} {v}" for k, v in by.most_common()))
    for rid in routed_ids(rows):
        print(f"  {rid}: " + "; ".join(f"{r['code']}" for r in rows if r["record_id"] == rid and r["source"] != "info"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
