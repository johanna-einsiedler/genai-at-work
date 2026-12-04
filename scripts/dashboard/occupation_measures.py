#!/usr/bin/env python3
"""Exposure and adoption by SOC 2018 major group, for the Analysis page's chart of studies against jobs
(js/charts/occupations.js), which can add them to the plot and order the groups by them.

Reads the two panels the Adoption page already uses and keeps the 22 major-group rows, so the Analysis page
fetches a few kilobytes rather than the 1 MB exposure panel:

  dashboard/data/adoption/exposure_panel.json  major_soc[].scores: Eloundou et al. (2024), share of tasks exposed
  dashboard/data/adoption/adoption.json        major_groups[]: share of each provider's US work usage, in percent

Writes dashboard/data/reference/occupation_measures_major.json. Run it again after either panel changes:

    python3 -m scripts.dashboard.occupation_measures
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ADOPTION = ROOT / "dashboard" / "data" / "adoption"
OUT = ROOT / "dashboard" / "data" / "reference" / "occupation_measures_major.json"

EXPOSURE = ["eloundou_human"]                           # ids in exposure_panel.json meta.measures: the human-rated β, the Adoption page's default
ADOPTERS = {                                             # keys in adoption.json major_groups
    "anth": {"label": "Anthropic Economic Index", "short": "Claude (Anthropic)",
             "source": "Anthropic Economic Index, release 6: share of US Claude.ai conversations by occupation",
             "window": "Apr–May 2026"},
    "oai": {"label": "OpenAI Signals", "short": "ChatGPT (OpenAI)",
            "source": "OpenAI Signals, release 2: share of US ChatGPT work messages, from O*NET work activities to occupations, weighted by employment",
            "window": "Q2 2026"},
    "atlas": {"label": "Google ATLAS", "short": "Gemini (Google)",
              "source": "Google ATLAS v1: share of US work interactions with the Gemini app, AI Mode and the Gemini API by occupation",
             "window": "Apr 2026"},
}


def main() -> None:
    panel = json.loads((ADOPTION / "exposure_panel.json").read_text())
    adopt = json.loads((ADOPTION / "adoption.json").read_text())
    meta = {m["id"]: m for m in panel["meta"]["measures"]}
    exp_rows = {r["major_soc"]: r["scores"] for r in panel["major_soc"]}
    use_rows = {r["major_group"]: r for r in adopt["major_groups"]}
    groups = sorted(set(exp_rows) | set(use_rows))
    out = {
        "note": "Exposure and adoption by SOC 2018 major group, cut from the Adoption page's panels by "
                "scripts/dashboard/occupation_measures.py for the Analysis page's chart of studies against jobs.",
        "made": date.today().isoformat(),
        "exposure": [{"id": k, "label": meta[k]["label"], "short": meta[k]["short_label"], "paper": meta[k]["paper"],
                      "scale": meta[k]["scale"], "description": meta[k]["description"],
                      "weights": panel["meta"]["weight_note"].split(".")[0] + "."} for k in EXPOSURE],
        "adoption": [{"id": k, **v, "unit": "percent of the provider's classified US usage"}
                     for k, v in ADOPTERS.items()],
        "major_soc": [{"major_soc": g,
                       **{k: exp_rows.get(g, {}).get(k) for k in EXPOSURE},
                       **{k: use_rows.get(g, {}).get(k) for k in ADOPTERS}} for g in groups],
    }
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(groups)} groups, exposure {EXPOSURE}, adoption {list(ADOPTERS)}")


if __name__ == "__main__":
    main()
