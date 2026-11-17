"""A trial of the headline-estimate plan on one four-pass paper (30 Oct 2026).

    python3 trial_plan.py RID OUT.json          # run from the repository root

Layers: (1) the units from pass a (tasks, arms, outcomes) plus one call for every sentence
describing each task; (2) the exhibits from pass b; (3a) every estimate placed in its
outcome x task x arm-pair unit (the measures of one finding type collapsed); (3b) the
abstract's result sentences split into atomic claims (one per unit, with the number if any),
the introduction and the conclusion matched to each, and for each claimed number the estimate
that prints it or a formula over printed cells that reproduces it, checked in code; then the
rule (i)-(iv) applied per unit. The model's calls are cached under labeling/llm/trial_plan_<model>/.
"""
import ast, hashlib, json, operator, re, sys, time
from collections import defaultdict
from pathlib import Path

ROOT = Path("/Users/einsie0004/Documents/research/49_AI_review")
sys.path.insert(0, str(ROOT))
from scripts.screening.common import load_pool                                   # noqa: E402
from scripts.screening.fulltext_judge import check_quote, load_text, raw_pages   # noqa: E402
from scripts.extraction import taxonomy as T                                     # noqa: E402
from scripts.extraction.checks import FOUND_ALL as FOUND                         # noqa: E402
from scripts.extraction.claims import cut, numbers_in                            # noqa: E402
from scripts.extraction.extract import titles                                    # noqa: E402
from scripts.extraction.llm import MODEL, Cache, cached_call, client as make_client, cost   # noqa: E402
from scripts.extraction.sections import scan                                     # noqa: E402
from scripts.extraction.sentences import MIN_LEN, page_text, split_sentences, without_running_lines   # noqa: E402
from scripts.extraction.split import OUT as SPLIT, STORE, _source, without_abstract, tasks_arms_text   # noqa: E402

RID, OUTFILE = sys.argv[1], Path(sys.argv[2])
NUMFIELDS = ("n_ref", "mean_ref", "sd_ref", "n_treat", "mean_treat", "sd_treat", "n_obs", "effect_value", "se", "ci_low", "ci_high", "p_value")
FT_LABEL = {o["code"]: o["label"] for o in T.option_rows("finding_type")}
KIND_LABEL = {o["code"]: o["label"] for o in T.option_rows("measure_kind")}


def h8(s):
    return hashlib.sha256(s.encode()).hexdigest()[:8]


# ------------------------------------------------------------------ inputs
folder = SPLIT / RID
es = json.loads((folder / "estimands.json").read_text())
em = json.loads((folder / "estimates.json").read_text())
cl = json.loads((folder / "claims.json").read_text())
title = titles().get(RID, "")
pool_e = load_pool().get(RID) or {}
raw, rpages = raw_pages(RID)
_, pages = load_text(RID)
body, _ = without_abstract(raw, pool_e.get("abstract") or "")
lines, heads = scan(raw)
ests = {x["estimate_id"]: x for x in em["estimates"]}
by_est = {e["estimand_id"]: e for e in es["estimands"]}
outs = {o["outcome_id"]: o for o in es["outcomes"]}
tasks = {t["task_id"]: t for t in es["tasks"]}
arms = {a["arm_id"]: a for a in es["arms"]}
client = make_client()
cache = Cache((STORE / f"trial_plan_{MODEL}" / f"{RID}.jsonl").with_suffix(".jsonl"))
cache.path.parent.mkdir(parents=True, exist_ok=True)
usage_total = defaultdict(int)


def call(key, system, user, schema, max_tokens=16000):
    ans = cached_call(cache, client, key, system, user, schema, model=MODEL, max_tokens=max_tokens)
    u = (cache.get(key) or {}).get("usage") or {}
    for k in ("input_tokens", "output_tokens", "thinking_tokens"):
        usage_total[k] += u.get(k) or 0
    return ans


# ------------------------------------------------------------------ layer 1: units and the task evidence
def category(o):
    """The second-level taxonomy category of an outcome: its finding type (the measure kind under it for performance)."""
    return o.get("finding_type") or "other"


def unit_key(e):
    """outcome category x task: a treatment effect is a difference between samples, so the arm pair stays on the estimand."""
    return (e["task_id"], category(outs.get(e["outcome_id"], {})))


units = {}
for e in es["estimands"]:
    k = unit_key(e)
    u = units.setdefault(k, {"id": f"U{len(units) + 1}", "task": k[0], "category": k[1], "arm_pairs": [],
                             "outcomes": [], "estimands": [], "estimates": []})
    if (e["arm_id"], e["vs_arm_id"]) not in u["arm_pairs"]:
        u["arm_pairs"].append((e["arm_id"], e["vs_arm_id"]))
    if e["outcome_id"] not in u["outcomes"]:
        u["outcomes"].append(e["outcome_id"])
    u["estimands"].append(e["estimand_id"])
    u["estimates"] += [x["estimate_id"] for x in em["estimates"] if x["estimand_id"] == e["estimand_id"]]
unit_of_estimate = {x: u["id"] for u in units.values() for x in u["estimates"]}
unit_by_id = {u["id"]: u for u in units.values()}

# the paper's body in numbered chunks: runs of consecutive sentences on one page, about CHUNK_WORDS words each
CHUNK_WORDS = 90
PAGE_RE = re.compile(r"=== PAGE (\d+)")
_page, _by_page = 0, {}
for _l in body.splitlines():
    _m = PAGE_RE.match(_l)
    if _m:
        _page = int(_m.group(1)); continue
    _by_page.setdefault(_page, []).append(_l)
_kept = without_running_lines(_by_page)
chunks = []
for _p in sorted(_kept):
    buf, n = [], 0
    for sent in split_sentences(page_text(_kept[_p])):
        if len(sent) < 12:
            continue
        buf.append(sent); n += len(sent.split())
        if n >= CHUNK_WORDS:
            chunks.append({"id": f"P{len(chunks) + 1}", "page": _p, "text": " ".join(buf), "words": n}); buf, n = [], 0
    if buf:
        chunks.append({"id": f"P{len(chunks) + 1}", "page": _p, "text": " ".join(buf), "words": n})
chunk_by_id = {ch["id"]: ch for ch in chunks}
TASK_EVIDENCE_SCHEMA = {"type": "object", "properties": {"tasks": {"type": "array", "items": {"type": "object", "properties": {
    "task_id": {"type": "string"}, "passages": {"type": "array", "items": {"type": "object", "properties": {
        "chunk_id": {"type": "string"},
        "informs": {"type": "array", "items": {"type": "string", "enum": ["knowledge_education", "goal_path_specification", "interdependence", "resources_context", "what_was_done"]}}},
        "required": ["chunk_id", "informs"]}}},
    "required": ["task_id", "passages"]}}}, "required": ["tasks"]}
RUBRIC = (ROOT / "labeling" / "complexity_rubric.md").read_text(encoding="utf-8")
TASK_EVIDENCE_PROMPT = """# Everything a reader needs to judge each task

You are given one paper's text in numbered chunks (P1, P2 …, each a run of consecutive
sentences on one page) and the list of its tasks, with ids. For every task, pick EVERY chunk
a reader needs in order to judge the task on the four complexity dimensions of the rubric
below, and to know what was done: what participants had to produce or decide, the materials
and instructions, the steps, the time allowed, the knowledge it took, who else was involved,
how the work was judged, the examples the authors give. Chunks may come from the methods,
the results, the appendix or the discussion. Be exhaustive rather than selective: a reader
will judge the task from the chunks you pick and nothing else, so a chunk that adds any
detail about the task belongs in; leave out chunks that only report numbers, the literature
or the authors' interpretation. For each chunk say which dimensions it informs
(`what_was_done` for the plain description).

""" + RUBRIC
chunks_text = "\n\n".join(f"{ch['id']} (p. {ch['page']}): {ch['text']}" for ch in chunks)
tev = call(f"task_chunks:{h8(TASK_EVIDENCE_PROMPT + chunks_text)}", TASK_EVIDENCE_PROMPT,
           f"Title: {title}\n\n# The tasks\n\n{tasks_arms_text(es)}\n\n# The paper, in chunks\n\n{chunks_text}", TASK_EVIDENCE_SCHEMA, max_tokens=20000)
task_evidence = {}
for t in tev.get("tasks") or []:
    rows, seen = [], set()
    for ps in sorted(t.get("passages") or [], key=lambda x: int(re.sub(r"\D", "", x["chunk_id"]) or 0)):
        ch = chunk_by_id.get(ps["chunk_id"])
        if not ch or ch["id"] in seen:
            continue
        seen.add(ch["id"])
        rows.append({"chunk": ch["id"], "page": ch["page"], "text": ch["text"], "found": True, "informs": ps.get("informs") or [], "words": ch["words"]})
    task_evidence[t["task_id"]] = rows
print(f"body in {len(chunks)} chunks; task evidence: " + ", ".join(f"{k}: {len(v)} chunks, {sum(r['words'] for r in v)} words" for k, v in task_evidence.items()), flush=True)

# ------------------------------------------------------------------ layer 1b: the units' attributes, the appendix
de = json.loads((folder / "design.json").read_text())
val = lambda x: x.get("value") if isinstance(x, dict) and "value" in x else x
arm_attr = {}
for t in de.get("tasks") or []:
    for a in t.get("arms") or []:
        arm_attr[a.get("arm_id")] = {k: val(a.get(k)) for k in ("ai_model", "ai_role", "is_agentic", "ai_measure", "sample_population_type", "sample_expertise", "sample_population", "n_arm")}
study_unit = val((de.get("study") or {}).get("unit_of_analysis"))
APPX = re.compile(r"\b(online\s+)?(appendix|appendices|supplement(ary|al)?(\s+materials?)?|supporting\s+information)\b", re.I)
pointers = []
for ch in chunks:
    for sent in split_sentences(ch["text"]):
        if APPX.search(sent) and MIN_LEN <= len(sent) <= 700:
            pointers.append({"id": f"X{len(pointers) + 1}", "page": ch["page"], "text": sent})
UNIT_ATTR_SCHEMA = {"type": "object", "properties": {
    "units": {"type": "array", "items": {"type": "object", "properties": {
        "unit_id": {"type": "string"}, "level": {"type": "string", "enum": ["individual", "team", "firm", "occupation", "region_or_country", "other"]},
        "unit_size": {"type": ["string", "null"]}, "quote": {"type": ["string", "null"]}, "page": {"type": ["integer", "null"]}},
        "required": ["unit_id", "level", "unit_size", "quote", "page"]}},
    "pointers": {"type": "array", "items": {"type": "object", "properties": {
        "pointer_id": {"type": "string"}, "unit_ids": {"type": "array", "items": {"type": "string"}}, "may_hold": {"type": "string"}},
        "required": ["pointer_id", "unit_ids", "may_hold"]}}},
    "required": ["units", "pointers"]}
UNIT_ATTR_PROMPT = """# The level each unit is analysed at, and what the appendix may hold

You are given the units of one paper's record (an outcome category of one task), the passages
describing each task, the study's unit of analysis as coded, and the sentences of the paper
that point to an appendix or supplementary material.

1. For each unit: `level`, the unit the outcome is measured and analysed on — `individual`
   (a person, possibly over time), `team` (a group doing the work together, a project, a
   repository), `firm`, `occupation`, `region_or_country`, `other`; `unit_size` for a team or
   a firm: its size or the range of sizes as the paper states it ("teams of 3 to 5", "firms
   with 50 to 2,000 employees"), null when not stated or not a team or firm; `quote` the
   sentence that establishes the level (and size), with its `page`; null when the paper only
   implies it.
2. For each pointer sentence: the ids of the units whose results, measures, tasks or samples
   the appendix it points to may hold more about (empty when it concerns none, as for a
   survey instrument or a proof), and `may_hold`: what it says is there, in a few words.
"""
ev_text = "\n\n".join(f"## task {tid}\n" + "\n".join(f"- (p. {r['page']}) {r['text']}" for r in rows[:14]) for tid, rows in task_evidence.items())
units_text_u = "\n".join(
    f"- {u['id']}: task {u['task']} ({tasks[u['task']]['name']}), {FT_LABEL.get(u['category'], u['category'])}; measures: "
    + "; ".join(f"{o} {outs[o]['measure']}" for o in u["outcomes"]) + "; measured on: " + ", ".join(sorted({str(outs[o].get('measured_on')) for o in u['outcomes']}))
    for u in units.values())
user_u = (f"Title: {title}\n\n# The units\n\n{units_text_u}\n\n# The study's unit of analysis as coded: {study_unit}\n\n# The task passages\n\n{ev_text}"
          + "\n\n# Sentences pointing to an appendix or supplementary material\n\n" + ("\n".join(f"{x['id']} (p. {x['page']}): {x['text']}" for x in pointers) or "(none)"))
ua = call(f"unit_attr:{h8(UNIT_ATTR_PROMPT + user_u)}", UNIT_ATTR_PROMPT, user_u, UNIT_ATTR_SCHEMA)
unit_level = {x["unit_id"]: x for x in ua.get("units") or []}
for x in unit_level.values():
    if x.get("quote"):
        x["check"] = check_quote(x["quote"], x.get("page") or 0, pages)
ptr_units = {x["pointer_id"]: x for x in ua.get("pointers") or []}
for x in pointers:
    x.update({"unit_ids": [u for u in (ptr_units.get(x["id"]) or {}).get("unit_ids") or [] if u in unit_by_id], "may_hold": (ptr_units.get(x["id"]) or {}).get("may_hold") or ""})
refs_line = next((i for i, k, _ in heads if k == "references"), None)
from scripts.extraction.claims import strong  # noqa: E402
appendix = {"in_pdf": any(k == "appendix" and refs_line is not None and i > refs_line and strong(h) and re.search(r"appendix|supplement", h, re.I) for i, k, h in heads)
            or any(re.match(r"^(Table|Figure|Fig\.?)\s*[A-Z]\d", x.get("id") or "") for x in (json.loads((folder / "exhibits.json").read_text()).get("tables") or [])),
            "referenced": bool(pointers), "pointers": pointers}
for u in units.values():
    lv = unit_level.get(u["id"]) or {}
    treat = sorted({a for a, b in u["arm_pairs"]} | {b for a, b in u["arm_pairs"]})
    u["attributes"] = {"level": lv.get("level"), "unit_size": lv.get("unit_size"), "level_quote": lv.get("quote"), "level_page": lv.get("page"), "level_check": lv.get("check"),
                       "study_unit_of_analysis": study_unit,
                       "measured_on": sorted({str(outs[o].get("measured_on")) for o in u["outcomes"]}),
                       "estimand_types": sorted({str(by_est[eid].get("estimand_type")) for eid in u["estimands"]}),
                       "contrast_types": sorted({str(by_est[eid].get("contrast_type")) for eid in u["estimands"]}),
                       "cluster_levels": sorted({str(ests[x].get("cluster_level")) for x in u["estimates"] if ests[x].get("cluster_level")}),
                       "arms": [{"arm_id": a, "label": arms[a]["label"], "is_reference": bool(arms[a].get("is_reference")), **(arm_attr.get(a) or {})} for a in treat]}
print(f"unit attributes: " + "; ".join(f"{u['id']} {u['attributes']['level']}" + (f" ({u['attributes']['unit_size']})" if u['attributes']['unit_size'] else "") for u in units.values())
      + f" | appendix in the PDF: {appendix['in_pdf']}, pointers: {len(pointers)}", flush=True)

# ------------------------------------------------------------------ layer 3b: atomic claims, the conclusion, the numbers
c = cut(RID, pool_e.get("abstract") or "")
disc_i = next((i for i, k, s in heads if k == "discussion"), None)
refs_i = next((i for i, k, s in heads if k == "references" and disc_i is not None and i > disc_i), len(lines))
PAGE = re.compile(r"=== PAGE (\d+)")
page_no, by_page = 0, {}
for i, l in enumerate(lines):
    m = PAGE.match(l)
    if m:
        page_no = int(m.group(1)); continue
    if disc_i is not None and disc_i <= i < refs_i:
        by_page.setdefault(page_no, []).append(l)
concl = []
for p in sorted(by_page):
    for s in split_sentences(page_text(by_page[p])):
        if MIN_LEN <= len(s) <= 900:
            concl.append({"id": f"D{len(concl) + 1}", "page": p, "text": s})
intro = {s["id"]: s for s in c["intro_sentences"]}
abstract_results = [s for s in cl["sentences"] if s["kind"] == "result"]

ATOMIC_SCHEMA = {"type": "object", "properties": {"claims": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "sentence_id": {"type": "string"}, "statement": {"type": "string"}, "unit_id": {"type": ["string", "null"]},
    "number": {"type": ["string", "null"]}, "direction": {"type": "string"}, "subgroup_or_horizon": {"type": ["string", "null"]},
    "intro_ids": {"type": "array", "items": {"type": "string"}}, "conclusion_ids": {"type": "array", "items": {"type": "string"}}},
    "required": ["id", "sentence_id", "statement", "unit_id", "number", "direction", "subgroup_or_horizon", "intro_ids", "conclusion_ids"]}}},
    "required": ["claims"]}
ATOMIC_PROMPT = """# The abstract's claims, one per outcome x task unit

You are given the result sentences of one paper's abstract, the units the paper's record has
(outcome category x task x arm against reference arm, with the measures under each), and the
numbered sentences of the introduction and of the discussion or conclusion.

Split every abstract sentence into its atomic claims: one claim per empirical relationship it
states, that is one per unit it speaks about. A unit is an outcome category of one task; which
arms are compared is not part of it, so a claim that pools several AI arms or names no arm
still has a unit. For each claim give the unit it belongs to (`unit_id` from the list; null
only when no outcome category or task fits, with the statement saying what it is about),
the number the claim states for THAT unit as printed ("12.2%", "19%", "two times"; null when
the sentence gives no number for this unit, even if it gives one for another), the direction
(`better`, `worse`, `null_effect`, `mixed`, `unclear`), the subgroup or horizon it refers to
if any, and the ids of the introduction and conclusion sentences that restate this claim
(with their numbers where they give them). Ids C1, C2 … in the abstract's order.

The `statement` is the atomic claim itself, in your words: what the sentence says about THAT
unit, naming the outcome, the task and the direction, with the number if the sentence gives one
for it ("time taken on the email task: lower with the AI", "answer quality on the comprehension
task: higher, by 19%"). Never copy the sentence as the statement; when one sentence covers
several units, each unit's statement is different and says only its own part.
"""
units_text = "\n".join(
    f"- {u['id']}: task {u['task']} ({tasks[u['task']]['name']}), {FT_LABEL.get(u['category'], u['category'])}; arms compared: "
    + ", ".join(f"{a} ({arms[a]['label']}) vs {b} ({arms[b]['label']})" for a, b in u["arm_pairs"]) + "; "
    + "measures: " + "; ".join(f"{o} {outs[o]['measure']}" + (f" [{KIND_LABEL.get(outs[o].get('measure_kind'), outs[o].get('measure_kind'))}]" if outs[o].get("measure_kind") else "") for o in u["outcomes"])
    for u in units.values())
user2 = (f"Title: {title}\n\n# The abstract's result sentences\n\n" + "\n".join(f"{s['id']}: {s['text']}" for s in abstract_results)
         + f"\n\n# The units\n\n{units_text}\n\n# The introduction\n\n" + "\n".join(f"{s['id']} (p. {s['page']}): {s['text']}" for s in c["intro_sentences"])
         + "\n\n# The discussion / conclusion\n\n" + "\n".join(f"{s['id']} (p. {s['page']}): {s['text']}" for s in concl))
atomic = call(f"atomic:{h8(ATOMIC_PROMPT + user2)}", ATOMIC_PROMPT, user2, ATOMIC_SCHEMA)["claims"]
for a in atomic:
    a["source"] = "abstract"
covered = {a.get("unit_id") for a in atomic}
uncovered = [u for u in units.values() if u["id"] not in covered]
DISC_PROMPT = """# Claims in the discussion or conclusion about units the abstract does not cover

You are given the numbered sentences of one paper's discussion or conclusion, the units of
the paper's record the abstract says nothing about (outcome category x task, with the measures
under each), and the numbered sentences of the introduction. For each of these units, find the
sentences of the discussion or conclusion that state a finding about it, and give one atomic
claim per finding: `sentence_id` the discussion sentence, `statement` the finding in the
authors' words, `unit_id`, `number` as printed when the sentence gives one for this unit (else
null), `direction` (`better`, `worse`, `null_effect`, `mixed`, `unclear`), the subgroup or
horizon if any, `intro_ids` the introduction sentences that state the same finding, and
`conclusion_ids` the other discussion sentences that repeat it. Ids d1, d2 … A unit no sentence
speaks about gets no claim.
"""
disc_claims = []
if uncovered and concl:
    utext = "\n".join(
        f"- {u['id']}: task {u['task']} ({tasks[u['task']]['name']}), {FT_LABEL.get(u['category'], u['category'])}; measures: "
        + "; ".join(f"{o} {outs[o]['measure']}" for o in u["outcomes"]) for u in uncovered)
    userd = (f"Title: {title}\n\n# The discussion / conclusion\n\n" + "\n".join(f"{s['id']} (p. {s['page']}): {s['text']}" for s in concl)
             + f"\n\n# The units the abstract does not cover\n\n{utext}\n\n# The introduction\n\n" + "\n".join(f"{s['id']} (p. {s['page']}): {s['text']}" for s in c["intro_sentences"]))
    disc_claims = call(f"disc:{h8(DISC_PROMPT + userd)}", DISC_PROMPT, userd, ATOMIC_SCHEMA)["claims"]
    for a in disc_claims:
        a["source"] = "discussion"
        a["id"] = a["id"] if a["id"].startswith("d") else "d" + a["id"].lstrip("cC")
    disc_claims = [a for a in disc_claims if a.get("unit_id") in {u["id"] for u in uncovered}]
    atomic = atomic + disc_claims
for a in atomic:
    a["intro"] = [intro[i] for i in a.get("intro_ids") or [] if i in intro]
    a["conclusion"] = [next(d for d in concl if d["id"] == i) for i in a.get("conclusion_ids") or [] if any(d["id"] == i for d in concl)]
    a["numbers_in_restatements"] = sorted({tok for s in a["intro"] + a["conclusion"] for tok, v, d in numbers_in(s["text"])})
print(f"atomic claims: {len(atomic) - len(disc_claims)} from {len(abstract_results)} abstract sentences, {len(disc_claims)} more from the discussion for {len(uncovered)} uncovered units; with a number {sum(1 for a in atomic if a['number'])}; "
      f"restated in the introduction {sum(1 for a in atomic if a['intro'])}, in the conclusion {sum(1 for a in atomic if a['conclusion'])}", flush=True)

# ------------------------------------------------------------------ the number behind each claim: printed, or a formula over printed cells
CHAIN_SCHEMA = {"type": "object", "properties": {"chains": {"type": "array", "items": {"type": "object", "properties": {
    "claim_id": {"type": "string"}, "number": {"type": "string"}, "estimate_ids": {"type": "array", "items": {"type": "string"}},
    "printed_in": {"type": ["string", "null"]},
    "formula": {"type": ["string", "null"]},
    "inputs": {"type": "array", "items": {"type": "object", "properties": {"name": {"type": "string"}, "estimate_id": {"type": "string"},
                                                                          "field": {"type": "string"}}, "required": ["name", "estimate_id", "field"]}},
    "why": {"type": "string"}}, "required": ["claim_id", "number", "estimate_ids", "printed_in", "formula", "inputs", "why"]}}}, "required": ["chains"]}
CHAIN_PROMPT = """# From a claimed number to the printed cells

You are given claims that state a number (from a paper's abstract, or from the introduction
or conclusion sentence that restates an abstract claim with a number), each with its unit,
and the estimates the record holds for that unit: every specification, with its numbers as
printed and the cell they were read from. For each claim say where its number comes from:

- `printed_in`: "<estimate_id>.<field>" when the number is printed as it stands in one of the
  estimates' fields (the same quantity, not merely the same digits); `formula` and `inputs`
  then empty.
- otherwise `formula`: an arithmetic expression over named inputs that reproduces the number
  from printed values, for example `(mean_treat - mean_ref) / mean_ref`, `effect / mean_ref`,
  `exp(effect) - 1`, `share_treat / share_ref`, with every name listed in `inputs` as the
  estimate id and field it is read from. Use only the fields given; invent no value. The
  expression may use + - * / and exp, log, abs. Whenever you can say in words how the number
  is derived from printed values — an average over the AI arms, a difference or ratio of two
  printed values, a rounding of such a result — write that derivation as the formula; leave
  `formula` null only when no printed value enters it (a count of tasks, a number about
  another unit), and say so in `why`.
- `estimate_ids`: the estimates the claim rests on (the ones the inputs come from, or the one
  it is printed in).
- `why`: one sentence.
"""


def est_text(x):
    nums = ", ".join(f"{k} = {x[k]}" for k in NUMFIELDS if x.get(k) is not None)
    extra = ", ".join(f"{k} = {x[k]}" for k in ("effect_reported", "effect_type", "effect_units", "p_reported") if x.get(k))
    return f"- estimate `{x['estimate_id']}` (estimand {x['estimand_id']}, role {x.get('role')}, {_source(x.get('source'))}, p. {(x.get('source') or {}).get('page')}): {x.get('specification')}; {nums}" + (f"; {extra}" if extra else "")


numeric_claims = []
for a in atomic:
    if not a.get("unit_id") or a["unit_id"] not in unit_by_id:
        continue
    if a.get("number"):
        numeric_claims.append({"claim_id": a["id"], "number": a["number"], "unit_id": a["unit_id"], "from": a.get("source", "abstract"), "statement": a["statement"]})
    else:
        for s in a["intro"] + a["conclusion"]:
            for tok, v, d in numbers_in(s["text"]):
                numeric_claims.append({"claim_id": f"{a['id']}/{s['id']}", "number": tok, "unit_id": a["unit_id"], "from": s["id"], "statement": s["text"]})
chains = []
if numeric_claims:
    parts = []
    for q in numeric_claims:
        u = unit_by_id[q["unit_id"]]
        parts.append(f"## claim {q['claim_id']} — number {q['number']} — unit {u['id']} ({FT_LABEL.get(u['category'], u['category'])}, task {u['task']})\n{q['statement']}\n"
                     + "\n".join(f"### estimand {eid}: {by_est[eid]['statement']} (subgroup {by_est[eid].get('subgroup')}; horizon {by_est[eid].get('horizon')})\n"
                                 + "\n".join(est_text(ests[x]) for x in u["estimates"] if ests[x]["estimand_id"] == eid) for eid in u["estimands"]))
    # one call, or several when the claims with their units' estimates would exceed the model's input (each claim is
    # judged on its own unit, so a batch of claims is the same request in parts; 566 estimates overran the 1M-token input)
    batches, batch, size = [], [], 0
    for part in parts:
        if batch and size + len(part) > 1_500_000:
            batches.append(batch); batch, size = [], 0
        batch.append(part); size += len(part)
    batches.append(batch)
    for b in batches:
        user3 = f"Title: {title}\n\n" + "\n\n".join(b)
        chains += call(f"chain:{h8(CHAIN_PROMPT + user3)}", CHAIN_PROMPT, user3, CHAIN_SCHEMA, max_tokens=48000)["chains"]  # a paper with many claims and estimates overran the default output

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg}
import math
FUNCS = {"exp": math.exp, "log": math.log, "abs": abs}


def evaluate(expr, env):
    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant): return float(n.value)
        if isinstance(n, ast.Name):
            if n.id not in env: raise KeyError(n.id)
            return float(env[n.id])
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name):          # E7_1.effect_value
            key = f"{n.value.id}.{n.attr}"
            if key not in env: raise KeyError(key)
            return float(env[key])
        if isinstance(n, ast.BinOp): return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp): return OPS[type(n.op)](ev(n.operand))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUNCS: return FUNCS[n.func.id](*[ev(a) for a in n.args])
        raise ValueError(ast.dump(n))
    return ev(ast.parse(expr, mode="eval"))


def claimed_value(tok):
    xs = numbers_in(tok)
    return xs[0][1] if xs else None, (xs[0][2] if xs else 0), tok.strip().endswith("%") or "percent" in tok


for ch in chains:
    q = next((q for q in numeric_claims if q["claim_id"] == ch["claim_id"]), None)
    ch["unit_id"] = q["unit_id"] if q else None
    v, dec, is_pct = claimed_value(ch["number"])
    ch["claimed_value"] = v
    ch["verified"], ch["computed"], ch["cells"] = None, None, []
    if ch.get("printed_in"):
        eid, _, field = ch["printed_in"].partition(".")
        x = ests.get(eid) or {}
        val = x.get(field)
        try:
            val = abs(float(val)) if val is not None else None
        except (TypeError, ValueError):
            val = None
        ch["computed"] = val
        ch["verified"] = val is not None and v is not None and (abs(val - v) < 1e-9 or abs(round(val, dec) - v) < 1e-9 or abs(round(val * 100, dec) - v) < 1e-9)
        if x:
            ch["cells"].append({"name": field, "estimate_id": eid, "field": field, "value": x.get(field), "source": _source(x.get("source")), "page": (x.get("source") or {}).get("page")})
    elif ch.get("formula"):
        env = {}
        for inp in ch.get("inputs") or []:
            x = ests.get(inp["estimate_id"]) or {}
            val = x.get(inp["field"])
            ch["cells"].append({"name": inp["name"], "estimate_id": inp["estimate_id"], "field": inp["field"], "value": val, "source": _source(x.get("source")), "page": (x.get("source") or {}).get("page")})
            if isinstance(val, (int, float)) and not isinstance(val, bool):
                env[inp["name"]] = val
        try:
            out = evaluate(ch["formula"], env)
            ch["computed"] = out
            cand = [abs(out), abs(out) * 100] if is_pct or v is not None and v > 1 else [abs(out)]
            ch["verified"] = v is not None and any(abs(round(x_, dec) - v) < 1e-9 or abs(x_ - v) < 1e-9 for x_ in cand)
            bound = q and re.search(r"\b(over|more than|above|at least|exceed\w*)\s+" + re.escape(ch["number"].split()[0]), q["statement"], re.I)
            if not ch["verified"] and bound and any(v <= x_ <= v * 1.1 for x_ in cand):
                ch["verified"], ch["bound"] = True, "a stated lower bound; the computed value lies within 10% above it"
        except Exception as e:  # noqa: BLE001
            ch["computed"], ch["verified"], ch["error"] = None, False, str(e)[:120]
print(f"chains: {len(chains)}; printed {sum(1 for ch in chains if ch.get('printed_in'))}, by formula {sum(1 for ch in chains if ch.get('formula'))}, "
      f"verified {sum(1 for ch in chains if ch['verified'])}", flush=True)

# ------------------------------------------------------------------ the rule, per unit
decisions = []
for u in units.values():
    cs = [a for a in atomic if a.get("unit_id") == u["id"] and a.get("source") == "abstract"]
    prefix = ""
    if not cs:
        cs = [a for a in atomic if a.get("unit_id") == u["id"] and a.get("source") == "discussion"]
        prefix = "no abstract claim → the discussion's: " if cs else ""
    numeric = [a for a in cs if a.get("number")]
    chs = [ch for ch in chains if ch.get("unit_id") == u["id"]]
    mains = [x for x in u["estimates"] if ests[x].get("role") == "main"]
    d = {"unit": u["id"], "claims": [a["id"] for a in cs], "numeric_claims": [a["id"] for a in numeric], "branch": None, "main": None, "chain": None, "note": ""}

    def pick(ch_list):
        good = [ch for ch in ch_list if ch["verified"]] or ch_list
        return good[0] if good else None

    def placed(ch_list):
        """The restatement numbers the chain call could trace to THIS unit's estimates (printed or by formula)."""
        return [ch for ch in ch_list if (ch.get("printed_in") or ch.get("formula")) and ch.get("estimate_ids") and set(ch["estimate_ids"]) <= set(u["estimates"])]

    def in_appendix(eid):
        ex = ((ests.get(eid) or {}).get("source") or {}).get("exhibit") or ""
        return bool(re.search(r"\b(appendix|[A-Z]\d|supplement)", ex, re.I))

    if not cs:
        d["branch"], d["main"], d["note"] = "no claim in the abstract or the discussion → results lead", mains, "no headline claim anywhere; the specification the results section leads with"
    elif len(cs) == 1:
        a = cs[0]
        if a.get("number"):
            ch = pick([ch for ch in chs if ch["claim_id"] == a["id"]])
            d["branch"] = "one claim, numeric → " + ("printed" if ch and ch.get("printed_in") else "derived by formula" if ch and ch.get("formula") else "no chain found")
            d["main"], d["chain"] = (ch["estimate_ids"] if ch else []), (ch["claim_id"] if ch else None)
        else:
            sub = placed([ch for ch in chs if ch["claim_id"].startswith(a["id"] + "/")])
            nums = {ch["number"] for ch in sub}
            if len(nums) == 1:
                ch = pick(sub); d["branch"], d["main"], d["chain"] = "one claim, not numeric → intro/conclusion give one number", ch["estimate_ids"], ch["claim_id"]
            elif not sub:
                d["branch"], d["main"], d["note"] = "one claim, not numeric → no number about it anywhere → results lead", mains, "the restatements carry no number about this unit"
            else:
                d["branch"], d["main"], d["note"] = "one claim, not numeric → several numbers in the restatements → results lead", mains, "numbers: " + ", ".join(sorted(nums))
    else:
        if len(numeric) == 1:
            ch = pick([ch for ch in chs if ch["claim_id"] == numeric[0]["id"]])
            d["branch"] = "several claims, one numeric → prefer it → " + ("printed" if ch and ch.get("printed_in") else "derived" if ch and ch.get("formula") else "no chain")
            d["main"], d["chain"] = (ch["estimate_ids"] if ch else []), (ch["claim_id"] if ch else None)
        elif len(numeric) > 1:
            counts = defaultdict(int)
            for ch in chs:
                if ch["claim_id"] in {a["id"] for a in numeric}:
                    for x in ch["estimate_ids"]:
                        counts[x] += 1 + sum(len(a["intro"]) + len(a["conclusion"]) for a in numeric if a["id"] == ch["claim_id"])
            best = sorted(counts.items(), key=lambda kv: (-kv[1], in_appendix(kv[0]), kv[0]))
            tie = len(best) > 1 and best[0][1] == best[1][1]
            d["branch"] = "several numeric claims → most mentioned" + (" → tie → tie-break: main-text table first, then the first estimate id" if tie else "")
            d["main"] = [best[0][0]] if best else mains
            d["note"] = "mentions: " + ", ".join(f"{k} ×{n}" for k, n in best)
        else:
            sub = placed([ch for ch in chs if "/" in ch["claim_id"]])
            nums = {ch["number"] for ch in sub}
            if len(nums) == 1:
                ch = pick(sub); d["branch"], d["main"], d["chain"] = "several claims, none numeric → one number in the restatements", ch["estimate_ids"], ch["claim_id"]
            else:
                d["branch"], d["main"], d["note"] = "several claims, none numeric → " + ("no" if not nums else "several") + " numbers → results lead", mains, ", ".join(sorted(nums))
    if prefix and d["branch"]:
        d["branch"] = prefix + d["branch"]
    agg = [o for o in u["outcomes"] if re.search(r"composite|averag|sum of|aggregat|index|combined", (outs[o].get("how_measured") or "") + " " + (outs[o].get("measure") or ""), re.I)]
    if agg:
        d["aggregate"] = [f"{o}: {outs[o]['measure']} — {outs[o]['how_measured']}" for o in agg]
    decisions.append(d)
print("decisions: " + "; ".join(f"{d['unit']}: {d['branch']}" for d in decisions), flush=True)

out = {"record_id": RID, "title": title, "at": time.strftime("%Y-%m-%d %H:%M"), "model": MODEL,
       "usage": dict(usage_total), "cost": cost(usage_total["input_tokens"], usage_total["output_tokens"] + usage_total["thinking_tokens"], MODEL),
       "tasks": es["tasks"], "arms": es["arms"], "outcomes": es["outcomes"], "estimands": es["estimands"], "estimates": em["estimates"],
       "units": list(units.values()), "task_evidence": task_evidence, "appendix": appendix,
       "abstract": cl["abstract"], "abstract_sentences": cl["sentences"], "atomic_claims": atomic, "conclusion_sentences": concl, "uncovered_units": [u["id"] for u in uncovered],
       "numeric_claims": numeric_claims, "chains": chains, "decisions": decisions}
OUTFILE.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"${out['cost']:.2f} -> {OUTFILE}")
