#!/usr/bin/env python3
"""Generate the codebook, the complexity rubric and the taxonomy changelog from the taxonomy
module and rules.md, so the model, the preset, the coders and the manuscript read one text.

    python3 -m scripts.extraction.codebook             # write codebook.md, complexity_rubric.md, taxonomy/versions.md
    python3 -m scripts.extraction.codebook --check     # also compare with the preset, the prompt and the old rubric

Outputs (labeling/): codebook.md = units of extraction, the variables by level with
their definitions, notes and categories, rules.md verbatim; complexity_rubric.md = the four
dimensions of the sheet with the >= 3-Yes rule, for the blind scoring; taxonomy/versions.md =
the accepted amendments by batch.
"""

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402

ROOT = T.ROOT
EXTRACTION = T.EXTRACTION
RULES = EXTRACTION / "rules.md"
CODEBOOK = EXTRACTION / "codebook.md"
RUBRIC = EXTRACTION / "complexity_rubric.md"
VERSIONS = T.TAX / "versions.md"
from ..paths import LABELING_ARCHIVE  # noqa: E402
OLD_RUBRIC = LABELING_ARCHIVE / "Classification_Rubric.md"
PRESET = EXTRACTION / "metalens_preset" / "genai-work-extraction.json"
PROMPT = EXTRACTION / "prompts" / "extract.md"
DESIGN_CODEBOOK = EXTRACTION / "prompts" / "design_codebook.md"      # the design pass's codebook, for the record (split.py builds it in memory)

TYPE_WORD = {"string": "text, one line", "text": "text", "integer": "integer", "number": "number",
             "boolean": "true / false", "enum": "one category", "multi": "several categories",
             "list": "list", "table": "table"}


def _option_lines(v):
    out = []
    for o in v["options"] or []:
        line = f"    - `{o['code']}`"
        if o["label"] and o["label"].lower().replace(" ", "_") != o["code"] and o["code"] not in ("other",):
            line += f" ({o['label']})"
        if o.get("definition"):
            line += f": {' '.join(o['definition'].split())}"
        if o.get("since") and o["since"] != T.BASE_VERSION:
            line += f" [added in batch {o['since']}]"
        out.append(line)
        if o.get("notes"):
            out.append(f"      {' '.join(o['notes'].split())}")
    return out


def variables_md(levels=None):
    out = []
    for lvl in (levels or T.LEVELS):
        out.append(f"### {T.LEVEL_TITLE[lvl]}\n")
        for v in T.by_level(lvl):
            kind = TYPE_WORD[v["type"]]
            flags = []
            if v["required"]:
                flags.append("required")
            if v["ev"] == "value":
                flags.append("with its own quote")
            elif v["ev"] == "row":
                flags.append("covered by the row's quote")
            if v["open"]:
                flags.append("open: `other` + the paper's term allowed")
            if v["filled"] == "code":
                flags.append("filled in code, not by the model")
            elif v["filled"] == "human":
                flags.append("filled by the coder, left empty by the model")
            elif v["filled"] == "summary":
                flags.append("written by the summary call")
            if v["conf"]:
                flags.append(f"confidence group `{v['conf']}`")
            if v.get("hidden"):
                flags.append("not shown to the coder")
            out.append(f"- **`{v['field']}`** — {v['label']} ({kind}" + ("; " + "; ".join(flags) if flags else "") + ")  ")
            out.append(f"  {v['help']}.")
            if v["columns"]:
                out.append("    Columns: " + "; ".join(f"`{c['name']}` ({c.get('label') or c['name']})" for c in v["columns"]))
            out += _option_lines(v)
        out.append("")
    return "\n".join(out)


def stages_md(ids=None):
    """The stages the record is built in, each with its instruction and its fields: the coder's
    panels, the model's order and this text are one list (taxonomy.STAGES). `ids`: a subset."""
    out = ["## Stages\n",
           "The record is built in six stages, in the order a paper is read. Each stage names the fields of one "
           "level (the task stages also the arms and outcomes under each task) and opens with its instruction; the reader's "
           "items that bear on the stage's fields are its evidence. The model fills the record in this order; a "
           "coder works through the stages in Metalens.\n"]
    for letter, st in zip(T.STAGE_LETTERS, T.STAGES):
        if ids is not None and st["id"] not in ids:
            continue
        kids = st.get("children") or []
        under = ", then " + " and ".join(c["level"] + "s" for c in kids) + " under each" if kids else ""
        out.append(f"### {letter}. {st['label']} ({st['level']}{under})\n")
        out.append(" ".join(st["help"].split()) + "\n")
        out.append("Fields: " + ", ".join(f"`{f}`" for f in st["fields"]) + "\n")
        for c in kids:
            out.append(f"Per {c['level']}: " + ", ".join(f"`{f}`" for f in c["fields"]) + "\n")
    return "\n".join(out)


def design_codebook_md():
    """The codebook of the design pass (pass d of scripts/extraction/split.py): the stages that fill study, task and
    arm variables, those three levels' variables, and the rules without the sections on which papers and on the
    result rows, which that pass never fills (17 Nov 2026: the full codebook was 85k characters, a third of them
    about fields the pass does not fill)."""
    rules = RULES.read_text(encoding="utf-8")
    keep = []
    for chunk in re.split(r"(?m)^(?=## )", rules):
        title = chunk.splitlines()[0][3:].strip() if chunk.startswith("## ") else None
        if title not in ("Which papers", "Result rows"):
            keep.append(chunk)
    head = ("# Codebook — data extraction (Work experiments), the design pass\n\n"
            "The design pass fills the study variables, then each task's variables and each arm's, for the tasks and arms "
            "listed in the user message (ids fixed, the reference arm's control type given). The outcomes and the result "
            "rows are filled by other passes and are not described here.\n\n")
    return head + stages_md(("design", "define", "label")) + "\n## Variables\n\n" + variables_md(("study", "task", "arm")) + "\n" + "".join(keep)


def codebook_md():
    rules = RULES.read_text(encoding="utf-8")
    head = (
        "# Codebook — data extraction (Work experiments)\n\n"
        f"<!-- generated by scripts/extraction/codebook.py from scripts/extraction/taxonomy.py "
        f"(schema {T.schema_hash()}) and labeling/rules.md; edit those, not this file -->\n\n"
        "The extraction records, for every included paper, the study variables of the review's taxonomy, "
        "the tasks the participants performed, the arms of each task (the reference arm included) and one "
        "result row per arm, outcome measure, subgroup and horizon, every number with a verbatim quote and "
        "page. The four levels are described under Units in the rules; the stages the record is built in "
        "come first, then the variables by level.\n\n")
    return head + stages_md() + "\n## Variables\n\n" + variables_md() + "\n" + rules


def rubric_md():
    rows = T.complexity_rubric()
    out = ["# Task complexity rubric\n",
           f"<!-- generated by scripts/extraction/codebook.py from the sheet's four complexity rows (schema "
           f"{T.schema_hash()}); edit the sheet (variable_taxonomy.xlsx, tab taxonomy), export it, run "
           "taxonomy.py --refresh and this script -->\n",
           "Each task is scored on four binary (Yes/No) dimensions from the four descriptive fields of its "
           "extraction (`knowledge_education`, `goal_path_specification`, `interdependence`, "
           "`resources_context`), never from the paper's own framing of the task and never from its grading "
           "structure. A task is **Complex** when it scores Yes on at least three of the four dimensions; "
           "otherwise it is **Simple**. The model's scorer sees the four descriptions and nothing else of the "
           "paper; a coder scores from the paper itself and marks the sentences each score rests on.\n"]
    for i, (fld, dim, definition, notes) in enumerate(rows, 1):
        out.append(f"### Dimension {i}: {dim}\n")
        for para in [p for p in re.split(r"\n\s*\n|\n(?=(?:Yes|No) —)", definition) if p.strip()]:
            out.append(" ".join(para.split()) + "\n")
        if notes:
            out.append("Scoring notes: " + "\n".join(" ".join(l.split()) for l in notes.splitlines() if l.strip()) + "\n")
        out.append(f"Scored from the `{fld}` field.\n")
    return "\n".join(out)


def versions_md():
    log = T.changelog()
    out = ["# Taxonomy versions\n",
           f"<!-- generated by scripts/extraction/codebook.py; schema {T.schema_hash()} -->\n",
           f"Version 1 is the sheet (`base.csv`). Amendments are accepted per batch with "
           "`taxonomy_update.py --accept` and listed here in order.\n"]
    for r in T.REVISIONS:
        out.append(f"## Revision of `{r['field']}` ({r['date']}, {r['by']})\n")
        out.append(f"- {r['note']}\n")
    if not log:
        out.append("No amendments yet.\n")
    batches = {}
    for a in log:
        batches.setdefault(a["batch"], []).append(a)
    for b, items in batches.items():
        out.append(f"## Batch {b} ({items[0].get('date') or '?'}, {items[0].get('by') or '?'})\n")
        for a in items:
            if a["action"] == "add":
                src = f" (from: {', '.join(a['merged_from'])})" if a.get("merged_from") else ""
                out.append(f"- `{a['field']}`: added `{a['code']}` — {a.get('definition') or ''}{src}")
            elif a["action"] == "merge":
                out.append(f"- `{a['field']}`: \"{a.get('term')}\" → `{a['code']}`")
        out.append("")
    return "\n".join(out)


def check():
    """Option sets in the preset and the prompt against the taxonomy; the rubric against the old file."""
    bad = 0
    for problem in T.check_stages():
        print(f"stages: {problem}")
        bad += 1
    print("stages: every variable in one stage" if not bad else f"stages: {bad} problems")
    if PRESET.exists():
        spec = json.loads(PRESET.read_text())
        fields = {}
        for f in (spec.get("paper") or {}).get("fields") or []:
            fields[("study", f["name"])] = f
        ent = spec.get("entries") or {}
        for f in ent.get("fields") or []:
            fields[("task", f["name"])] = f
        for ch in ent.get("children") or []:
            for f in ch.get("fields") or []:
                fields[({"arms": "arm", "outcomes": "outcome", "results": "result"}.get(ch["key"], ch["key"]), f["name"])] = f
        for v in T.variables():
            f = fields.get((v["level"], v["field"]))
            if v.get("hidden"):
                if f:
                    print(f"preset shows the hidden field {v['field']}")
                    bad += 1
                continue
            if not f:
                print(f"preset lacks {v['level']}.{v['field']}")
                bad += 1
                continue
            if v["options"]:
                have = [o["value"] if isinstance(o, dict) else o for o in f.get("options") or []]
                want = [o["code"] for o in v["options"]]
                if v["open"] and v["type"] == "multi":
                    want = [c for c in want if c != "other"]     # the free term typed through allow_other IS the other
                if have != want:
                    print(f"preset options differ for {v['field']}: {have} vs {want}")
                    bad += 1
        print(f"preset: {len(fields)} fields checked" + ("" if not bad else f", {bad} problems"))
    else:
        print("no preset yet (metalens.py --preset writes it)")
    if PROMPT.exists():
        txt = PROMPT.read_text(encoding="utf-8")
        for v in T.variables():
            if v["filled"] in ("human", "summary", "code") or not v["options"]:
                continue
            missing = [o["code"] for o in v["options"] if f"`{o['code']}`" not in txt and o["code"] not in txt]
            if missing:
                print(f"prompt lacks options of {v['field']}: {missing}")
                bad += 1
        print("prompt: option sets checked")
    else:
        print("no prompt file yet (schema.py --write writes it)")
    if OLD_RUBRIC.exists():
        a = re.sub(r"[^a-z]", "", OLD_RUBRIC.read_text(encoding="utf-8").lower())
        b = re.sub(r"[^a-z]", "", rubric_md().lower())
        r = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
        print(f"complexity rubric vs Classification_Rubric.md: character similarity {r:.2f} (the sheet's text "
              f"is the source; the old file carried a few extra examples)")
    return bad


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    CODEBOOK.write_text(codebook_md(), encoding="utf-8")
    RUBRIC.write_text(rubric_md(), encoding="utf-8")
    VERSIONS.write_text(versions_md(), encoding="utf-8")
    DESIGN_CODEBOOK.parent.mkdir(parents=True, exist_ok=True)
    DESIGN_CODEBOOK.write_text(design_codebook_md(), encoding="utf-8")
    print(f"wrote {CODEBOOK.relative_to(ROOT)}, {RUBRIC.relative_to(ROOT)}, {VERSIONS.relative_to(ROOT)}, {DESIGN_CODEBOOK.relative_to(ROOT)} "
          f"(schema {T.schema_hash()})")
    if a.check:
        return 1 if check() else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
