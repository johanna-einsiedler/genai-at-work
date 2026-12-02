#!/usr/bin/env python3
"""Four-pass extraction of one paper — a trial of the split design (27 Oct 2026).

    python3 -m scripts.extraction.split --rid 7c28763e769d [--model M] [--yes]

The passes, in the order they run:

- b `exhibits`: every table of the paper, every figure that prints numbers and every sentence
  that states a number about an outcome, an effect or a sample, transcribed as printed from
  the whole paper. Every numeric cell and every quoted sentence is looked up on its page.
- a `estimands`: what the paper estimates — its tasks (distinct work by a distinct sample), its
  arms (the reference arm first, with what each got and who was in it), its outcomes, and every
  task × arm × reference arm × outcome × subgroup × horizon combination, each a statement with
  the sentence that establishes it; read from the whole paper and the exhibits' headers. No
  numbers.
- c `estimates`: for each estimand every estimate the paper reports, one per specification,
  with its role (main, supporting, robustness), its cell address in the exhibits and the
  numbers as printed — the reference arm's and the treatment arm's. The introduction and the
  discussion decide which estimate is the main one; every number comes from pass b.
- d `design`: the codebook's study, task and arm variables for the tasks and arms of pass a.

The passes are assembled into the usual record (study → tasks → arms + results: a reference
row and a treatment row per estimate), the quotes verified, the checks run, and everything
written to labeling/split/<rid>/ with a review document (review.md). The abstract is withheld
from every pass; the model's answers are cached per prompt version under labeling/llm/.
"""

import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import load_pool  # noqa: E402
from ..screening.fulltext_judge import check_quote, load_text, raw_pages, snap_quote  # noqa: E402
from ..textnorm import norm  # noqa: E402
from . import checks as C
from . import pass_checks as PC  # noqa: E402
from . import schema as S  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .checks import FOUND_ALL as FOUND, table_cells  # noqa: E402
from .extract import titles  # noqa: E402
from .llm import MODEL, Cache, Pending, cached_call, client as make_client, cost, spent  # noqa: E402
from .passages import table_text  # noqa: E402
from .sections import ABSTRACT, HEADING, classify  # noqa: E402

OUT = T.EXTRACTION / "split"
STORE = T.EXTRACTION / "llm"
MAX_OUT = 60000
ROLES = ("main", "supporting", "robustness")
SHORT_A = ("\n\nThe previous answer was too long to return. Answer again with the same units but shorter: quotes of at most 25 words, "
           "descriptions of one short sentence, and only the estimands the paper reports a number for.")
SHORT_C = ("\n\nThe previous answer was too long to return. Answer again with the main estimate of each estimand only (role main), "
           "quotes of at most 25 words, and the orphan numbers summarised as one entry per exhibit.")
PARTS_ABOVE = 100   # estimands: a longer list is asked for in parts (the answer for more does not fit the model's output)
PART = 40           # estimands per part; the whole list is shown each time, the part's estimands marked
FIT_ESTIMATES = 60  # estimates one answer holds with room to spare (run_estimates)


# ------------------------------------------------------------------ the text

def without_abstract(raw, abstract=""):
    """The text with the abstract block dropped: the lines that print the pool's abstract (its
    first and last words located in the first pages), else from an 'Abstract' line to the first
    heading after it (a keywords line, or 3,000 characters); the page markers kept."""
    lines = raw.splitlines()
    if abstract:
        words = abstract.split()
        head, tail = norm(" ".join(words[:6])), norm(" ".join(words[-6:]))
        i = next((k for k, l in enumerate(lines[:600]) if head and head in norm(l)), None)
        if i is not None:
            j = next((k for k in range(i, min(len(lines), i + 80)) if tail and tail in norm(lines[k])), None)
            if j is None:                                  # the last words straddle a line break: the next blank line
                j = next((k for k in range(i + 1, min(len(lines), i + 80)) if not lines[k].strip()), min(len(lines) - 1, i + 30))
            an = norm(abstract)                            # in a two-column page the abstract's lines interleave with others: drop its own only
            own = lambda l: len(norm(l)) >= 12 and norm(l) in an
            kept = [l for k, l in enumerate(lines) if not (i <= k <= j and (own(l) or not l.strip())) or l.startswith("=== PAGE ")]
            return "\n".join(kept), True
    start = next((i for i, l in enumerate(lines[:400]) if ABSTRACT.match(l.strip())), None)
    if start is None:
        return raw, False
    end, chars = None, 0
    for j in range(start + 1, min(len(lines), start + 400)):
        s = lines[j].strip()
        chars += len(s) + 1
        m = HEADING.match(s) if s and len(s) <= 70 and s[0].isalnum() else None
        if (m and classify(m.group("name")) and chars > 200) or re.match(r"^(keywords?|jel\b)", s, re.I) or chars > 3000:
            end = j
            break
    end = end or min(len(lines), start + 60)
    kept = [l for k, l in enumerate(lines) if not (start <= k < end) or l.startswith("=== PAGE ")]
    return "\n".join(kept), True


# ------------------------------------------------------------------ pass b: exhibits

EXHIBITS_SCHEMA = {"type": "object", "properties": {
    "tables": {"type": "array", "items": {"type": "object", "properties": {
        "id": {"type": "string"}, "page": {"type": "integer"}, "caption": {"type": "string"},
        "panels": {"type": "array", "items": {"type": "object", "properties": {
            "panel": {"type": ["string", "null"]},
            "header": {"type": "array", "items": {"type": "string"}},
            "rows": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}}},
            "required": ["panel", "header", "rows"]}},
        "notes": {"type": "string"}}, "required": ["id", "page", "caption", "panels", "notes"]}},
    "figures": {"type": "array", "items": {"type": "object", "properties": {
        "id": {"type": "string"}, "page": {"type": "integer"}, "caption": {"type": "string"},
        "numbers": {"type": "array", "items": {"type": "object", "properties": {
            "label": {"type": "string"}, "value": {"type": "string"}}, "required": ["label", "value"]}},
        "note": {"type": "string"}}, "required": ["id", "page", "caption", "numbers", "note"]}},
    "text_numbers": {"type": "array", "items": {"type": "object", "properties": {
        "page": {"type": "integer"}, "quote": {"type": "string"}, "about": {"type": "string"}},
        "required": ["page", "quote", "about"]}}},
    "required": ["tables", "figures", "text_numbers"]}

EXHIBITS_PROMPT = """# Transcribing a paper's exhibits — pass b

You transcribe, from the full text of one paper (a study of generative AI at work; each page
starts with a line `=== PAGE n ===`, and n is the page you cite), every place a number is
reported:

- `tables`: every table of the paper, main text and appendix, in full: its id as printed
  ("Table 2", "Table A1"), the page it starts on, its caption, its panels (one panel with
  `panel` null when the table has none), each with the header row and every row as the text
  layer prints them — every cell a string copied exactly (stars, parentheses, commas, minus
  signs), the row label first; a coefficient line and its standard-error line are separate
  rows (the standard-error row's label is the coefficient row's label plus " (SE)");
  `notes` holds the table's notes (what the parentheses are, clustering, controls, N).
- `figures`: every figure whose caption, axes or annotations print numbers that estimate an
  effect or describe an arm: id, page, caption, the printed numbers each with its label as
  printed, and a note on what the figure shows. A figure without printed numbers is listed
  with an empty `numbers` list.
- `text_numbers`: every sentence of the text, in any section, that states a number about an
  outcome, an effect, a sample or an arm — the verbatim sentence (10 to 80 words, from one
  page, no paraphrase, no ellipsis), its page, and `about`: a few words on what the number is.

Do not compute, round, convert or interpret. Do not shorten a table: a number you leave out
cannot be used later. The abstract is withheld.
"""
SHORT_B = ("\n\nThe previous answer was too long to return. Answer again with every table of the main text in full, "
           "the appendix tables that report effects of the AI, the figures, and the text sentences of the results section only.")


def verify_exhibits(ex, pages, rpages):
    for tb in ex.get("tables") or []:
        pg = int(tb.get("page") or 0)
        cells = [c for p in tb.get("panels") or [] for row in p.get("rows") or [] for c in row]
        nums = [c for c in cells if re.search(r"\d", str(c))][:60]
        found = sum(1 for c in nums if table_cells(str(c), pg, pages) is not None)
        tb["cells_checked"], tb["cells_found"] = len(nums), found
        tb["check"] = "table_cells" if nums and found >= 0.7 * len(nums) else ("empty" if not nums else "not_found")
        for p in tb.get("panels") or []:
            p["markdown"] = table_text({"caption": p.get("panel") or "", "header": p.get("header") or [], "rows": p.get("rows") or []})
    for fg in ex.get("figures") or []:
        pg = int(fg.get("page") or 0)
        nums = [str(n.get("value")) for n in fg.get("numbers") or [] if re.search(r"\d", str(n.get("value") or ""))][:40]
        fg["numbers_checked"] = len(nums)
        fg["numbers_found"] = sum(1 for v in nums if table_cells(v, pg, pages) is not None)
    for tn in ex.get("text_numbers") or []:
        check_passage(tn, pages, rpages)
    return ex


def check_passage(obj, pages, rpages, qk="quote", pk="page", ck="check"):
    """The quote check of the screening judge on one object: found on its page, snapped to the
    paper's wording, found as table cells, or not found."""
    q, pg = obj.get(qk) or "", int(obj.get(pk) or 0)
    if not q:
        obj[ck] = "empty"
        return obj
    st = check_quote(q, pg, pages)
    if st == "not_found":
        hit = snap_quote(q, pg, rpages)
        if hit:
            obj["model_" + qk], obj[qk], obj[pk], st = q, hit[0], hit[1], "snapped"
        else:
            tp = table_cells(q, pg, pages)
            if tp is not None:
                obj[pk], st = tp, "table_cells"
    elif st == "empty" and any(ch.isdigit() for ch in q):          # a cell too short for the text check ("2.12 (0.881)"): its numbers on one page
        tp = table_cells(q, pg, pages)
        if tp is not None:
            obj[pk], st = tp, "table_cells"
    obj[ck] = st
    return obj


def exhibit_headers(ex):
    out = []
    for tb in ex.get("tables") or []:
        out.append(f"- {tb.get('id')} (p. {tb.get('page')}): {tb.get('caption')}")
        for p in tb.get("panels") or []:
            head = " | ".join(p.get("header") or [])
            rows = "; ".join(str((r or [''])[0]) for r in (p.get("rows") or [])[:40])
            out.append(f"    {'panel ' + p['panel'] + ': ' if p.get('panel') else ''}columns: {head}\n    rows: {rows}")
    for fg in ex.get("figures") or []:
        out.append(f"- {fg.get('id')} (p. {fg.get('page')}): {fg.get('caption')} — {fg.get('note')}")
    return "\n".join(out) or "(no tables or figures)"


def exhibits_text(ex):
    out = []
    for tb in ex.get("tables") or []:
        out.append(f"## {tb.get('id')} (p. {tb.get('page')}) — {tb.get('caption')}")
        for p in tb.get("panels") or []:
            out.append(p.get("markdown") or "")
        if tb.get("notes"):
            out.append(f"Notes: {tb['notes']}")
    for fg in ex.get("figures") or []:
        out.append(f"## {fg.get('id')} (p. {fg.get('page')}) — {fg.get('caption')}\n{fg.get('note')}")
        for n in fg.get("numbers") or []:
            out.append(f"- {n.get('label')}: {n.get('value')}")
    out.append("## Numbers stated in the text")
    for tn in ex.get("text_numbers") or []:
        out.append(f"- (p. {tn.get('page')}) “{tn.get('quote')}” — {tn.get('about')}")
    return "\n\n".join(out)


# ------------------------------------------------------------------ pass a: estimands

def _q(extra=None):
    props = {"quote": {"type": "string"}, "page": {"type": "integer"}}
    props.update(extra or {})
    return props


ESTIMANDS_SCHEMA = {"type": "object", "properties": {
    "tasks": {"type": "array", "items": {"type": "object", "properties": _q({
        "task_id": {"type": "string"}, "name": {"type": "string"}, "description": {"type": "string"},
        "sample": {"type": "string"}}), "required": ["task_id", "name", "description", "sample", "quote", "page"]}},
    "arms": {"type": "array", "items": {"type": "object", "properties": _q({
        "arm_id": {"type": "string"}, "task_ids": {"type": "array", "items": {"type": "string"}},
        "label": {"type": "string"}, "is_reference": {"type": "boolean"}, "control_type": {"type": ["string", "null"]},
        "treatment": {"type": "string"}, "sample": {"type": "string"}, "n": {"type": ["integer", "null"]},
        "n_quote": {"type": ["string", "null"]}, "n_page": {"type": ["integer", "null"]}}),
        "required": ["arm_id", "task_ids", "label", "is_reference", "control_type", "treatment", "sample", "n", "n_quote", "n_page", "quote", "page"]}},
    "outcomes": {"type": "array", "items": {"type": "object", "properties": _q({
        "outcome_id": {"type": "string"}, "measure": {"type": "string"}, "unit": {"type": ["string", "null"]},
        "direction": {"type": "string"}, "how_measured": {"type": "string"}, "finding_type": {"type": "string"},
        "measure_kind": {"type": ["string", "null"]}, "outcome_class": {"type": "string"}, "measured_on": {"type": "string"},
        "finding_type_proposed": {"type": ["string", "null"]}, "measure_kind_proposed": {"type": ["string", "null"]}}),
        "required": ["outcome_id", "measure", "unit", "direction", "how_measured", "finding_type", "measure_kind", "outcome_class", "measured_on",
                     "finding_type_proposed", "measure_kind_proposed", "quote", "page"]}},
    "estimands": {"type": "array", "items": {"type": "object", "properties": _q({
        "estimand_id": {"type": "string"}, "task_id": {"type": "string"}, "arm_id": {"type": "string"},
        "vs_arm_id": {"type": "string"}, "outcome_id": {"type": "string"}, "subgroup": {"type": "string"},
        "horizon": {"type": ["string", "null"]}, "contrast_type": {"type": "string"}, "contrast_type_proposed": {"type": ["string", "null"]},
        "exhibits": {"type": "array", "items": {"type": "string"}}, "statement": {"type": "string"}}),
        "required": ["estimand_id", "task_id", "arm_id", "vs_arm_id", "outcome_id", "subgroup", "horizon", "contrast_type",
                     "contrast_type_proposed", "exhibits", "statement", "quote", "page"]}},
    "subgroups": {"type": "array", "items": {"type": "object", "properties": _q({
        "label": {"type": "string"}, "task_ids": {"type": "array", "items": {"type": "string"}}, "definition": {"type": "string"},
        "ordered_by": {"type": ["string", "null"]}, "position": {"type": ["string", "null"]}}),
        "required": ["label", "task_ids", "definition", "ordered_by", "position", "quote", "page"]}},
    "horizons": {"type": "array", "items": {"type": "object", "properties": _q({
        "label": {"type": "string"}, "task_ids": {"type": "array", "items": {"type": "string"}}, "definition": {"type": "string"}}),
        "required": ["label", "task_ids", "definition", "quote", "page"]}}},
    "required": ["tasks", "arms", "outcomes", "estimands", "subgroups", "horizons"]}


def estimands_prompt():
    codes = "\n".join(f"- `{name}`{where}: {T.help_text(name, level)}" for name, level, where in [
        ("control_type", "arm", " (the reference arm; null on the others)"), ("contrast_type", "result", ""),
        ("direction", "result", ""), ("finding_type", "result", ""),
        ("measure_kind", "result", " (a performance outcome only; null for the other classes)"),
        ("outcome_class", "result", ""), ("measured_on", "result", "")])
    return """# What the paper estimates — pass a

You read the full text of one paper (a study of generative AI at work; each page starts with
a line `=== PAGE n ===`, and n is the page you cite) together with the headers of its tables
and figures, and you list what the paper estimates. You report no numbers: another pass maps
the numbers to your list, so the list has to be complete.

Units:
- A **task** is one distinct piece of work done by one distinct sample: the same work given
  to two samples is two tasks; two kinds of work given to one sample are two tasks; one piece
  of work scored on several measures is one task. Measurement occasions are never tasks: a
  pre-treatment round and a post-treatment round of the same kind of work by the same sample,
  a later task of the same kind, a follow-up survey two weeks or two months on, are horizons of
  the one task whose sample they measure; a paper with one kind of work and one sample has one
  task. A replication of the same work with new participants is a second task; parts of one
  assignment scored separately are one task. Ids T1, T2 … in the paper's order; `sample` says
  who did it. Everything the paper reports a contrast for is listed here, work or not, so
  that its outcomes have a home: a questionnaire, a skills or creativity test, an imagined
  task, the AI's own output scored without a person, the take-up of the tool, a programme's
  or a market's result are entries of this list too, and `description` says plainly what they
  are (a later pass sorts entries by kind; nothing is dropped here). An analysis that pools
  several entries of the paper (three sites' experiments averaged, several countries' samples
  pooled) is its own entry whose `description` begins "pooled over T1, T2 …"; it is never
  merged into one of them. The participants' regular work observed over a period (office work
  in a suite of applications, clinical practice, a developer's weekly output) is one entry.
  In a reversed design, where the AI acts in place of a worker and the other side's reaction
  is measured, the entry is the work replaced, and `description` says who the AI stood in for.
- An **arm** is a condition of a task: the reference arm first (the arm the others are
  compared with; `is_reference` true, `control_type` says what it is), then one treatment arm
  per AI condition, in the paper's order. Ids C for the reference arm, then T1, T2 …; an arm
  that serves several tasks lists them all in `task_ids`. Say what the arm got (`treatment`),
  who was in it (`sample`) and how many (`n`, as printed, with `n_quote` the sentence or
  table row that prints that number and `n_page`; all three null when not stated). A task may
  have two reference arms (a no-AI control beside a placebo tool, say): ids C and C2, each
  `is_reference` true with its own `control_type`, and every estimand names the one it is
  compared with. In a one-group before-and-after design the before period is the reference
  arm (`control_type` no_ai_prior). When the AI is taken away (a ban, an outage, the end of a
  trial or of access), the period or group with the AI is the treatment arm whatever the
  paper calls it, and the reference arm's `control_type` is no_ai_after. Subgroups are not
  arms: juniors and seniors in one condition are one arm, and their split is a subgroup of
  the estimand.
- An **outcome** is a measure the paper reports with a contrast between arms and takes while
  the treatment arm has the AI in use: work performance, time, quality, behaviour, use of the
  tool, self-reports, labour-market outcomes — every one, with its unit, which side is better
  (`direction`), how it was measured and its classes. A measure taken afterwards without the
  AI (a post-test, a retention test, later unaided work) is not an outcome here: mention it in
  the task's `description` and list no estimand for it. For a performance outcome give `measure_kind`, what the measure counts; its
  `finding_type` follows from the kind (a duration, a count per period, a throughput or a
  completion share is productivity_time; a rating, a pass rate or an error count is
  productivity_quality; a dispersion statistic is performance_dispersion).
- An **estimand** is one task, one arm compared with one reference arm, one outcome, one
  subgroup ("full sample", or the split as the paper names it: "below-median initial grade")
  and one horizon (null when there is one point of measurement, else the occasion as the
  paper names it: "task 1 (pre-treatment)", "task 2 (post-treatment)", "2-week follow-up"). List every combination the paper reports an estimate for —
  every subgroup split and every horizon included — and nothing the paper does not estimate.
  One comparison is one estimand however many exhibits report it: the same arm, reference
  arm, outcome, subgroup and horizon reported in a table and again in a figure or in the text
  is listed once, with every exhibit in `exhibits`. `vs_arm_id` is never the arm itself. An
  interaction (the AI effect by gender, say) is its own estimand whose `subgroup` names the
  two groups compared, in the order the coefficient takes them: "low skill vs high skill"
  means the AI effect for the low-skill group minus the effect for the high-skill group, and
  the first-named group is the one the coefficient is for. A split the paper reports by level
  gets one estimand per level it reports, every level (the bottom quintile and the top
  quintile, novices and experts), never one side alone; where the paper reports both the
  levels and their interaction, all are listed.
  `statement`: one sentence of the form "In <task>, <arm> versus <reference arm> on
  <outcome>[, for <subgroup>][, at <horizon>]". `exhibits`: the ids of the tables and figures
  that hold its estimates (from the headers given; empty when the estimate is only in the
  text).
- A **subgroup** and a **horizon** are units of their own, so that each has its sentence.
  `subgroups` lists every subgroup an estimand names, once: `label` exactly as the estimands'
  `subgroup` writes it, the tasks it is used in (`task_ids`), and `definition`, the variable
  and the cut that make the group ("accounts with no organisation in their profile", "below
  the median score on the pre-test"); for an interaction ("low skill vs high skill"), the two
  groups it compares. Where the split is by a level of something ordered — skill, prior
  performance, experience, tenure, education, seniority — `ordered_by` names it and `position`
  says where the group stands: `low`, `middle` or `high` (the bottom quintile and "novices" are
  low, "PGY3" and "above the median" are high); for an interaction, the position of the
  first-named group, the one the coefficient is for. Both are null for a split that has no
  order (gender, country, firm). "full sample" is not listed. `horizons` lists every horizon an estimand
  names, once: `label` exactly as the estimands' `horizon`, the tasks, and `definition`, when
  the measurement was taken relative to the start of the treatment. Both lists are empty when
  the paper reports the full sample at one point of measurement only.

Every unit carries `quote`: the verbatim sentence (10 to 40 words, from one page, no
paraphrase, no ellipsis) that establishes it, and its `page`. What the sentence must say
depends on the unit: for a task, what the participants did (the work, not who they were or
how many); for an arm, what this condition got or did without (the sentence that names its
treatment, never a sentence shared with another arm, never the sentence that introduces the
analysis); for an outcome, how it was measured; for an estimand, that this comparison is
made or reported; for a subgroup, who is in the group (the sentence, table note or caption
that defines it or says which results are for it); for a horizon, when the measurement was
taken. Two units never carry the same sentence unless the paper has only one sentence about
them.

Codes, exactly as written. Where a code list allows `other`, use it only when no code fits,
and put the paper's own term in the `_proposed` field beside it (`contrast_type_proposed` on
an estimand, `finding_type_proposed` and `measure_kind_proposed` on an outcome); `_proposed`
is null otherwise, and a code is never invented:
""" + codes + """

Before answering, go once more over every table and figure caption and every heading of the
results section: each outcome they name that is measured while the AI is in use — use of the
tool, satisfaction, trust, compliance, attrition when the paper reports it as an outcome —
needs its outcome and its estimands in the list.

The abstract is withheld; the list rests on what was done and found.
"""


def derive_findings(es):
    """A performance outcome's finding type follows from its measure kind (taxonomy.KIND_FINDING);
    the model's own answer is kept in finding_type_model when it differed. A kind on an outcome
    of another class is dropped."""
    for o in es.get("outcomes") or []:
        if o.get("outcome_class") != "performance":
            o["measure_kind"] = None
            continue
        f = T.KIND_FINDING.get(o.get("measure_kind"))
        if f and o.get("finding_type") != f:
            o["finding_type_model"], o["finding_type"] = o.get("finding_type"), f
    return es


PREFERRED_CONTRAST = ("ai_vs_no_ai", "pre_vs_post", "ai_vs_ai", "ai_variant", "dose", "vs_benchmark", "human_ai_vs_ai")


def derive_contrast(es):
    """An estimand's contrast type follows from what its reference arm is (checks.CONTRAST_FOR); the
    model's answer is kept in contrast_type_model when it differed. A row-own contrast (interaction,
    association) stands as the model said, and so does an estimand whose reference arm has no
    control type (17 Nov 2026: code, not prompt)."""
    ref = {a["arm_id"]: a.get("control_type") for a in es.get("arms") or [] if a.get("is_reference")}
    for e in es.get("estimands") or []:
        allowed = C.CONTRAST_FOR.get(ref.get(e.get("vs_arm_id")))
        ct = e.get("contrast_type")
        if not allowed or ct in ("interaction", "association") or ct in allowed:
            continue
        e["contrast_type_model"], e["contrast_type"] = ct, next(c for c in PREFERRED_CONTRAST if c in allowed)
    return es


def verify_estimands(es, pages, rpages):
    for key in ("tasks", "arms", "outcomes", "estimands", "subgroups", "horizons"):
        for o in es.get(key) or []:
            check_passage(o, pages, rpages)
            if key == "arms" and o.get("n_quote"):
                check_passage(o, pages, rpages, "n_quote", "n_page", "n_check")
    return es


def estimands_text(es, active=None):
    """The pass-a output as pass c reads it. With `active` (estimand ids), each estimand line is marked ► when this
    request answers it and · when another request does; without it the lines carry no mark."""
    out = ["## Tasks"]
    for t in es.get("tasks") or []:
        out.append(f"- {t['task_id']}: {t['name']} — {t['description']} (sample: {t['sample']})")
    out.append("## Arms")
    for a in es.get("arms") or []:
        out.append(f"- {a['arm_id']} (tasks {', '.join(a.get('task_ids') or [])}): {a['label']}; "
                   f"{'REFERENCE (' + str(a.get('control_type')) + '); ' if a.get('is_reference') else ''}got: {a['treatment']}; sample: {a['sample']}; n = {a.get('n')}")
    out.append("## Outcomes")
    for o in es.get("outcomes") or []:
        out.append(f"- {o['outcome_id']}: {o['measure']} [{o.get('unit')}], class = {o.get('outcome_class')}, better = {o.get('direction')}; {o['how_measured']}")
    out.append("## Estimands")
    for e in es.get("estimands") or []:
        mark = "" if active is None else ("► " if e["estimand_id"] in active else "· ")
        out.append(f"- {mark}{e['estimand_id']}: task {e['task_id']}, {e['arm_id']} vs {e['vs_arm_id']}, outcome {e['outcome_id']}, "
                   f"subgroup: {e['subgroup']}, horizon: {e.get('horizon')}, contrast: {e.get('contrast_type')}, exhibits: {', '.join(e.get('exhibits') or []) or '—'}. {e['statement']}")
    return "\n".join(out)


def tasks_arms_text(es):
    out = []
    for t in es.get("tasks") or []:
        out.append(f"- task {t['task_id']}: {t['name']} — {t['description']} (sample: {t['sample']})")
        for a in es.get("arms") or []:
            if t["task_id"] in (a.get("task_ids") or []):
                out.append(f"    - arm {a['arm_id']}: {a['label']}{' (the reference arm; control_type ' + str(a.get('control_type')) + ', given: copy it)' if a.get('is_reference') else ''}; got: {a['treatment']}; sample: {a['sample']}; n = {a.get('n')}")
    return "\n".join(out)


# ------------------------------------------------------------------ pass c: estimates

_NUM = {"type": ["number", "null"]}
_INT = {"type": ["integer", "null"]}
_STR = {"type": ["string", "null"]}
ESTIMATES_SCHEMA = {"type": "object", "properties": {
    "estimates": {"type": "array", "items": {"type": "object", "properties": {
        "estimate_id": {"type": "string"}, "estimand_id": {"type": "string"}, "role": {"type": "string"},
        "why_role": {"type": "string"},
        "source": {"type": "object", "properties": {"exhibit": {"type": "string"}, "panel": _STR, "column": _STR, "row": _STR,
                                                    "page": {"type": "integer"}}, "required": ["exhibit", "panel", "column", "row", "page"]},
        "specification": {"type": "string"},
        "n_ref": _INT, "mean_ref": _NUM, "sd_ref": _NUM, "n_treat": _INT, "mean_treat": _NUM, "sd_treat": _NUM, "n_obs": _INT,
        "effect_reported": _STR, "effect_value": _NUM, "effect_type": _STR, "effect_units": _STR,
        "se": _NUM, "ci_low": _NUM, "ci_high": _NUM, "p_value": _NUM, "p_reported": _STR, "statistic": _STR, "cluster_level": _STR,
        "estimand_type": {"type": "string"}, "effect_type_proposed": _STR, "cell_as_printed": _STR, "se_cell_as_printed": _STR,
        "sign_as_printed": _STR, "effect_scale": _STR, "regressor": _STR,
        "mean_ref_kind": _STR, "mean_ref_where": _STR, "mean_ref_quote": _STR, "mean_ref_page": _INT,
        "placement_quote": _STR, "placement_page": _INT,
        "quote": {"type": "string"}, "page": {"type": "integer"}, "text_quote": _STR, "text_page": _INT},
        "required": ["estimate_id", "estimand_id", "role", "why_role", "source", "specification", "n_ref", "mean_ref", "sd_ref",
                     "n_treat", "mean_treat", "sd_treat", "n_obs", "effect_reported", "effect_value", "effect_type", "effect_units",
                     "se", "ci_low", "ci_high", "p_value", "p_reported", "statistic", "cluster_level", "estimand_type", "effect_type_proposed",
                     "cell_as_printed", "se_cell_as_printed", "sign_as_printed", "effect_scale", "regressor", "mean_ref_kind", "mean_ref_where",
                     "mean_ref_quote", "mean_ref_page", "placement_quote", "placement_page", "quote", "page", "text_quote", "text_page"]}},
    "unmatched_estimands": {"type": "array", "items": {"type": "object", "properties": {
        "estimand_id": {"type": "string"}, "reason": {"type": "string"}, "why": {"type": "string"}}, "required": ["estimand_id", "reason", "why"]}},
    "orphan_numbers": {"type": "array", "items": {"type": "object", "properties": {
        "exhibit": {"type": "string"}, "where": {"type": "string"}, "seems_to_estimate": {"type": "string"}},
        "required": ["exhibit", "where", "seems_to_estimate"]}}},
    "required": ["estimates", "unmatched_estimands", "orphan_numbers"]}


def estimates_prompt():
    return """# Mapping estimands to estimates — pass c

You are given (1) the list of what one paper estimates — its tasks, arms, outcomes and
estimands, from pass a; (2) the paper's exhibits transcribed as printed — tables, figures and
the sentences that state numbers, from pass b; and (3) the paper's text, for one purpose only:
to decide which estimate the authors treat as the main one. Every number you return is copied
from (2) exactly as printed; nothing is computed, converted or rounded, and nothing is taken
from (3) but the two things named below: a reference arm's mean that no exhibit prints, and
the sentence that places a cell.

For each estimand, list every estimate the paper reports of it: one estimate per
specification — the raw difference and the regression with controls are two estimates; an
alternative estimator, a different sample restriction, a different standard-error treatment
or a different exhibit reporting the same quantity are each an estimate. Estimates of the
same task, arm, reference arm, outcome, subgroup and horizon belong to the same estimand,
whatever exhibit they come from.

Not an estimate, so nothing is listed for them: balance checks and baseline comparisons of
covariates, manipulation checks, covariate and constant coefficients, first stages, sample
descriptives that compare no arms on an outcome, and the AI's own performance unless the AI
alone is an arm. Per-arm levels printed without a test — a reference-arm mean and a
treatment-arm mean — are an estimate of their estimand with the effect fields null, never an
unmatched estimand.

One estimate, wherever it is reported: an estimate printed in an exhibit and stated again in
the text is ONE estimate — `source` names the exhibit, the numbers come from the exhibit, and
`text_quote` holds the sentence that states it (with `text_page`); a value the sentence adds
and the exhibit lacks (a p-value, a standard error) goes into the same estimate. Two
estimates of one estimand differ in their specification, never only in where they are
reported. An estimate the text alone reports has `source.exhibit` "text", `quote` the
sentence and `text_quote` null.

- `role`: `main` for the one estimate per estimand the authors lead with — the specification
  the results section, the introduction or the discussion states (usually the column of the
  main table the text quotes); `supporting` for another specification presented alongside it
  in the main text; `robustness` for a check (an appendix table, an alternative estimator, a
  sample restriction, a placebo). Exactly one `main` per estimand that has an estimate. When
  the text singles none out, the full-sample estimate in the first column of the main-text
  table that carries the paper's preferred controls is `main`, the other columns of that
  table are `supporting`, and appendix tables, other estimators and other samples are
  `robustness`. `why_role`: the sentence of the text that makes it the main one, or the
  reason in a few words.
- `source`: where the numbers sit — `exhibit` the table or figure id as printed, or "text";
  `panel`, `column` and `row` as printed (the column header, the row label), null where there
  is none; `page`.
- The numbers, each as printed: `n_ref`, `mean_ref`, `sd_ref` for the reference arm and
  `n_treat`, `mean_treat`, `sd_treat` for the treatment arm when the exhibit gives them, and
  `n_ref` and `n_treat` are filled only when the exhibit prints a count per arm.
  The reference arm's mean matters most where the effect is a difference in the outcome's own
  units (a mean difference, a regression coefficient, a difference-in-differences): without
  it the effect cannot be read as a relative change, so look for it in this order and say
  which you found in `mean_ref_kind`. (1) `outcome_mean`: the reference arm's mean of this
  outcome in the sample and period of the estimate — the "control mean" row of the same
  column or panel, the constant of a regression with no covariates, the control group's row
  of the descriptive table, or the sentence that states it. (2) `baseline`: the same variable
  measured before the treatment, for the reference arm or for everyone (a balance table, a
  pre-period mean) — only when (1) is printed nowhere. (3) `pooled`: a mean of the dependent
  variable over both arms together — only when neither (1) nor (2) is printed. Never a mean
  from another specification, another sample or another outcome; null, with `mean_ref_kind`
  null, when the paper prints none. `mean_ref_where`: "same" when the mean sits in the
  estimate's own exhibit, column or panel; else the exhibit, row and column it was copied
  from ("Table 1, row Minutes on task, column Control"), or "text" — and then `mean_ref_quote`
  holds the row or sentence it was copied from, with `mean_ref_page` (both null for "same").
  The mean is in the same units as `effect_value`: when the effect is in percentage points
  and the mean is printed as a proportion (or the reverse), copy both as printed and say so
  in `specification`. When the
  exhibit prints a column or row per arm (a mean, SD and n per condition), every estimate
  copied from it carries both arms' numbers, the reference arm's included: a control mean
  the table prints and the estimate leaves null is a transcription error, not a missing
  value. A standardized effect (Cohen's d, Hedges' g, a coefficient in SD units) printed
  beside a raw difference or a regression coefficient is a second estimate of the same
  estimand with `effect_type` standardized_difference and `effect_units` SDs, so that the
  pooled analysis has it;
  `n_obs` the observations behind the estimate, from the Observations row of the same column,
  when they differ from people (tasks × participants); `effect_reported` the effect exactly as
  printed (stars included) and `effect_value` as a number; `effect_type` (codes below; a raw
  difference of means is mean_difference; `other` only with the paper's own term in
  `effect_type_proposed`, null otherwise) and `effect_units` (minutes, SDs,
  percent, log points, percentage points), never null when there is an effect; `se`, `ci_low`, `ci_high`, `p_value`, and
  `p_reported` for what is printed when it is an inequality or stars ("<0.01", "***");
  `statistic` the test statistic as printed ("t = 3.2"); `cluster_level` what the standard
  errors are clustered on when the notes say. A value the exhibit does not print is null —
  never derived.
- `specification`: what this estimate's specification is (controls, estimator, sample,
  weighting), in a few words.
- `quote`: the table row or the sentence the numbers are copied from, as printed, with its
  `page`.
- `cell_as_printed`: the cell the effect was copied from, character for character ("−0.75***",
  "0.12 (0.05)"), and `se_cell_as_printed` the cell or bracket the standard error came from;
  both null for an estimate the text alone reports.
- `estimand_type`: itt when the estimate compares the arms as assigned (the default for a
  randomised comparison), tot when it is scaled to compliers or to actual use (an IV, a LATE),
  per_protocol when non-compliers are dropped, not_applicable when the contrast is not a
  treatment effect (an association, a benchmark).
- `sign_as_printed`: effect_of_ai when the printed coefficient is the effect of having the
  AI, effect_of_removal when the paper's coefficient is the effect of losing it (a ban, an
  outage, an indicator for the period without the tool); null when the comparison is not with
  a no-AI arm. The sign is never changed here.
- `effect_scale`: what the effect is measured in, one code, never null when there is an
  effect. `outcome_units`: the outcome's own units (minutes, a count, points of its scale; a
  coefficient on a 0/1 outcome in a linear model is in units of the proportion).
  `percentage_points`: a difference between two percentages or shares, printed in points.
  `percent`: a relative change in percent of the reference level. `log_points`: a difference
  in the log of the outcome — the dependent variable is ln(y), ln(1 + y) or the inverse
  hyperbolic sine; say which in `specification`. `sd_units`: in standard deviations of the
  outcome (a standardised outcome, Cohen's d, Hedges' g). `logit_or_probit`: the coefficient
  of a logit, probit or other index model, not converted to a probability. `ratio`: a ratio
  whose null is one, with its name in `effect_type_proposed` when the codes have none (odds
  ratio, hazard ratio, incidence rate ratio, risk ratio, ratio of means) — copied as printed:
  0.94 stays 0.94, never its distance from one, never with a changed sign. `other`: none of
  these, with the paper's term in `effect_units`. The table's note, the dependent variable's
  name and the text say which: a column headed "log(time)" is log_points whatever the row.
- `regressor`: what the effect is the coefficient or the difference of. `assignment`: the
  two arms compared, or an indicator for being assigned to or in the treatment arm (also
  treated × post in a difference-in-differences). `use_intensity`: a count or continuous
  measure of use or exposure (prompts sent, share of tasks done with the tool, hours of
  access), so that the coefficient is per unit of it. `interaction`: a product of the
  treatment with a characteristic. `other`. An estimate whose regressor is not `assignment`
  is never `main` when its estimand also has one that is.
- `placement_quote`: the words on the page that say what the cell is an estimate of, where
  its row and column labels alone do not: the panel title, the column group heading, the
  table's caption or its note ("Columns 1–3 restrict the sample to accounts without an
  organisational affiliation"), or the sentence of the text that says which sample, subgroup,
  period or arm the exhibit, panel or column is for; with `placement_page`. Give it for every
  estimate of an estimand whose subgroup is not the full sample or whose horizon is not null,
  verbatim, from one page; null when the row and column labels in `source` already name the
  subgroup, the horizon and the arm.

Then `unmatched_estimands`: estimands for which the exhibits hold no number, each with `why`
and a `reason` code — figure_no_numbers (a figure that prints no number for it; a bar without
a printed label is not a number), online_appendix (the paper points to material that is not
in the text), text_without_number (the comparison is described but no number is printed),
not_estimated (the comparison is named but never estimated), transcription_gap (the exhibit
should hold it and the transcription lacks it), other; and
`orphan_numbers`: effect estimates in the exhibits that belong to no listed estimand
(exhibit, row and column, what they seem to estimate) — they show where the list of
estimands is incomplete. Treatment-effect rows of a table are never left orphaned silently.

Codes for `effect_type`: """ + T.help_text("effect_type", "result") + "\n\nCodes for `estimand_type`: " + T.help_text("estimand_type", "result") + "\n"


def row_quote(ex, e):
    """The transcribed table row an estimate cites, in the form the model quotes a row ("label | cell | cell |"), with its
    page; None when the source is not a row of a transcribed table. For an estimate whose quote is the row's label alone
    (one paper of the trial of 30 Nov 2026 gave "Treat×Post" for 38 of its 41 estimates, so that no number stood in any
    quote): the row is the passage the numbers were copied from, and pass b has looked up every cell of it on its page."""
    src = e.get("source")
    w = PC.resolve_source(ex, src, value=e.get("cell_as_printed") or e.get("effect_reported"))
    if w.get("kind") != "tables" or w.get("row_i") is None or w.get("panel_i") is None:
        return None
    t = w["table"]
    row = ((t.get("panels") or [])[w["panel_i"]].get("rows") or [])[w["row_i"]]
    cells = [str(c) for c in row if c is not None]
    if not any(ch.isdigit() for c in cells[1:] for ch in c):
        return None
    return " | ".join(cells) + " |", (src.get("page") if isinstance(src, dict) else None) or t.get("page")


def verify_estimates(em, pages, rpages, ex=None):
    for e in em.get("estimates") or []:
        q = e.get("quote") or ""
        if ex and q and not any(ch.isdigit() for ch in q) and any(ch.isdigit() for ch in str(e.get("cell_as_printed") or "")):
            rq = row_quote(ex, e)
            if rq:
                e["model_quote"], e["quote"], e["quote_from"] = q, rq[0], "row"
                if rq[1]:
                    e["page"] = rq[1]
        check_passage(e, pages, rpages)
        if e.get("text_quote"):
            check_passage(e, pages, rpages, "text_quote", "text_page", "text_check")
        if e.get("placement_quote"):                                  # what places the cell under its subgroup, horizon or arm
            check_passage(e, pages, rpages, "placement_quote", "placement_page", "placement_check")
        if e.get("mean_ref_quote"):                                   # a reference mean copied from another exhibit or the text
            check_passage(e, pages, rpages, "mean_ref_quote", "mean_ref_page", "mean_ref_check")
    return em


def verify_parts(rec, quotes, pages, rpages):
    """A row quote made of parts — an exhibit's numbers and the sentence that states them — is
    found when each part is: its quote record then says `fragments`."""
    by_path = {q["path"]: q for q in quotes}
    for i, t in enumerate(rec.get("tasks") or []):
        for j, r in enumerate(t.get("results") or []):
            parts = r.get("_quote_parts") or []
            if len(parts) < 2:
                continue
            ok = all(check_passage({"q": q, "p": pg}, pages, rpages, "q", "p")["check"] in FOUND for q, pg in parts if q)
            combined = " | ".join(q for q, _ in parts if q)
            for grp, (qk, pk) in S.QUOTE_GROUPS.items():
                if r.get(qk) is None:
                    continue
                r[qk] = combined                                   # the generic check may have snapped it to one part
                r.pop("model_" + qk, None)
                q = by_path.get(f"tasks[{i}].results[{j}].{grp}")
                if q:
                    q["quote"] = combined
                    if ok:
                        q["check"] = "fragments"
                        q.pop("model_quote", None)


# ------------------------------------------------------------------ pass d: design

def design_schema():
    arms = S._object(S.model_fields("arm"), conf_groups=S.groups("arm"))
    tasks = S._object(S.model_fields("task"), extra={"arms": {"type": "array", "items": arms}}, conf_groups=S.groups("task"))
    study = S._object(S.model_fields("study"), conf_groups=S.groups("study"))
    return {"type": "object", "properties": {"study": study, "tasks": {"type": "array", "items": tasks}}, "required": ["study", "tasks"]}


DESIGN_SCHEMA = design_schema()
DESIGN_ANSWER = """
## How to answer

The tasks and arms are listed in the user message with their ids: fill the study variables,
then for each listed task (in that order, `task_id` as given) its task variables and for each
of its listed arms (in that order, `arm_id` as given) its arm variables. Add no task or arm,
drop none. The result rows are filled by another pass: no numbers here beyond what a variable
asks for.

- A field with its own quote is an object `{"value": ..., "quote": "...", "page": n}`; a
  field marked open adds `"proposed"`: the paper's own term and a few words on what it means
  when `value` is `other`, null otherwise. Every other field is a plain value (or null).
- `confidence` rates each group (`design` on the study; `task`, `complexity` on a task; `arm`
  on an arm) as high, medium or low with a short note, as the codebook's Confidence section
  says.
- A category field takes one of the codes listed in the codebook, exactly as written, or
  `other` where the field is open. A value the paper does not give is null with an empty
  quote, never a guess and never a placeholder word ("not stated", "unclear", "n/a") written
  into a field; every quote is verbatim, from one page.
- Each quote supports its own field: it is the passage a reader needs to agree with that
  value, not one that merely mentions the arm or the tool. For a category it holds what
  decides the code: for `ai_role`, the division of labour — for open-ended assistance, that
  the participants were free to use a general assistant (access, and encouragement or
  freedom to use it, in the paper's words); for any other role, what the AI produced and what
  the person did with it, not only the tool's name; for `ai_model`, the model's name; for
  `control_type`, what the reference arm had instead of the AI; for `task_label`, what the
  participants did; for `sample_expertise`, their training or experience. Two fields share a
  quote only when one sentence decides both; otherwise each takes its own.
- The reference arm's `control_type` is given in the user message: copy it.
"""


def design_prompt():
    head = S.HEAD.replace("and you fill its record: the study variables, the tasks the\nparticipants performed, the arms of each task (the reference arm included) and one result\nrow per arm, outcome measure, subgroup and horizon.",
                          "and you fill the study, task and arm variables of its record — pass d of a split extraction;\nthe result rows are mapped from the paper's exhibits in another pass.")
    return head + S.codebook_text("design") + DESIGN_ANSWER


# ------------------------------------------------------------------ the prompt version

INPUTS_VERSION = "2"        # the user-message formatters (estimands_text, exhibits_text, tasks_arms_text): bumped when their content changes


def split_hash():
    """The version of passes b, a and c (the design pass has its own: a codebook change re-runs it alone)."""
    blob = json.dumps([EXHIBITS_PROMPT, EXHIBITS_SCHEMA, estimands_prompt(), ESTIMANDS_SCHEMA, estimates_prompt(), ESTIMATES_SCHEMA, MODEL, INPUTS_VERSION], sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:10]


def design_hash():
    return hashlib.sha256(json.dumps([design_prompt(), DESIGN_SCHEMA, MODEL, T.schema_hash(), INPUTS_VERSION], sort_keys=True).encode()).hexdigest()[:10]


# ------------------------------------------------------------------ assembly

ALIASES = {"outcome_class": {"behavior": "behaviour", "behavioral": "behaviour", "behavioural": "behaviour", "labor market": "labour_market", "labour market": "labour_market"},
           "effect_type": {"difference": "mean_difference", "mean difference": "mean_difference", "difference in means": "mean_difference",
                           "raw difference": "mean_difference", "coefficient": "regression_coefficient", "ols coefficient": "regression_coefficient",
                           "did": "difference_in_differences", "diff-in-diff": "difference_in_differences", "percent": "percent_change",
                           "percentage change": "percent_change", "odds ratio": "ratio", "risk ratio": "ratio", "cohen's d": "standardized_difference",
                           "hedges' g": "standardized_difference", "standardized mean difference": "standardized_difference"}}
OTHER_RE = re.compile(r"^\s*other\s*[\(:\-—]\s*(.+?)\s*\)?\s*$", re.I)


def normalise_code(level, name, value, proposed=None):
    """A category value the way the taxonomy spells it: "other (rank-biserial correlation)" -> other with the term
    in proposed; a plain synonym ("difference") -> its code; anything else as given (checks.categories flags it)."""
    v = T.field(name, level)
    if not isinstance(value, str) or not v.get("options"):
        return value, proposed
    codes = {o["code"] for o in v["options"]}
    if value in codes:
        return value, proposed
    m = OTHER_RE.match(value)
    if m and "other" in codes:
        return "other", proposed or m.group(1)
    alias = ALIASES.get(name, {}).get(value.strip().lower().replace("_", " "))
    if alias in codes:
        return alias, proposed
    low = value.strip().lower().replace(" ", "_")
    return (low if low in codes else value), proposed


def cell(level, name, value, quote=None, page=None, proposed=None):
    """A cell in the record's shape: wrapped with its quote (and proposed term) where the
    taxonomy says so, plain otherwise; category values normalised (normalise_code)."""
    v = T.field(name, level)
    value, proposed = normalise_code(level, name, value, proposed)
    if not S.wrapped(v):
        return value
    d = {"value": value}
    if v["ev"] == "value" and not v["qg"]:
        d["quote"], d["page"] = quote or "", int(page or 0)
    if v["open"]:
        d["proposed"] = proposed
    return d


def _blank(level):
    return {v["field"]: ({"value": None, "quote": "", "page": 0} if S.wrapped(v) and v["ev"] == "value" and not v["qg"] else
                         {"value": None, "proposed": None} if S.wrapped(v) else None) for v in S.model_fields(level)}


def _source(src):
    src = src or {}
    parts = [src.get("exhibit"), f"panel {src['panel']}" if src.get("panel") else None,
             f"col {src['column']}" if src.get("column") else None, f"row {src['row']}" if src.get("row") else None]
    return ", ".join(p for p in parts if p) or None


def canon_ids(es, em, de):
    """The ids the codebook uses, whatever the model wrote: tasks T1, T2 … in order; arms C for
    the reference arm (C2, C3 … for a second and third reference arm), then T1, T2 … in order;
    applied to the estimands, the estimates and the design pass alike."""
    tmap = {t["task_id"]: f"T{i}" for i, t in enumerate(es.get("tasks") or [], 1)}
    arms = es.get("arms") or []
    amap, n, k = {}, 0, 0
    for a in arms:
        if a.get("is_reference"):
            k += 1
            amap[a["arm_id"]] = "C" if k == 1 else f"C{k}"
        else:
            n += 1
            amap[a["arm_id"]] = f"T{n}"
    for t in es.get("tasks") or []:
        t["task_id"] = tmap.get(t["task_id"], t["task_id"])
    for a in arms:
        a["arm_id"] = amap.get(a["arm_id"], a["arm_id"])
        a["task_ids"] = [tmap.get(x, x) for x in a.get("task_ids") or []]
    for e in es.get("estimands") or []:
        e["task_id"] = tmap.get(e["task_id"], e["task_id"])
        e["arm_id"], e["vs_arm_id"] = amap.get(e["arm_id"], e["arm_id"]), amap.get(e["vs_arm_id"], e["vs_arm_id"])
    for t in de.get("tasks") or []:
        t["task_id"] = tmap.get(t.get("task_id"), t.get("task_id"))
        for a in t.get("arms") or []:
            a["arm_id"] = amap.get(a.get("arm_id"), a.get("arm_id"))
    return es, em, de


_EST_NUMS = ("n_ref", "mean_ref", "sd_ref", "n_treat", "mean_treat", "sd_treat", "n_obs", "effect_value", "se", "ci_low", "ci_high", "p_value")


def figure_quote(ex, src, est):
    """For an estimate read off a figure: the figure's printed numbers that carry the estimate's
    values, as one quote (at most six entries), so the numbers can be checked against the page
    the way a table row is."""
    want = ((src or {}).get("exhibit") or "").strip().lower()
    for fg in ex.get("figures") or []:
        if (fg.get("id") or "").strip().lower() != want or not fg.get("numbers"):
            continue
        row = ((src or {}).get("row") or "").strip().lower()           # the figure's series or annotation the estimate names
        rend = set()
        for k in _EST_NUMS:
            v = est.get(k)
            if v is not None:
                try:
                    rend |= {r for r in C._renderings(v) if len(r) >= 2 and r not in ("0", "00")}
                except Exception:
                    rend.add(str(v))
        by_row = [n for n in fg["numbers"] if row and row in str(n.get("label") or "").lower()]
        by_val = [n for n in fg["numbers"] if n not in by_row and any(r in str(n.get("value") or "") for r in rend)]
        picked, out = [], f"{fg['id']}:"
        for n in (by_row + by_val) or fg["numbers"]:               # the series first, then the entries that print its values,
            entry = f" {n.get('label')}: {n.get('value')};"       # as many as the page check takes (twelve numbers)
            if len(C.NUM_TOKEN.findall(out + entry)) > 12:
                break
            picked.append(n); out += entry
        return out.rstrip(";"), fg.get("page")
    return None, None


def derive_roles(em):
    """An estimand's only estimate is the one the authors lead with: role main, the model's answer kept as role_model (idempotent)."""
    by = {}
    for e in em.get("estimates") or []:
        by.setdefault(e.get("estimand_id"), []).append(e)
    n = 0
    for eid, ests in by.items():
        if len(ests) == 1 and ests[0].get("role") in ("supporting", "robustness"):
            e = ests[0]
            e.setdefault("role_model", e["role"]); e["role"] = "main"; n += 1
    return n


# pass c's effect_scale, written as the record's effect units where the code names the scale outright
SCALE_UNITS = {"log_points": "log points", "sd_units": "SDs", "logit_or_probit": "log odds", "percentage_points": "percentage points", "percent": "percent"}


def assemble(es, em, de, ex=None):
    """The usual record from the passes: the study from d; each task of a with its fields from
    d and its arms (a's label, reference flag, control type, n and what it got over d's sample
    and AI fields); per estimate of c a treatment row, and per estimand's main estimate a
    reference row with the reference arm's printed statistics."""
    outs = {o["outcome_id"]: o for o in es.get("outcomes") or []}
    by_est = {e["estimand_id"]: e for e in es.get("estimands") or []}
    ref_type = {a["arm_id"]: a.get("control_type") for a in es.get("arms") or [] if a.get("is_reference")}
    fig_ids = {(fg.get("id") or "").strip().lower() for fg in (ex or {}).get("figures") or []}
    d_tasks = {t.get("task_id"): t for t in de.get("tasks") or []}
    rec = {"study": de.get("study") or _blank("study"), "tasks": []}
    for ta in es.get("tasks") or []:
        tid = ta["task_id"]
        td = d_tasks.get(tid) or _blank("task")
        t = {k: v for k, v in td.items() if k != "arms"}
        t["task_id"] = tid
        if not t.get("task_name"):
            t["task_name"] = ta.get("name")
        used = {e.get("outcome_id") for e in es.get("estimands") or [] if e.get("task_id") == tid}
        t["outcomes"] = [{"outcome_id": o["outcome_id"], "outcome_name": o.get("measure"), "how_measured": o.get("how_measured"),
                          "outcome_unit": o.get("unit"), "outcome_direction": o.get("direction"), "outcome_type": o.get("outcome_class"),
                          "outcome_finding": o.get("finding_type"), "outcome_measure_kind": o.get("measure_kind"),
                          "outcome_measured_on": o.get("measured_on")}
                         for o in es.get("outcomes") or [] if o["outcome_id"] in used]
        d_arms = {a.get("arm_id"): a for a in (td.get("arms") or [])}
        t["arms"] = []
        for aa in es.get("arms") or []:
            if tid not in (aa.get("task_ids") or []):
                continue
            a = dict(d_arms.get(aa["arm_id"]) or _blank("arm"))
            a["arm_id"], a["arm_label"], a["is_baseline"] = aa["arm_id"], aa.get("label"), bool(aa.get("is_reference"))
            a["control_type"] = cell("arm", "control_type", aa.get("control_type") if aa.get("is_reference") else None, aa.get("quote"), aa.get("page"))
            a["n_arm"] = cell("arm", "n_arm", aa.get("n"), aa.get("n_quote") or aa.get("quote"), aa.get("n_page") or aa.get("page"))
            a["arm_description"] = cell("arm", "arm_description", aa.get("treatment"), aa.get("quote"), aa.get("page"))
            if not (a.get("sample_population") or {}).get("value"):
                a["sample_population"] = cell("arm", "sample_population", aa.get("sample"), aa.get("quote"), aa.get("page"))
            a.setdefault("confidence", {"arm": {"level": "medium", "notes": "from the estimand pass"}})
            t["arms"].append(a)
        arm_quote = {a["arm_id"]: (a.get("quote"), a.get("page")) for a in es.get("arms") or []}
        t["results"] = []
        ref_done = set()
        for est in em.get("estimates") or []:
            e = by_est.get(est.get("estimand_id"))
            if not e or e.get("task_id") != tid:
                continue
            o = outs.get(e.get("outcome_id")) or {}
            role = est.get("role") if est.get("role") in ROLES else "supporting"
            base = {"measure": o.get("measure"), "measure_unit": o.get("unit"), "outcome_class": o.get("outcome_class"),
                    "finding_type": cell("result", "finding_type", o.get("finding_type"), proposed=o.get("finding_type_proposed")),
                    "measure_kind": cell("result", "measure_kind", o.get("measure_kind"), proposed=o.get("measure_kind_proposed")),
                    "direction": o.get("direction"),
                    "subgroup": e.get("subgroup") or "full sample", "horizon": e.get("horizon"), "measured_on": o.get("measured_on"),
                    "statistic": None, "cluster_level": est.get("cluster_level"), "estimated": False, "source": _source(est.get("source")),
                    "outcome": e.get("outcome_id"), "estimate": est.get("estimate_id"), "estimand_id": e["estimand_id"], "confidence": {"results": {"level": "medium", "notes": f"{role}; mapped from {(est.get('source') or {}).get('exhibit')}"}}}
            key = (e.get("vs_arm_id"), e.get("outcome_id"), e.get("subgroup"), e.get("horizon"))
            ref_kind, ref_where = est.get("mean_ref_kind"), est.get("mean_ref_where")
            ref_mean = None if ref_kind == "pooled" else est.get("mean_ref")      # a mean over both arms is no reference arm's mean
            has_ref = ref_mean is not None or any(est.get(k) is not None for k in ("n_ref", "sd_ref"))
            fq, fpg = figure_quote(ex or {}, est.get("source"), est)   # a figure's numbers as the quote of what was read off it
            exq, expg = (fq, fpg or est.get("page")) if fq else (est.get("quote"), est.get("page"))
            parts = [(exq, expg)] + group_quotes(ex or {}, est) + ([(est["text_quote"], est.get("text_page"))] if est.get("text_quote") else [])
            est = dict(est, quote=" | ".join(q for q, _ in parts if q), page=expg, _parts=parts)
            if key not in ref_done and (role == "main" or has_ref):
                ref_done.add(key)
                q, pg = (est.get("quote"), est.get("page")) if has_ref else arm_quote.get(e.get("vs_arm_id"), (None, None))
                ref_note = "reference arm" + ("" if has_ref else "; no reference statistics printed")
                if ref_mean is not None and ref_where and ref_where != "same":      # the mean copied from another exhibit or the text
                    ref_note += f"; mean from {ref_where}"
                    if est.get("mean_ref_quote"):
                        q, pg = est["mean_ref_quote"], est.get("mean_ref_page")
                if ref_mean is not None and ref_kind == "baseline":
                    ref_note += "; the mean is the outcome measured before the treatment"
                ref = dict(base)
                ref.update({"arm": e.get("vs_arm_id"), "vs_arm": None, "contrast_type": cell("result", "contrast_type", None),
                            "estimand_type": None, "n": est.get("n_ref"), "n_obs": None, "mean": ref_mean, "sd": est.get("sd_ref"),
                            "effect_reported": None, "effect_value": None, "effect_type": cell("result", "effect_type", None), "effect_units": None,
                            "se": None, "ci_low": None, "ci_high": None, "p_value": None, "p_reported": None, "is_main": role == "main",
                            "result_notes": ref_note,
                            "stats_quote": q, "stats_page": pg, "effect_quote": None, "effect_page": None, "estimate_id": est.get("estimate_id"), "role": "reference",
                            "_quote_parts": ([(q, pg)] if ref_mean is not None and ref_where and ref_where != "same" and est.get("mean_ref_quote")
                                             else est.get("_parts") if has_ref else [])})
                t["results"].append(ref)
            p_value, p_reported = est.get("p_value"), est.get("p_reported")
            if p_reported and re.search(r"[<>≤≥*]", str(p_reported)):            # printed as an inequality or stars: no number
                p_value = None
            ct = e.get("contrast_type")
            etype = est.get("estimand_type") or e.get("estimand_type") or ("itt" if ct in ("ai_vs_no_ai", "pre_vs_post", "ai_vs_ai", "ai_variant", "dose")
                                                                           else "not_applicable" if ct in ("association", "vs_benchmark") else None)
            ev, lo, hi = est.get("effect_value"), est.get("ci_low"), est.get("ci_high")
            notes = f"{role}: {est.get('specification') or ''}".strip() + (f" — {est['why_role']}" if role == "main" and est.get("why_role") else "")
            if est.get("regressor") in ("use_intensity", "interaction", "other"):     # not the contrast of the two arms: no percent change downstream
                notes += f" — regressor: {est['regressor'].replace('_', ' ')}"
            # the effect's scale as its units, so that the release says in one place what a difference is measured in
            units = SCALE_UNITS.get(est.get("effect_scale")) or est.get("effect_units") or (o.get("unit") if est.get("effect_scale") == "outcome_units" else None)
            reversed_sign = ref_type.get(e.get("vs_arm_id")) == "no_ai_after" and est.get("sign_as_printed") == "effect_of_removal"
            se = est.get("se")
            if reversed_sign:                                   # the paper reports the effect of losing the AI: the row carries the effect of having it
                is_ratio = est.get("effect_scale") == "ratio" or bool(re.search(r"\bratio\b|\brelative risk\b", f"{est.get('effect_type') or ''} {est.get('effect_type_proposed') or ''}", re.I))
                is_pct = est.get("effect_type") == "percent_change" or est.get("effect_scale") == "percent"
                if is_pct and isinstance(ev, (int, float)) and ev > -100:    # a percent change the other way round: −20% on removal is +25% with the AI
                    turn = lambda v: -100 * v / (100 + v) if isinstance(v, (int, float)) and v > -100 else None
                    se = se * 100 ** 2 / (100 + ev) ** 2 if isinstance(se, (int, float)) else se
                    ev, lo, hi = turn(ev), turn(hi), turn(lo)
                    notes += " — sign reversed: the paper reports the effect of removal (a percent change: turned round on the ratio)"
                elif is_ratio and isinstance(ev, (int, float)) and ev > 0:   # a ratio is turned round by its reciprocal, not its negative (30 Nov 2026)
                    printed = ev
                    ev = 1 / printed
                    lo, hi = (1 / hi if isinstance(hi, (int, float)) and hi > 0 else None), (1 / lo if isinstance(lo, (int, float)) and lo > 0 else None)
                    se = se / printed ** 2 if isinstance(se, (int, float)) else se
                    notes += " — sign reversed: the paper reports the effect of removal (a ratio: its reciprocal)"
                else:
                    ev = -ev if ev is not None else None
                    lo, hi = (-hi if hi is not None else None), (-lo if lo is not None else None)
                    notes += " — sign reversed: the paper reports the effect of removal"
            corrected = False
            if not reversed_sign and est.get("effect_type") == "percent_change" and ev is not None \
                    and isinstance(est.get("mean_treat"), (int, float)) and isinstance(est.get("mean_ref"), (int, float)) and est["mean_ref"] != 0:
                implied = (est["mean_treat"] - est["mean_ref"]) / abs(est["mean_ref"]) * 100     # the two arms' means decide the sign (18 Nov 2026)
                tol = max(2.0, 0.25 * abs(implied))
                if abs(abs(implied) - abs(ev)) <= tol and implied * ev < 0 and abs(ev) > tol / 2:
                    ev = -ev
                    lo, hi = (-hi if hi is not None else None), (-lo if lo is not None else None)
                    notes += f" — sign corrected: printed {est['effect_value']:+g}, the means go from {est['mean_ref']:g} to {est['mean_treat']:g} ({implied:+.1f}%)"
                    corrected = True
            estimated = reversed_sign or corrected or ((est.get("source") or {}).get("exhibit") or "").strip().lower() in fig_ids
            row = dict(base)
            row.update({"arm": e.get("arm_id"), "vs_arm": e.get("vs_arm_id"), "contrast_type": cell("result", "contrast_type", ct, proposed=e.get("contrast_type_proposed")),
                        "estimand_type": etype, "n": est.get("n_treat"), "n_obs": est.get("n_obs"), "mean": est.get("mean_treat"),
                        "sd": est.get("sd_treat"), "effect_reported": est.get("effect_reported"), "effect_value": ev,
                        "effect_type": cell("result", "effect_type", est.get("effect_type"), proposed=est.get("effect_type_proposed")), "effect_units": units,
                        "se": se, "ci_low": lo, "ci_high": hi, "p_value": p_value,
                        "p_reported": p_reported, "is_main": role == "main", "estimated": estimated,
                        "_cell_as_printed": est.get("cell_as_printed"), "_se_cell_as_printed": est.get("se_cell_as_printed"),
                        "_placement_quote": est.get("placement_quote"), "_placement_page": est.get("placement_page"),
                        "result_notes": notes,
                        "stats_quote": est.get("quote"), "stats_page": est.get("page"), "effect_quote": est.get("quote"), "effect_page": est.get("page"),
                        "estimate_id": est.get("estimate_id"), "role": role, "_quote_parts": est.get("_parts")})
            t["results"].append(row)
        t.setdefault("confidence", {"task": {"level": "medium", "notes": "from the estimand pass"}, "complexity": {"level": "low", "notes": "not scored"}})
        rec["tasks"].append(t)
    return rec


# ------------------------------------------------------------------ the review document

def _ok(o):
    return "✓" if (o or {}).get("check") in FOUND else "✗"


def _v(c):
    if isinstance(c, dict) and "value" in c:
        q = f" (p. {c.get('page')} {'✓' if c.get('_check') in FOUND else '✗'})" if c.get("quote") else ""
        p = f" [proposed: {c['proposed']}]" if c.get("proposed") else ""
        return f"{json.dumps(c['value'], ensure_ascii=False)}{p}{q}"
    return json.dumps(c, ensure_ascii=False)


def _md_cell(x):
    return str(x if x is not None else "").replace("|", "\\|").replace("\n", " ")


def _table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(_md_cell(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def review_md(rid, title, ex, es, em, de, rec, quotes, issues, meta):
    out = [f"# Split extraction, a trial — {title} ({rid})\n",
           f"Four passes run {meta['at']} with {meta['model']}, prompt version {meta['hash']}; "
           f"{meta['usage'].get('input_tokens', 0):,} input and {meta['usage'].get('output_tokens', 0) + meta['usage'].get('thinking_tokens', 0):,} output tokens, "
           f"about ${meta['cost']:.2f}. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.\n"]
    out.append("## a. What the paper estimates\n")
    out.append("### Tasks\n")
    out.append(_table(["id", "name", "description", "sample", "quote"],
                      [[t["task_id"], t["name"], t["description"], t["sample"], f"p. {t['page']} {_ok(t)} “{t['quote']}”"] for t in es["tasks"]]))
    out.append("\n### Arms\n")
    out.append(_table(["id", "tasks", "reference", "control type", "label", "got", "sample", "n", "n printed in", "quote"],
                      [[a["arm_id"], ", ".join(a.get("task_ids") or []), "yes" if a.get("is_reference") else "", a.get("control_type") or "",
                        a["label"], a["treatment"], a["sample"], a.get("n"),
                        f"p. {a.get('n_page')} {'✓' if a.get('n_check') in FOUND else '✗'} “{a['n_quote']}”" if a.get("n_quote") else "",
                        f"p. {a['page']} {_ok(a)} “{a['quote']}”"] for a in es["arms"]]))
    out.append("\n### Outcomes\n")
    out.append(_table(["id", "measure", "unit", "better", "class", "kind", "finding type", "measured on", "how measured", "quote"],
                      [[o["outcome_id"], o["measure"], o.get("unit"), o.get("direction"), o.get("outcome_class"), o.get("measure_kind") or "",
                        (o.get("finding_type") or "") + (f" (from the kind; the model said {o['finding_type_model']})" if o.get("finding_type_model") else ""),
                        o.get("measured_on"), o["how_measured"], f"p. {o['page']} {_ok(o)} “{o['quote']}”"] for o in es["outcomes"]]))
    out.append("\n### Estimands\n")
    out.append(_table(["id", "task", "arm vs ref", "outcome", "subgroup", "horizon", "contrast", "estimand type", "exhibits", "statement", "quote"],
                      [[e["estimand_id"], e["task_id"], f"{e['arm_id']} vs {e['vs_arm_id']}", e["outcome_id"], e["subgroup"], e.get("horizon") or "",
                        e.get("contrast_type"), e.get("estimand_type"), ", ".join(e.get("exhibits") or []), e["statement"],
                        f"p. {e['page']} {_ok(e)} “{e['quote']}”"] for e in es["estimands"]]))
    out.append("\n## b. The exhibits as printed\n")
    for tb in ex.get("tables") or []:
        out.append(f"### {tb['id']} (p. {tb['page']}) — {tb['caption']}\n\nCells found on the page: {tb.get('cells_found')}/{tb.get('cells_checked')} ({tb.get('check')}).\n")
        for p in tb.get("panels") or []:
            out.append((f"**Panel {p['panel']}**\n\n" if p.get("panel") else "") + (p.get("markdown") or "") + "\n")
        if tb.get("notes"):
            out.append(f"*Notes:* {tb['notes']}\n")
    for fg in ex.get("figures") or []:
        out.append(f"### {fg['id']} (p. {fg['page']}) — {fg['caption']}\n\n{fg.get('note')}\n")
        if fg.get("numbers"):
            out.append(_table(["label", "value"], [[n.get("label"), n.get("value")] for n in fg["numbers"]])
                       + f"\n\nNumbers found on the page: {fg.get('numbers_found')}/{fg.get('numbers_checked')}.\n")
    out.append("### Numbers stated in the text\n")
    out.append("\n".join(f"- p. {tn['page']} {_ok(tn)} “{tn['quote']}” — {tn['about']}" for tn in ex.get("text_numbers") or []) + "\n")
    out.append("## c. The estimates mapped to the estimands\n")
    by_est = {}
    for est in em.get("estimates") or []:
        by_est.setdefault(est.get("estimand_id"), []).append(est)
    for e in es["estimands"]:
        ests = by_est.get(e["estimand_id"]) or []
        out.append(f"### {e['estimand_id']} — {e['statement']}\n")
        if not ests:
            out.append("*No estimate mapped.*\n")
            continue
        out.append(_table(["id", "role", "source", "specification", "n ref", "mean ref", "sd ref", "n treat", "mean treat", "sd treat", "n obs",
                           "effect (as printed)", "value", "type", "units", "se", "ci", "p", "p printed", "statistic", "clustered on", "quote", "stated in the text"],
                          [[x["estimate_id"], x.get("role"), _source(x.get("source")), x.get("specification"), x.get("n_ref"), x.get("mean_ref"), x.get("sd_ref"),
                            x.get("n_treat"), x.get("mean_treat"), x.get("sd_treat"), x.get("n_obs"), x.get("effect_reported"), x.get("effect_value"),
                            x.get("effect_type"), x.get("effect_units"), x.get("se"),
                            f"[{x.get('ci_low')}, {x.get('ci_high')}]" if x.get("ci_low") is not None or x.get("ci_high") is not None else "",
                            x.get("p_value"), x.get("p_reported"), x.get("statistic"), x.get("cluster_level"),
                            f"p. {x.get('page')} {_ok(x)} “{x.get('quote')}”",
                            f"p. {x.get('text_page')} {'✓' if x.get('text_check') in FOUND else '✗'} “{x['text_quote']}”" if x.get("text_quote") else ""] for x in ests]) + "\n")
        mains = [x for x in ests if x.get("role") == "main"]
        if mains and mains[0].get("why_role"):
            out.append(f"*Why {mains[0]['estimate_id']} is the main estimate:* {mains[0]['why_role']}\n")
    for est in em.get("estimates") or []:
        if est.get("estimand_id") not in {e["estimand_id"] for e in es["estimands"]}:
            out.append(f"*Estimate {est.get('estimate_id')} names an unknown estimand {est.get('estimand_id')}.*\n")
    if em.get("unmatched_estimands"):
        out.append("### Estimands without a number\n")
        out.append("\n".join(f"- {u['estimand_id']}: {u['why']}" for u in em["unmatched_estimands"]) + "\n")
    if em.get("orphan_numbers"):
        out.append("### Effect estimates in the exhibits that belong to no estimand\n")
        out.append("\n".join(f"- {u['exhibit']}, {u['where']}: {u['seems_to_estimate']}" for u in em["orphan_numbers"]) + "\n")
    parts = em.get("parts") or []
    if len(parts) > 1 or any(p.get("short") for p in parts):
        out.append(f"*Pass c was asked in {len(parts)} request(s) of {', '.join(str(p['estimands']) for p in parts)} estimands"
                   + ("; the short form (main estimates only) was used" if any(p.get("short") for p in parts) else "") + ".*\n")
    out.append("## d. Study, task and arm variables\n")
    st = rec.get("study") or {}
    out.append(_table(["field", "value"], [[v["field"], _v(st.get(v["field"]))] for v in S.model_fields("study")]) + "\n")
    for t in rec["tasks"]:
        out.append(f"### Task {t['task_id']}\n")
        out.append(_table(["field", "value"], [[v["field"], _v(t.get(v["field"]))] for v in S.model_fields("task") if not v.get("hidden")]) + "\n")
        for a in t["arms"]:
            out.append(f"**Arm {a['arm_id']}**\n")
            out.append(_table(["field", "value"], [[v["field"], _v(a.get(v["field"]))] for v in S.model_fields("arm")]) + "\n")
    out.append("## The assembled record and its checks\n")
    n_rows = sum(len(t["results"]) for t in rec["tasks"])
    out.append(f"{len(rec['tasks'])} task(s), {sum(len(t['arms']) for t in rec['tasks'])} arm(s), {n_rows} result row(s) "
               f"({sum(1 for t in rec['tasks'] for r in t['results'] if r.get('role') == 'reference')} reference-arm rows, "
               f"{sum(1 for t in rec['tasks'] for r in t['results'] if r.get('is_main'))} marked main). "
               f"Quotes found: {sum(q['check'] in FOUND for q in quotes)}/{len(quotes)}.\n")
    out.append("### Result rows\n")
    out.append(_table(["task", "arm", "vs", "measure", "subgroup", "horizon", "role", "main", "n", "mean", "sd", "effect", "se", "p", "source"],
                      [[t["task_id"], r.get("arm"), r.get("vs_arm") or "", r.get("measure"), r.get("subgroup"), r.get("horizon") or "", r.get("role"),
                        "✓" if r.get("is_main") else "", r.get("n"), r.get("mean"), r.get("sd"), r.get("effect_reported") or "", r.get("se"),
                        r.get("p_value") if r.get("p_value") is not None else r.get("p_reported"), r.get("source") or ""]
                       for t in rec["tasks"] for r in t["results"]]) + "\n")
    fails = [i for i in issues if i["severity"] == "fail"]
    warns = [i for i in issues if i["severity"] != "fail"]
    out.append(f"### Checks: {len(fails)} failing, {len(warns)} warnings\n")
    out.append("\n".join(f"- **{i['severity']}** `{i['path']}` {i['code']}: {i['message']}" for i in fails + warns[:60]) + ("\n- …" if len(warns) > 60 else "") + "\n")
    return "\n".join(out)


# ------------------------------------------------------------------ the run

def group_quotes(ex, est):
    """The other rows of a continuation group (one row label spanning several arms or sub-rows, e.g. the SD printed on the
    line below the mean): their printed cells as further quote parts, so the numbers of the whole group are sourced."""
    src = est.get("source") or {}
    r = PC.resolve_source(ex, src, PC.first_number(est.get("effect_value"), est.get("cell_as_printed"), est.get("effect_reported")))
    if r.get("kind") != "tables" or r.get("row_i") is None:
        return []
    rows = r["table"]["panels"][r["panel_i"]]["rows"]
    lab = r["row_i"]
    while lab > 0 and rows[lab] and not str(rows[lab][0]).strip():
        lab -= 1
    idx = PC.continuation_rows(rows, lab)
    if len(idx) < 2:
        return []
    pg = r["table"].get("page") or src.get("page")
    out = []
    for j in idx:
        if j == r["row_i"]:
            continue
        txt = " ".join(str(c).strip() for c in rows[j] if str(c).strip())
        if txt:
            out.append((txt, pg))
    return out


def cell_checks(ex, em):
    """The cell the model says it copied (cell_as_printed) against the transcribed cell its source resolves to."""
    out = []
    for i, est in enumerate(em.get("estimates") or []):
        cp = est.get("cell_as_printed")
        if not cp:
            continue
        r = PC.resolve_source(ex, est.get("source"), PC.first_number(est.get("effect_value"), cp, est.get("effect_reported")))
        if r.get("cell") is not None and PC.norm(str(r["cell"])) != PC.norm(str(cp)):
            out.append({"path": f"estimates[{i}]", "code": "cell_text_mismatch", "severity": "warn",
                        "message": f"cell_as_printed {str(cp)[:30]!r} differs from the transcribed cell {str(r['cell'])[:30]!r}"})
    return out


def finish(rid, title, ex, es, em, de, out, *, h, model=MODEL, run_tag=None, rerun=("b", "a", "c", "d"), abs_dropped=None, usage=None, rescored=False):
    """From the four pass outputs to the record: the derived cells, canonical ids, the assembly, the quote and
    structural checks, the pass checks, record.json and review.md in `out`. `--rescore` runs it on the stored
    pass files without a model call."""
    _, pages = load_text(rid)
    _, rpages = raw_pages(rid)
    derive_findings(es); derive_contrast(es); derive_roles(em)   # idempotent on files that were derived already
    for o in es.get("outcomes") or []:                         # the class as the taxonomy spells it ("behavior": 78 rows of one paper failed on the spelling)
        o["outcome_class"] = normalise_code("result", "outcome_class", o.get("outcome_class"))[0]
    canon_ids(es, em, de)
    rec = assemble(es, em, de, ex)
    quotes = C.verify_quotes(rec, pages, rpages)
    verify_parts(rec, quotes, pages, rpages)
    qcheck = {q["path"]: q["check"] for q in quotes}
    for path, v, c, _ in C.cells(rec):                       # mark the wrapped cells for the review
        if isinstance(c, dict) and c.get("quote") is not None and path in qcheck:
            c["_check"] = qcheck[path]
    issues = C.run_all(rec, quotes, pages, rpages)
    pass_issues, pass_summary = PC.run_all(ex, es, em)          # the deterministic checks over the pass files (pass_checks.py)
    issues += pass_issues + cell_checks(ex, em)
    corrected = {r.get("estimate_id") for t in rec["tasks"] for r in t["results"] if "sign corrected:" in (r.get("result_notes") or "")}
    issues = [i for i in issues if not (i["code"] == "sign_vs_text" and (re.match(r"estimates\[([^\]]+)\]", i["path"]) or [None])
              and re.match(r"estimates\[([^\]]+)\]", i["path"]).group(1) in corrected)]   # the means decided: the text check saw the printed sign
    unverified = {m.group(1) for i in issues if i["code"] == "sign_vs_text" for m in [re.match(r"estimates\[([^\]]+)\]", i["path"])] if m}
    for t in rec["tasks"]:                                         # a sign the sentence contradicts and no means to decide: out of the pooled panels until a coder looks
        for r in t["results"]:
            if r.get("estimate_id") in unverified and r.get("role") != "reference" and "sign unverified" not in (r.get("result_notes") or ""):
                r["result_notes"] = (r.get("result_notes") or "") + " — sign unverified: the sentence that states it says the opposite"
    usage = usage or {}
    meta = {"at": time.strftime("%Y-%m-%d %H:%M"), "model": model, "hash": f"{h}+{design_hash()}", "usage": usage, "run": run_tag,
            "rerun": "".join(rerun) if run_tag else None, "rescored": rescored,
            "cost": cost(usage.get("input_tokens", 0), usage.get("output_tokens", 0) + usage.get("thinking_tokens", 0), model)}
    out.mkdir(parents=True, exist_ok=True)
    for name, obj in (("exhibits", ex), ("estimands", es), ("estimates", em), ("design", de)):
        (out / f"{name}.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")
    tasks = rec["tasks"]
    reasons = {}
    for x in em.get("unmatched_estimands") or []:
        reasons[x.get("reason") or "unstated"] = reasons.get(x.get("reason") or "unstated", 0) + 1
    model_file = {"record_id": rid, "title": title, "status": "done", "mode": "split", "model": model, "prompt_hash": h, "run": run_tag,
                  "schema_hash": T.schema_hash(), "extracted_at": meta["at"], "rescored": rescored, "abstract_withheld": abs_dropped,
                  "n_tasks": len(tasks), "n_arms": sum(len(t["arms"]) for t in tasks), "n_results": sum(len(t["results"]) for t in tasks),
                  "quotes_total": len(quotes), "quotes_failed": sum(q["check"] not in FOUND for q in quotes),
                  "issues_fail": sum(i["severity"] == "fail" for i in issues), "issues_warn": sum(i["severity"] == "warn" for i in issues),
                  "exhibit_coverage": pass_summary["exhibit_coverage"], "unmatched_reasons": reasons,
                  "usage": usage, "record": rec, "quotes": quotes, "issues": issues}
    (out / "record.json").write_text(json.dumps(model_file, indent=1, ensure_ascii=False), encoding="utf-8")
    (out / "review.md").write_text(review_md(rid, title, ex, es, em, de, rec, quotes, issues, meta), encoding="utf-8")
    print(f"  record: {model_file['n_tasks']} tasks, {model_file['n_arms']} arms, {model_file['n_results']} rows; quotes {len(quotes) - model_file['quotes_failed']}/{len(quotes)} found; "
          f"issues {model_file['issues_fail']} fail / {model_file['issues_warn']} warn; ${meta['cost']:.2f} -> {out}/review.md", flush=True)
    return model_file


def rescore(rid, title, run_tag=None):
    """record.json and review.md rebuilt from the stored pass files (no model call): the assembly, the derived
    cells and every check as the code stands today, the stored prompt hash and usage kept."""
    primary = OUT / rid
    out = primary / "runs" / run_tag if run_tag else primary
    files = {}
    for name in ("exhibits", "estimands", "estimates", "design"):
        f = out / f"{name}.json"
        if not f.exists() and run_tag:
            f = primary / f"{name}.json"
        if not f.exists():
            print(f"  {rid}: no {name}.json; skipped")
            return None
        files[name] = json.loads(f.read_text(encoding="utf-8"))
    old = json.loads((out / "record.json").read_text(encoding="utf-8")) if (out / "record.json").exists() else {}
    raw, _ = raw_pages(rid)
    abs_dropped = without_abstract(raw, abstract_of(rid))[1] if raw else None
    return finish(rid, title, files["exhibits"], files["estimands"], files["estimates"], files["design"], out,
                  h=old.get("prompt_hash") or split_hash(), model=old.get("model") or MODEL, run_tag=run_tag, abs_dropped=abs_dropped,
                  usage=old.get("usage"), rescored=True)


def estimates_user(title, es, ex, text, active=None, note=None):
    head = f"# This request\n\n{note}\n\n" if note else ""
    return (f"{head}Title: {title}\n\n# Pass a: what the paper estimates\n\n{estimands_text(es, active)}\n\n# Pass b: the exhibits as printed\n\n{exhibits_text(ex)}"
            f"\n\n# The paper (for the role of each estimate only)\n\n{text}")


def part_note(n_all, n_active, orphans):
    return (f"The paper's {n_all} estimands are listed in full below. This request answers the {n_active} marked ►; the others (·) are "
            "answered in other requests, so give them no estimate and no unmatched entry. Every ► estimand appears once, in `estimates` "
            "or in `unmatched_estimands`. "
            + ("List `orphan_numbers` as usual: numbers that belong to none of the listed estimands, marked or not."
               if orphans else "Leave `orphan_numbers` empty in this request; another request lists them."))


def fill_note(n_all, n_active):
    return (f"A completion. The paper's {n_all} estimands are listed in full below; the {n_active} marked ► were not answered by the "
            "earlier request(s). Answer them now, each once, in `estimates` or in `unmatched_estimands`; give the others (·) nothing "
            "and leave `orphan_numbers` empty.")


def merge_estimates(answers, ids):
    """The parts' answers as one: each part's estimates and unmatched entries for its own estimands (an estimate naming
    an estimand pass a does not have is kept for the check), orphan numbers once per cell, estimate ids made unique."""
    known = set(ids)
    em = {"estimates": [], "unmatched_estimands": [], "orphan_numbers": []}
    seen_orphan, seen_id = set(), {}
    for part_ids, ans in answers:
        allowed = set(part_ids)
        for e in ans.get("estimates") or []:
            if e.get("estimand_id") in allowed or e.get("estimand_id") not in known:
                em["estimates"].append(e)
        for u in ans.get("unmatched_estimands") or []:
            if u.get("estimand_id") in allowed:
                em["unmatched_estimands"].append(u)
        for o in ans.get("orphan_numbers") or []:
            k = (o.get("exhibit"), o.get("where"))
            if k not in seen_orphan:
                seen_orphan.add(k); em["orphan_numbers"].append(o)
    for e in em["estimates"]:
        eid = e.get("estimate_id")
        if eid in seen_id:
            seen_id[eid] += 1; e["estimate_id"] = f"{eid}.{seen_id[eid]}"
        else:
            seen_id[eid] = 1
    return em


def covered(em):
    return {e.get("estimand_id") for e in em.get("estimates") or []} | {u.get("estimand_id") for u in em.get("unmatched_estimands") or []}


def yield_hint(rid):
    """Estimates per estimand in the paper's record in use (labeling/split/<rid>/), None without one: how many estimates
    an answer for this paper's estimands will hold, known before asking."""
    d = T.EXTRACTION / "split" / rid
    try:
        n_es = len(json.loads((d / "estimands.json").read_text(encoding="utf-8")).get("estimands") or [])
        n_em = len(json.loads((d / "estimates.json").read_text(encoding="utf-8")).get("estimates") or [])
    except (OSError, json.JSONDecodeError):
        return None
    return max(0.5, n_em / n_es) if n_es else None


_WIDE = {}


def abstract_of(rid):
    """The record's abstract, which every pass is given the paper without: the pool's, or the widened search's for its
    records (ids "nd…", screening/scopes/no_design/wider_kept.jsonl; they are not in the pool)."""
    a = (load_pool().get(rid) or {}).get("abstract")
    if a or not rid.startswith("nd"):
        return a or ""
    if not _WIDE:
        f = T.EXTRACTION.parent / "screening" / "scopes" / "no_design" / "wider_kept.jsonl"
        for line in (f.open(encoding="utf-8") if f.exists() else []):
            r = json.loads(line); _WIDE[r["record_id"]] = r.get("abstract") or ""
    return _WIDE.get(rid, "")


def run_estimates(cache, client, key, title, es, ex, text, model, per_estimand=None):
    """Pass c. One request when the answer is expected to fit, else parts, the whole list shown each time with the
    part's estimands marked and the orphan numbers asked in the first part only. What fits: an estimate takes about 575
    output tokens with the fields of 30 Nov 2026, thinking 12k to 17k, so FIT_ESTIMATES in one answer; the estimates
    expected are the estimands times `per_estimand` (the yield of the paper's earlier run, 1.2 without one), and a
    part holds as many estimands as give that number, PART at most. Without the yield: PARTS_ABOVE estimands and
    parts of PART, as before. A request whose answer does not fit all the same is asked again in two halves (the
    short form only for a handful of estimands). Estimands no answer mentions are asked for once more (a
    completion); those still missing are written as unmatched, "not answered", so that nothing is dropped silently.
    Returns the merged answer, with `parts` listing the requests, and the cache keys used."""
    ids = [e["estimand_id"] for e in es.get("estimands") or []]
    keys, parts = [], []
    one_request, part = len(ids) <= PARTS_ABOVE, PART
    if per_estimand:
        one_request = len(ids) * per_estimand <= FIT_ESTIMATES
        part = max(4, min(PART, int(FIT_ESTIMATES / per_estimand)))

    def ask(k, active, note, orphans):
        n_active = len(active) if active is not None else len(ids)
        allow_short = n_active <= 8
        try:
            ans = cached_call(cache, client, k, estimates_prompt(), estimates_user(title, es, ex, text, active, note), ESTIMATES_SCHEMA,
                              model=model, max_tokens=MAX_OUT, on_truncated=(lambda u: u + SHORT_C) if allow_short else None)
        except RuntimeError as e:
            if "truncated" not in str(e) or n_active <= 8:
                raise
            act = list(active) if active is not None else list(ids)
            half = len(act) // 2
            print(f"  c estimates: the answer for {n_active} estimands did not fit; asked in two halves", flush=True)
            return (ask(f"{k}a", act[:half], part_note(len(ids), half, orphans), orphans)
                    + ask(f"{k}b", act[half:], part_note(len(ids), len(act) - half, False), False))
        keys.append(k)
        parts.append({"key": k, "estimands": n_active, "short": bool((cache.get(k) or {}).get("short"))})
        return [(list(active) if active is not None else list(ids), ans)]

    if one_request:
        answers = ask(key, None, None, True)
    else:
        n = -(-len(ids) // part)
        answers, waiting = [], None
        for i in range(n):
            chunk = ids[i * part:(i + 1) * part]
            try:
                answers += ask(f"{key}:part={i + 1}/{n}", chunk, part_note(len(ids), len(chunk), i == 0), i == 0)
            except Pending as e:                     # in a batch round the parts are asked for together
                waiting = e
        if waiting:
            raise waiting
    em = merge_estimates(answers, ids)
    missing = [i for i in ids if i not in covered(em)]
    if missing:
        n = -(-len(missing) // PART)
        print(f"  c estimates: {len(missing)} estimands not answered; asked once more in {n} request(s)", flush=True)
        for i in range(n):
            chunk = missing[i * PART:(i + 1) * PART]
            answers += ask(f"{key}:fill={i + 1}/{n}", chunk, fill_note(len(ids), len(chunk)), False)
        em = merge_estimates(answers, ids)
        for i in [i for i in ids if i not in covered(em)]:
            em["unmatched_estimands"].append({"estimand_id": i, "reason": "other", "why": "not answered by the model (asked twice)"})
    em["parts"] = parts
    return em, keys


def carry_exhibits(cache, rid, model, hashes):
    """The exhibits pass's stored answer copied from the cache of an earlier prompt version (the first of `hashes` that
    holds one) into this version's cache, marked `carried_from`. For versions whose exhibits prompt and schema are the
    ones of today: the split hash covers passes b, a and c together, so a change to a or c alone would otherwise ask
    for the transcription again (a third of a paper's cost, and a different transcription for no reason)."""
    if cache.get("exhibits:1"):
        return None
    for h in hashes:
        old = Cache(STORE / f"split_{h}_{model}" / f"{rid}.jsonl").get("exhibits:1")
        if old:
            cache.put("exhibits:1", {**old, "carried_from": h})
            return h
    return None


def run(rid, title, client, model=MODEL, run_tag=None, rerun=("b", "a", "c", "d"), exhibits_from=()):
    """One paper through the four passes. With run_tag, the passes in `rerun` are called again under a cache key
    suffixed ":run=<tag>" (an independent sample of the model's answer, same prompt), the other passes are
    loaded from the primary run's files, and everything is written to labeling/split/<rid>/runs/<tag>/."""
    raw, _ = raw_pages(rid)
    if raw is None:
        return {"record_id": rid, "status": "no_text"}
    _, pages = load_text(rid)
    _, rpages = raw_pages(rid)
    text, abs_dropped = without_abstract(raw, abstract_of(rid))
    h = split_hash()
    sdir = STORE / f"split_{h}_{model}"
    sdir.mkdir(parents=True, exist_ok=True)
    cache = Cache(sdir / f"{rid}.jsonl")
    if exhibits_from and not run_tag:
        got = carry_exhibits(cache, rid, model, exhibits_from)
        if got:
            print(f"  b exhibits: the stored answer of prompt {got}", flush=True)
    sfx = f":run={run_tag}" if run_tag else ""
    primary = OUT / rid
    out = primary / "runs" / run_tag if run_tag else primary

    def load_primary(name):
        """A pass not rerun: the run's own earlier output when the run answered that pass itself (the cache holds a
        key with the run's suffix for it, so a second chain keeps its own exhibits, estimands and estimates), else
        the primary run's as it stands now."""
        if not run_tag:
            return None
        base = {"exhibits": "exhibits:1", "estimands": "estimands:1", "estimates": "estimates:1", "design": f"design:{design_hash()}"}[name] + sfx
        own = any(k == base or k.startswith(base + ":") for k in cache.calls)
        for f in ([out / f"{name}.json"] if own else []) + [primary / f"{name}.json"]:
            if f.exists():
                return json.loads(f.read_text(encoding="utf-8"))
        return None
    keys = {}
    t0 = time.time()
    # b: the exhibits
    ex = load_primary("exhibits") if "b" not in rerun else None
    if ex is None:
        keys["b"] = "exhibits:1" + (sfx if "b" in rerun else "")
        ex = cached_call(cache, client, keys["b"], EXHIBITS_PROMPT, f"Title: {title}\n\n{text}", EXHIBITS_SCHEMA, model=model,
                         max_tokens=MAX_OUT, on_truncated=lambda u: u + SHORT_B)
        verify_exhibits(ex, pages, rpages)
    print(f"  b exhibits: {len(ex.get('tables') or [])} tables, {len(ex.get('figures') or [])} figures, {len(ex.get('text_numbers') or [])} text numbers "
          f"({sum(tb.get('cells_found', 0) for tb in ex.get('tables') or [])}/{sum(tb.get('cells_checked', 0) for tb in ex.get('tables') or [])} cells found) {time.time() - t0:.0f}s", flush=True)
    # a: the estimands
    es = load_primary("estimands") if "a" not in rerun else None
    if es is None:
        keys["a"] = "estimands:1" + (sfx if "a" in rerun else "")
        es = cached_call(cache, client, keys["a"], estimands_prompt(),
                         f"Title: {title}\n\n# The tables and figures (headers and row labels only)\n\n{exhibit_headers(ex)}\n\n# The paper\n\n{text}",
                         ESTIMANDS_SCHEMA, model=model, max_tokens=MAX_OUT, on_truncated=lambda u: u + SHORT_A)
        verify_estimands(es, pages, rpages)
        derive_findings(es)
        derive_contrast(es)
    print(f"  a estimands: {len(es.get('tasks') or [])} tasks, {len(es.get('arms') or [])} arms, {len(es.get('outcomes') or [])} outcomes, "
          f"{len(es.get('estimands') or [])} estimands {time.time() - t0:.0f}s", flush=True)
    # c: the estimates
    em = load_primary("estimates") if "c" not in rerun else None
    if em is None:
        em, keys["c"] = run_estimates(cache, client, "estimates:1" + (sfx if "c" in rerun else ""), title, es, ex, text, model,
                                      per_estimand=yield_hint(rid))
        verify_estimates(em, pages, rpages, ex)
    parts = em.get("parts") or []
    how = (f"; {len(parts)} requests" if len(parts) > 1 else "") + ("; short form" if any(p.get("short") for p in parts) else "")
    print(f"  c estimates: {len(em.get('estimates') or [])} estimates ({sum(1 for x in em.get('estimates') or [] if x.get('role') == 'main')} main), "
          f"{len(em.get('unmatched_estimands') or [])} estimands unmatched, {len(em.get('orphan_numbers') or [])} orphan numbers{how} {time.time() - t0:.0f}s", flush=True)
    # d: the design
    de = load_primary("design") if "d" not in rerun else None
    if de is None:
        keys["d"] = f"design:{design_hash()}" + (sfx if "d" in rerun else "")
        de = cached_call(cache, client, keys["d"], design_prompt(),
                         f"Title: {title}\n\n# The tasks and arms (from pass a; ids fixed)\n\n{tasks_arms_text(es)}\n\n# The paper\n\n{text}",
                         DESIGN_SCHEMA, model=model, max_tokens=MAX_OUT)
    print(f"  d design: {len(de.get('tasks') or [])} tasks filled {time.time() - t0:.0f}s", flush=True)
    usage = {}
    for k in [x for v in keys.values() for x in (v if isinstance(v, list) else [v])]:
        if (cache.get(k) or {}).get("carried_from"):                 # not asked for in this run: no cost here
            continue
        u = (cache.get(k) or {}).get("usage") or {}
        for kk in ("input_tokens", "output_tokens", "thinking_tokens"):
            usage[kk] = usage.get(kk, 0) + (u.get(kk) or 0)
    return finish(rid, title, ex, es, em, de, out, h=h, model=model, run_tag=run_tag, rerun=rerun, abs_dropped=abs_dropped, usage=usage)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", required=True, action="append", help="a pool record id (repeatable)")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--run", help="a tag for an independent second run (same prompt, a fresh answer), written to labeling/split/<rid>/runs/<tag>/")
    ap.add_argument("--rerun", default="b,a,c,d", help="with --run: the passes to call again (comma list of b,a,c,d); the others load from the run's own earlier output, else from the primary run")
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--rescore", action="store_true", help="no model call: rebuild record.json and review.md from the stored pass files under today's code (with --run, that run's)")
    ap.add_argument("--out", help="the folder the records are written to and read from, one subfolder per paper (default labeling/split): a run under a new prompt next to the records in use")
    ap.add_argument("--exhibits-from", default="", help="comma list of earlier prompt versions whose exhibits pass is today's: its stored answer is taken from their caches instead of asked for again")
    ap.add_argument("--budget", type=float, help="stop before a paper once the calls stored under this prompt version come to this many dollars (answers and calls that gave none)")
    a = ap.parse_args()
    rerun = tuple(x.strip() for x in a.rerun.split(",") if x.strip() in ("b", "a", "c", "d"))
    if a.out:
        global OUT
        OUT = Path(a.out).resolve()
    tt = titles()
    if a.rescore:
        for rid in a.rid:
            print(f"{rid} {tt.get(rid, '')[:80]} (rescore)", flush=True)
            rescore(rid, tt.get(rid, ""), run_tag=a.run)
        return 0
    nodes = S.schema_nodes(DESIGN_SCHEMA)
    print(f"split prompt {split_hash()} ({len(estimands_prompt()) // 4:,} + {len(estimates_prompt()) // 4:,} + {len(design_prompt()) // 4:,} tokens of instructions; "
          f"design schema {nodes} nodes of {S.SCHEMA_NODE_LIMIT})")
    if nodes > S.SCHEMA_NODE_LIMIT:
        raise SystemExit("the design schema is too large for the model")
    if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
        return 1
    client = make_client()
    failed = []
    for rid in a.rid:
        if a.budget is not None:
            sp = spent(STORE / f"split_{split_hash()}_{a.model}", a.model)
            if sp >= a.budget:
                print(f"stopped before {rid}: ${sp:.2f} spent under this prompt version, the budget is ${a.budget:.2f}", flush=True)
                failed.append(rid)
                continue
        print(f"{rid} {tt.get(rid, '')[:80]}", flush=True)
        try:
            run(rid, tt.get(rid, ""), client, a.model, run_tag=a.run, rerun=rerun,
                exhibits_from=tuple(x.strip() for x in a.exhibits_from.split(",") if x.strip()))
        except Exception as e:
            print(f"  error: {str(e)[:300]}", flush=True)
            failed.append(rid)                                   # the next paper still runs
    if failed:
        print(f"{len(failed)} paper(s) failed: {' '.join(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
