#!/usr/bin/env python3
"""Collect workspaces/*/tasks.json into results/tasks.json + results/summary.md.

Re-runnable; run it again after re-extracting any single workspace.
"""

import json
import sys
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.paths import LABELING_ARCHIVE, ROOT  # noqa: E402
WS_DIR = LABELING_ARCHIVE / "workspaces"
OUT_DIR = LABELING_ARCHIVE / "results"

DIMS = [
    ("knowledge_education", "Knowledge"),
    ("goal_path_specification", "Goal/Path"),
    ("interdependence", "Interdep."),
    ("resources_context", "Resources"),
]


def mark(score):
    return {"Yes": "Y", "No": "N"}.get(score, "?")


def main() -> int:
    OUT_DIR.mkdir(exist_ok=True)
    records, empty, missing, broken = [], [], [], []

    for ws in sorted(p for p in WS_DIR.iterdir() if p.is_dir()):
        f = ws / "tasks.json"
        if not f.exists():
            missing.append(ws.name)
            continue
        try:
            data = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            broken.append(f"{ws.name}: {e}")
            continue
        if not data:
            note = ws / "NOTES.md"
            why = "(no NOTES.md)"
            if note.exists():
                body = [l.strip() for l in note.read_text().splitlines() if l.strip() and not l.startswith("#")]
                # first sentence only; the full reason stays in the workspace NOTES.md
                why = (body[0].split(". ")[0] + ".") if body else why
            empty.append((ws.name, why))
            continue
        for r in data:
            r.setdefault("slug", ws.name)
            records.append(r)

    (OUT_DIR / "tasks.json").write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    complex_n = sum(1 for r in records if r.get("classification", {}).get("label") == "Complex")
    simple_n = sum(1 for r in records if r.get("classification", {}).get("label") == "Simple")

    lines = [
        "# Task complexity classification — summary",
        "",
        f"{len(records)} tasks from {len({r['slug'] for r in records})} papers "
        f"— **{complex_n} Complex**, **{simple_n} Simple**.",
        "",
        "Complex = Yes on at least 3 of 4 dimensions.",
        "",
        "| Paper | Task | " + " | ".join(label for _, label in DIMS) + " | Yes | Label |",
        "|---|---|" + "---|" * (len(DIMS) + 2),
    ]
    for r in sorted(records, key=lambda x: x["slug"]):
        d = r.get("dimensions", {})
        cells = [mark(d.get(k, {}).get("score")) for k, _ in DIMS]
        c = r.get("classification", {})
        lines.append(
            f"| {r['slug']} | {r.get('task_name', r.get('task_id', '?'))} | "
            + " | ".join(cells)
            + f" | {c.get('yes_count', '?')} | **{c.get('label', '?')}** |"
        )

    if empty:
        lines += ["", "## Papers with no assigned task", ""]
        lines += [f"- `{s}` — {why}" for s, why in empty]
    if missing:
        lines += ["", "## Missing `tasks.json`", ""]
        lines += [f"- `{s}`" for s in missing]
    if broken:
        lines += ["", "## Unparseable `tasks.json`", ""]
        lines += [f"- {b}" for b in broken]

    (OUT_DIR / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"{len(records)} tasks -> {OUT_DIR/'tasks.json'}  ({complex_n} Complex / {simple_n} Simple)")
    for s, why in empty:
        print(f"  no task: {s} — {why}")
    for s in missing:
        print(f"  MISSING: {s}", file=sys.stderr)
    for b in broken:
        print(f"  BROKEN:  {b}", file=sys.stderr)
    return 1 if (missing or broken) else 0


if __name__ == "__main__":
    raise SystemExit(main())
