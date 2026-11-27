#!/usr/bin/env python3
"""The papers the analysis leaves out and the trials reported twice, for the dashboard: dashboard/data/<release>/exclusions.json
from scripts/extraction/same_study.py. The page's loader drops the papers listed under "dropped" before it builds its model
(other reports of an included study; papers excluded on review) and, for "same_trial", gives the member report the primary's
study label so that the trial is counted once while both reports' estimates stay. A release cut after the change leaves the
dropped papers out by itself (build.py); the sidecar bridges the time until then.

    python3 -m scripts.dashboard.exclusions
"""
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..extraction import same_study as SS  # noqa: E402
from ..extraction.route import both_arms_ai  # noqa: E402
from ..paths import ROOT  # noqa: E402

SPLIT = ROOT / "labeling" / "split"


def auto_excluded(rids):
    """{rid: detail} for the papers whose record has no arm in which people worked without the AI (criterion 1 is not met when
    both arms use AI): the automatic filter, applied without a human look and listed as pending review."""
    out = {}
    for rid in rids:
        f = SPLIT / rid / "record.json"
        if not f.exists():
            continue
        rec = json.loads(f.read_text(encoding="utf-8")).get("record") or {}
        if both_arms_ai(rec):
            arms = sorted({str((a.get("control_type") or {}).get("value") if isinstance(a.get("control_type"), dict) else a.get("control_type")) for t in rec.get("tasks") or [] for a in t.get("arms") or [] if (a.get("is_baseline") if not isinstance(a.get("is_baseline"), dict) else a["is_baseline"].get("value")) is True})
            out[rid] = f"both arms use AI: no arm in which people worked without it (reference arms' control types: {', '.join(arms) or 'none'})"
    return out


def build():
    cfg = json.loads((ROOT / "dashboard" / "data" / "config.json").read_text())
    out = ROOT / "dashboard" / "data" / cfg["release"]
    st = json.loads((out / "studies.json").read_text(encoding="utf-8"))["studies"]
    title = lambda rid: (st.get(rid) or {}).get("title") or ""
    dropped = {}
    for rid, kept in SS.SAME_STUDY.items():
        if rid in st:
            dropped[rid] = {"why": "another report of an included study", "kept": kept, "kept_title": title(kept), "title": title(rid)}
    for rid, why in SS.EXCLUDED_ON_REVIEW.items():
        if rid in st:
            dropped[rid] = {"why": "excluded on review: " + why, "kept": None, "title": title(rid)}
    same_trial = {rid: {"primary": pr, "title": title(rid), "primary_title": title(pr)} for rid, pr in SS.SAME_TRIAL.items() if rid in st and pr in st}
    auto = {rid: {"why": "pending review, automatic: " + why, "kept": None, "title": title(rid)} for rid, why in auto_excluded(st).items() if rid not in dropped}
    obj = {"note": "papers the analysis leaves out and trials reported twice (scripts/extraction/same_study.py; the automatic criterion-1 filter of route.py); outside the release",
           "dropped": dropped, "auto": auto, "same_trial": same_trial}
    (out / "exclusions.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"exclusions.json: {len(dropped)} papers dropped, {len(auto)} more by the automatic filter ({', '.join(auto) or 'none'}), {len(same_trial)} reports of a trial counted once -> {(out / 'exclusions.json').relative_to(ROOT)}")


if __name__ == "__main__":
    build()
