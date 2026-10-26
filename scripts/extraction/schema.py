#!/usr/bin/env python3
"""The model's output schema and system prompt for the extraction, the complexity scoring and
the summary, built from the taxonomy and the codebook so they cannot diverge.

    python3 -m scripts.extraction.schema --write [--note TEXT]   # write prompts/extract.md and log the version
    python3 -m scripts.extraction.schema --tokens                # size of the system prompt

A field of the taxonomy is returned as an object {value, quote, page} when it has its own
quote, with `proposed` added on open-vocabulary fields; as a plain value otherwise. A result
row's statistics (n, mean, sd) share one quote (stats_quote, stats_page), its effect fields
share another (effect_quote, effect_page) and the abstract number has abstract_quote and
abstract_page. Confidence is rated per group with a level and a note.

prompt_hash() covers the system prompt, the schemas and the model; extract.py refuses to run
until the current hash has been logged with --write, so that every run is traceable to a
prompt version in labeling/prompts/versions.jsonl.
"""

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402
from .llm import MODEL  # noqa: E402

PROMPTS = T.EXTRACTION / "prompts"
PROMPT_FILE = PROMPTS / "extract.md"
VERSIONS = PROMPTS / "versions.jsonl"
CODEBOOK = T.EXTRACTION / "codebook.md"
LEVELS = ("high", "medium", "low")
QUOTE_GROUPS = {"stats": ("stats_quote", "stats_page"), "effect": ("effect_quote", "effect_page"),
                "abstract": ("abstract_quote", "abstract_page")}
JTYPE = {"string": "string", "text": "string", "integer": "integer", "number": "number", "boolean": "boolean",
         "enum": "string", "multi": "array", "list": "array"}


def model_fields(level):
    """The fields the model fills at a level (not the code-, human- or summary-filled ones)."""
    return [v for v in T.by_level(level) if v["filled"] == "model"]


def wrapped(v):
    """Whether the field is returned as {value, ...}: fields with their own quote (other than the
    result cells that share a row quote) and open-vocabulary fields."""
    return (v["ev"] == "value" and not v["qg"]) or v["open"]


def _value_type(v, nullable):
    # Category codes are not `enum`s in the schema: Gemini rejects a response schema beyond a
    # few hundred nodes (the full declaration with every option list fails, without them it
    # passes), so the codes are listed in the prompt and checked in code (checks.categories),
    # and an amendment to the taxonomy never changes the schema.
    t = JTYPE[v["type"]]
    if v["type"] == "enum":
        return {"type": ["string", "null"]} if nullable else {"type": "string"}
    if v["type"] == "multi":
        return {"type": "array", "items": {"type": "string"}}
    if v["type"] == "list":
        return {"type": "array", "items": {"type": "string"}}
    return {"type": [t, "null"]} if nullable else {"type": t}


def field_schema(v):
    nullable = not v["required"]
    val = _value_type(v, nullable)
    if not wrapped(v):
        return val
    props = {"value": val}
    req = ["value"]
    if v["ev"] == "value" and not v["qg"]:
        props["quote"] = {"type": "string"}
        props["page"] = {"type": "integer"}
        req += ["quote", "page"]
    if v["open"]:
        props["proposed"] = {"type": ["string", "null"]}
        req.append("proposed")
    return {"type": "object", "properties": props, "required": req}


def _conf(groups):
    return {"type": "object",
            "properties": {g: {"type": "object", "properties": {"level": {"type": "string", "enum": list(LEVELS)},
                                                               "notes": {"type": "string"}},
                               "required": ["level", "notes"]} for g in groups},
            "required": list(groups)}


def groups(level):
    seen = []
    for v in T.by_level(level):
        if v["conf"] and v["conf"] not in seen:
            seen.append(v["conf"])
    return seen


def _object(fields, extra=None, conf_groups=()):
    props = {v["field"]: field_schema(v) for v in fields}
    props.update(extra or {})
    if conf_groups:
        props["confidence"] = _conf(conf_groups)
    return {"type": "object", "properties": props, "required": list(props)}


def extract_schema():
    results = _object(model_fields("result"),
                      extra={q: ({"type": ["string", "null"]} if q.endswith("quote") else {"type": ["integer", "null"]})
                             for pair in QUOTE_GROUPS.values() for q in pair},
                      conf_groups=groups("result"))
    arms = _object(model_fields("arm"), conf_groups=groups("arm"))
    tasks = _object(model_fields("task"), extra={"arms": {"type": "array", "items": arms},
                                                 "results": {"type": "array", "items": results}},
                    conf_groups=groups("task"))
    study = _object(model_fields("study"), conf_groups=groups("study"))
    return {"type": "object", "properties": {"study": study, "tasks": {"type": "array", "items": tasks}},
            "required": ["study", "tasks"]}


EXTRACT_SCHEMA = extract_schema()


def _item_field_schema(v):
    """Pass 2: a field with its own evidence is {value, items: [ids]} (+ proposed on open fields);
    result cells share stats_items / effect_items / abstract_items."""
    nullable = not v["required"]
    val = _value_type(v, nullable)
    if not wrapped(v):
        return val
    props, req = {"value": val}, ["value"]
    if v["ev"] == "value" and not v["qg"]:
        props["items"] = {"type": "array", "items": {"type": "integer"}}
        req.append("items")
    if v["open"]:
        props["proposed"] = {"type": ["string", "null"]}
        req.append("proposed")
    return {"type": "object", "properties": props, "required": req}


def _item_object(fields, extra=None, conf_groups=()):
    props = {v["field"]: _item_field_schema(v) for v in fields}
    props.update(extra or {})
    if conf_groups:
        props["confidence"] = _conf(conf_groups)
    return {"type": "object", "properties": props, "required": list(props)}


def passage_schema():
    results = _item_object(model_fields("result"),
                           extra={f"{g}_items": {"type": "array", "items": {"type": "integer"}} for g in QUOTE_GROUPS},
                           conf_groups=groups("result"))
    arms = _item_object(model_fields("arm"), conf_groups=groups("arm"))
    tasks = _item_object(model_fields("task"), extra={"arms": {"type": "array", "items": arms},
                                                      "results": {"type": "array", "items": results}},
                         conf_groups=groups("task"))
    study = _item_object(model_fields("study"), conf_groups=groups("study"))
    return {"type": "object", "properties": {"study": study, "tasks": {"type": "array", "items": tasks}},
            "required": ["study", "tasks"]}


PASSAGE_SCHEMA = passage_schema()

PASSAGE_ANSWER = """
## How to answer (from the items)

You are given numbered evidence items — passages and tables a first reader took from the
paper's methods, results and appendix — and nothing else of the paper. Fill the record from
the items alone. Return one JSON object with `study` and `tasks`, following the schema.

- A field with its own evidence is an object `{"value": ..., "items": [ids]}`: the ids of
  the items that establish the value (one or more). A field marked open adds `"proposed"`.
  Every other field is a plain value (or null). A value no item supports is null.
- In a result row, `n`, `mean` and `sd` cite `stats_items`; `effect_reported`,
  `effect_value`, `se`, `ci_low`, `ci_high` and `p_value` cite `effect_items`;
  `abstract_number` cites `abstract_items`. Copy numbers exactly as the item prints them.
- `confidence` rates each group (`design`, `sample` on the study; `task`, `complexity` on a
  task; `arm` on an arm; `results` on a row) as high, medium or low with a short note: high
  when an item states the value plainly, medium when it is inferred from several items,
  low when the items do not let you decide.
- A category field takes one of the codes listed for it in the codebook, exactly as
  written, or `other` where the field is open.
- You do not see the abstract: leave `abstract_number`, `abstract_items` and `is_main`
  null; they are filled afterwards by matching the abstract's numbers to your rows.
"""

ABSTRACT_MATCH_PROMPT = """# Matching the abstract's numbers to the extracted rows

You are given a paper's abstract and the result rows extracted from its methods and
results (one line per row: id, arm vs comparison arm, measure, subgroup, horizon, the
numbers). For every number the abstract states about an effect of the AI, say which row it
is the number of, or derives from (a percentage change computed from two means, a
standardized difference of a mean difference): give the number exactly as the abstract
prints it, the abstract sentence it sits in, verbatim, and the row id, or null when no row
carries it. A number about the sample (how many participants) is not an effect: skip it.
"""
ABSTRACT_MATCH_SCHEMA = {"type": "object", "properties": {"matches": {"type": "array", "items": {"type": "object", "properties": {
    "number": {"type": "string"}, "sentence": {"type": "string"}, "row": {"type": ["string", "null"]}},
    "required": ["number", "sentence", "row"]}}}, "required": ["matches"]}


def passage_system_prompt():
    return HEAD.replace("You read the full text of one paper", "You fill the record of one paper from the evidence items of a first reading") \
        .replace("The text was extracted from the PDF;\neach page starts with a line `=== PAGE n ===`, and n is the page number you cite. Read the\nwhole paper, tables and appendices included, before answering; the main results usually\nsit in tables, and the task instructions in an appendix.", "") \
        + codebook_text() + PASSAGE_ANSWER + iwa_block()


def passage_prompt_hash():
    return hashlib.sha256(json.dumps([passage_system_prompt(), PASSAGE_SCHEMA, MODEL, T.schema_hash()], sort_keys=True).encode()).hexdigest()[:10]
SCHEMA_NODE_LIMIT = 880          # above this Gemini answered 400 INVALID_ARGUMENT (990 failed, 896 passed)


def schema_nodes(s):
    if isinstance(s, dict):
        return 1 + sum(schema_nodes(v) for v in s.values())
    if isinstance(s, list):
        return sum(schema_nodes(v) for v in s)
    return 1

COMPLEXITY_SCHEMA = {"type": "object", "properties": {
    **{f: {"type": "object", "properties": {"score": {"type": "string", "enum": ["yes", "no"]},
                                             "reason": {"type": "string"}}, "required": ["score", "reason"]}
       for f, _ in T.SCORE}},
    "required": [f for f, _ in T.SCORE]}

SUMMARY_SCHEMA = {"type": "object", "properties": {
    "summary": {"type": "string"},
    "evidence_statements": {"type": "array", "items": {"type": "object", "properties": {
        "statement": {"type": "string"}, "quote": {"type": "string"}, "page": {"type": "integer"},
        "result_ref": {"type": ["string", "null"]}}, "required": ["statement", "quote", "page", "result_ref"]}}},
    "required": ["summary", "evidence_statements"]}


# ------------------------------------------------------------------ prompts

HEAD = """# Data extraction — Work experiments

You read the full text of one paper included in a systematic review of the effects of
generative AI on work, and you fill its record: the study variables, the tasks the
participants performed, the arms of each task (the no-AI baseline included) and one result
row per arm, outcome measure, subgroup and horizon. The text was extracted from the PDF;
each page starts with a line `=== PAGE n ===`, and n is the page number you cite. Read the
whole paper, tables and appendices included, before answering; the main results usually
sit in tables, and the task instructions in an appendix.

The codebook below defines every variable and the rules that settle the open cases. Follow
it literally: a value the paper does not give is null, never a guess; a category that does
not fit is `other` with the paper's own term; every quote is verbatim.

"""

ANSWER = """
## How to answer

Return one JSON object with `study` and `tasks`, following the schema you are given.

- A field with its own quote is an object `{"value": ..., "quote": "...", "page": n}`; a
  field marked open adds `"proposed"`: the paper's own term and a few words on what it means
  when `value` is `other`, null otherwise. Every other field is a plain value (or null).
- `tasks` holds one object per task, each with its `arms` (one per condition, the baseline
  first) and its `results` (one row per arm × measure × subgroup × horizon, baseline rows
  included). In a result row, `n`, `mean` and `sd` share one quote (`stats_quote`,
  `stats_page`: the table row or sentence they are printed in); `effect_reported`,
  `effect_value`, `se`, `ci_low`, `ci_high` and `p_value` share another (`effect_quote`,
  `effect_page`); `abstract_number` has `abstract_quote` and `abstract_page` (the abstract
  sentence). A quote group with no value is null.
- `confidence` rates each group (`design`, `sample` on the study; `task`, `complexity` on a
  task; `arm` on an arm; `results` on a row) as high, medium or low with a short note, as
  the codebook's Confidence section says.
- A category field takes one of the codes listed for it in the codebook, exactly as written
  (`professionals_in_domain`, `11`, `ai_vs_no_ai`), or `other` where the field is open.
- Use the paper's own numbers and words. Do not compute, convert or round. When the paper
  reports more rows than fit, keep every main estimate and every baseline row first, then
  the other specifications in the paper's order.
"""

SHORT = ("\n\nThe previous answer was too long to return. Answer again with the main estimates only: "
         "for each task its arms, the baseline rows and, per measure, the one specification the paper "
         "points to, plus at most one subgroup split per measure. Note in study_notes what was left out.")


def iwa_block():
    rows = T.iwa_list()
    lines = [f"- {r['iwa_id']} {r['iwa_title']} [{r['gwa_title']}]" for r in rows]
    return ("\n## O*NET intermediate work activities (for `iwa`)\n\nChoose up to three ids from this list; "
            "the activity in brackets is the general work activity the id belongs to.\n\n" + "\n".join(lines) + "\n")


def codebook_text():
    if not CODEBOOK.exists():
        raise SystemExit("no codebook: run python3 -m scripts.extraction.codebook first")
    txt = CODEBOOK.read_text(encoding="utf-8")
    # the model does not see the generator comment
    lines = [l for l in txt.splitlines() if not l.startswith("<!--")]
    return "\n".join(lines).strip() + "\n"


def system_prompt():
    return HEAD + codebook_text() + ANSWER + iwa_block()


COMPLEXITY_HEAD = """# Task complexity scoring

You score one task on four binary dimensions from four descriptions written by an extractor
who read the paper. You see only these descriptions: not the paper, not its title, not the
extractor's or anyone's score. Apply the rubric below literally and give, per dimension, the
score and one sentence of reason that points to what in the description decides it.

"""


def complexity_prompt():
    p = T.EXTRACTION / "complexity_rubric.md"
    lines = [l for l in p.read_text(encoding="utf-8").splitlines() if not l.startswith("<!--")]
    return COMPLEXITY_HEAD + "\n".join(lines).strip() + "\n"


SUMMARY_PROMPT = """# Summary of one paper

You are given the full text of a paper included in a systematic review of the effects of
generative AI on work, and the record extracted from it (its tasks, arms and result rows).
Write two things.

1. `summary`: four to eight sentences, in plain language, stating what the study did and its
   main findings with their numbers as the paper prints them (the size of the effect, its
   sign, the measure, the sample). Nothing that is not in the paper; no evaluation.
2. `evidence_statements`: one row per finding in the summary, the finding in one sentence
   with the number as printed, each backed by a verbatim quote from the paper — one contiguous
   span of 10 to 60 words from a single page, copied exactly, with its page number (pages are
   marked `=== PAGE n ===`) — and `result_ref`, the result row of the record it rests on,
   written as `task_id/arm/measure` exactly as in the record, or null when no row of the
   record carries this finding (which is itself useful to know).

Quote the results sections and tables where you can, not only the abstract. Give every
finding of the summary a statement; give no statement without a quote.
"""


def prompt_hash():
    blob = json.dumps([system_prompt(), EXTRACT_SCHEMA, SUMMARY_PROMPT, SUMMARY_SCHEMA, complexity_prompt(),
                       COMPLEXITY_SCHEMA, MODEL, T.schema_hash()], sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:10]


def logged_versions():
    if not VERSIONS.exists():
        return []
    return [json.loads(l) for l in VERSIONS.read_text().splitlines() if l.strip()]


def current_is_logged():
    v = logged_versions()
    return bool(v) and v[-1]["hash"] == prompt_hash()


def write_prompt(note=""):
    PROMPTS.mkdir(parents=True, exist_ok=True)
    h = prompt_hash()
    PROMPT_FILE.write_text(
        f"<!-- extraction prompt; hash {h}; taxonomy schema {T.schema_hash()}; model {MODEL} -->\n\n"
        "<!-- extractor:begin -->\n" + system_prompt() + "\n<!-- extractor:end -->\n\n"
        "<!-- summary:begin -->\n" + SUMMARY_PROMPT + "\n<!-- summary:end -->\n\n"
        "<!-- complexity:begin -->\n" + complexity_prompt() + "\n<!-- complexity:end -->\n", encoding="utf-8")
    (PROMPTS / "extract_schema.json").write_text(json.dumps(EXTRACT_SCHEMA, indent=1))
    if not current_is_logged():
        with VERSIONS.open("a") as f:
            f.write(json.dumps({"hash": h, "schema": T.schema_hash(), "model": MODEL,
                                "at": time.strftime("%Y-%m-%dT%H:%M:%S"), "note": note}) + "\n")
    return h


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--note", default="")
    ap.add_argument("--tokens", action="store_true")
    a = ap.parse_args()
    if a.write:
        h = write_prompt(a.note)
        print(f"prompt {h} -> {PROMPT_FILE.relative_to(T.ROOT)} (logged in versions.jsonl)")
    s = system_prompt()
    print(f"system prompt: {len(s):,} chars, about {len(s) // 4:,} tokens; hash {prompt_hash()}; "
          f"logged: {current_is_logged()}")
    n = schema_nodes(EXTRACT_SCHEMA)
    print(f"schema: {n} nodes" + (f" — ABOVE the {SCHEMA_NODE_LIMIT}-node limit Gemini accepts" if n > SCHEMA_NODE_LIMIT else ""))
    if a.tokens:
        print(f"  codebook {len(codebook_text()):,} chars, IWA list {len(iwa_block()):,} chars, "
              f"schema {len(json.dumps(EXTRACT_SCHEMA)):,} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
