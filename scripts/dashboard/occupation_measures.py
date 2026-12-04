#!/usr/bin/env python3
"""Exposure and adoption by SOC 2018 major group, for the Analysis page's chart of studies against jobs
(js/charts/occupations.js), which can add them to the plot and order the groups by them.

Reads the two panels the Adoption page already uses and keeps the 22 major-group rows, so the Analysis page
fetches a few kilobytes rather than the 1 MB exposure panel:

  dashboard/data/adoption/exposure_panel.json  major_soc[].scores: Eloundou et al. (2024), share of tasks exposed
  dashboard/data/adoption/adoption.json        major_groups[]: share of each provider's US work usage, in percent;
                                               geography[] and meta.reference_window: each provider's release and period

Writes dashboard/data/reference/occupation_measures_major.json. Run it again whenever either panel is rewritten
(scripts/exposure/build.py writes the exposure panel; scripts/dashboard/update_adoption_data.py, align_window.py and
adoption_fixes.py write adoption.json):

    python3 -m scripts.dashboard.occupation_measures            # write the file
    python3 -m scripts.dashboard.occupation_measures --check    # write nothing; exit 1 if the file is not what the panels give

The file carries no date, so a second run on the same panels changes nothing. The script stops, and writes nothing, if a
panel does not hold the same 22 groups, if a group lacks a value, or if a provider's release or period cannot be read
from the panel: the page would otherwise drop a dot or name a stale source without a word.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ADOPTION = ROOT / "dashboard" / "data" / "adoption"
OUT = ROOT / "dashboard" / "data" / "reference" / "occupation_measures_major.json"
N_GROUPS = 22                                            # the civilian SOC 2018 major groups (11 to 53)

EXPOSURE = ["eloundou_human"]                           # ids in exposure_panel.json meta.measures: the human-rated β, the Adoption page's default
# keys in adoption.json major_groups. `geo` is how the provider's entry in adoption.json geography[] starts: its release is read
# from that entry's name ("Anthropic (AEI R6)" -> 6) and put where the source says {release}. The period is read from the panel
# too: the entry's time span for a provider with one snapshot in the window, the page's reference window for OpenAI, whose entry
# gives the whole series (its occupation shares are those of the window's quarter, update_adoption_data.py).
ADOPTERS = {
    "anth": {"label": "Anthropic Economic Index", "short": "Claude (Anthropic)", "geo": "Anthropic", "window": "time_span",
             "source": "Anthropic Economic Index, release {release}: share of US Claude.ai conversations by occupation"},
    "oai": {"label": "OpenAI Signals", "short": "ChatGPT (OpenAI)", "geo": "OpenAI", "window": "reference_window",
            "source": "OpenAI Signals, release {release}: share of US ChatGPT work messages, from O*NET work activities to occupations, weighted by employment"},
    "atlas": {"label": "Google ATLAS", "short": "Gemini (Google)", "geo": "Google ATLAS", "window": "time_span",
              "source": "Google ATLAS v{release}: share of US work interactions with the Gemini app, AI Mode and the Gemini API by occupation"},
}


def stop(why: str) -> None:
    sys.exit(f"occupation_measures: {why}; nothing written")


def period(text: str) -> str:
    """'Apr-May 2026 (plus R1-R5)' -> 'Apr–May 2026'; 'Apr 2026 snapshot' -> 'Apr 2026'; 'Q2 2026 (Apr-Jun 2026)' -> 'Q2 2026'."""
    return re.sub(r"\s*\(.*$", "", text).replace(" snapshot", "").replace("-", "–").strip()


def adopters(adopt: dict) -> list:
    """The three providers with the release and the period the panel states for them."""
    out = []
    for k, v in ADOPTERS.items():
        geo = next((g for g in adopt.get("geography", []) if str(g.get("source", "")).startswith(v["geo"])), None)
        release = re.search(r"\b[Rv](\d+)\)", geo["source"]) if geo else None
        window = (geo or {}).get("time_span") if v["window"] == "time_span" else adopt.get("meta", {}).get("reference_window")
        if not release or not window:
            stop(f"adoption.json does not state the release or the period of {v['label']} (geography[], meta.reference_window)")
        out.append({"id": k, "label": v["label"], "short": v["short"], "source": v["source"].format(release=release.group(1)),
                    "window": period(window), "unit": "percent of the provider's classified US usage"})
    return out


def build() -> str:
    panel = json.loads((ADOPTION / "exposure_panel.json").read_text())
    adopt = json.loads((ADOPTION / "adoption.json").read_text())
    meta = {m["id"]: m for m in panel["meta"]["measures"]}
    exp_rows = {r["major_soc"]: r["scores"] for r in panel["major_soc"]}
    use_rows = {r["major_group"]: r for r in adopt["major_groups"]}
    # the same 22 groups in both panels, and a value for every group and measure
    if set(exp_rows) != set(use_rows) or len(exp_rows) != N_GROUPS:
        stop(f"the panels do not hold the same {N_GROUPS} major groups (exposure {len(exp_rows)}, adoption {len(use_rows)}, "
             f"in one only: {sorted(set(exp_rows) ^ set(use_rows))})")
    groups = sorted(exp_rows)
    missing = [f"{g} {k}" for g in groups for k in EXPOSURE if exp_rows[g].get(k) is None] \
        + [f"{g} {k}" for g in groups for k in ADOPTERS if use_rows[g].get(k) is None]
    if missing:
        stop(f"no value for {', '.join(missing)}")
    out = {
        "note": "Exposure and adoption by SOC 2018 major group, cut from the Adoption page's panels by "
                "scripts/dashboard/occupation_measures.py for the Analysis page's chart of studies against jobs.",
        "exposure": [{"id": k, "label": meta[k]["label"], "short": meta[k]["short_label"], "paper": meta[k]["paper"],
                      "scale": meta[k]["scale"], "description": meta[k]["description"],
                      "weights": panel["meta"]["weight_note"].split(".")[0] + "."} for k in EXPOSURE],
        "adoption": adopters(adopt),
        "major_soc": [{"major_soc": g,
                       **{k: exp_rows[g][k] for k in EXPOSURE},
                       **{k: use_rows[g][k] for k in ADOPTERS}} for g in groups],
    }
    return json.dumps(out, indent=1, ensure_ascii=False) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 if the committed file is not what the panels give")
    args = ap.parse_args()
    text = build()
    name = OUT.relative_to(ROOT)
    if args.check:
        if not OUT.exists() or OUT.read_text() != text:
            sys.exit(f"{name} is not what the panels give: run python3 -m scripts.dashboard.occupation_measures")
        print(f"{name} is current")
        return
    OUT.write_text(text)
    print(f"wrote {name}: {N_GROUPS} groups, exposure {EXPOSURE}, adoption {list(ADOPTERS)}")


if __name__ == "__main__":
    main()
