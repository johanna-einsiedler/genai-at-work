"""The reference means the targeted pass found (labeling/ref_means/<rid>.json, scripts/extraction/ref_means.py) as a dashboard sidecar,
dashboard/data/<release>/ref_means.json: {"title|task|reference arm|measure|subgroup|horizon": {mean, sd, n, page, quote}}, the key's
text parts normalised as pull.norm_s does (whitespace collapsed, lower case); only means whose quote was found on the page.
scripts/dashboard/estimates.py uses a mean where the record has no reference row, so a coefficient or difference in the outcome's units
becomes a percent change; run it after this script.

    python3 -m scripts.dashboard.ref_means
"""
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..extraction.pull import norm_s  # noqa: E402
from ..paths import ROOT  # noqa: E402

DATA = ROOT / "dashboard" / "data"


def main():
    cfg = json.loads((DATA / "config.json").read_text()); folder = DATA / cfg["release"]
    studies = json.loads((folder / "studies.json").read_text(encoding="utf-8")).get("studies", {})
    out, papers = {}, 0
    for f in sorted((ROOT / "labeling" / "ref_means").glob("*.json")):
        o = json.loads(f.read_text(encoding="utf-8")); title = (studies.get(o.get("record")) or {}).get("title")
        if not title:
            continue
        got = 0
        for x in o.get("outcomes") or []:
            if x.get("mean") is None or not x.get("found"):
                continue
            k = "|".join([title, str(x.get("task_id") or ""), str(x.get("ref_arm") or ""), norm_s(str(x.get("measure") or "")), norm_s(str(x.get("subgroup") or "full sample")), norm_s(str(x.get("horizon") or ""))])
            out[k] = {"mean": float(x["mean"]), "sd": x.get("sd"), "n": x.get("n"), "page": x.get("page"), "quote": x.get("quote"), "rid": o["record"]}
            got += 1
        papers += bool(got)
    (folder / "ref_means.json").write_text(json.dumps({"note": "reference-arm means found by scripts/extraction/ref_means.py where the record has no reference row; quotes checked on the page", "means": out}, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"{len(out)} reference means from {papers} papers -> {folder.relative_to(ROOT) / 'ref_means.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
