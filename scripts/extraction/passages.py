#!/usr/bin/env python3
"""Pass 1 of the two-pass extraction: the reader takes from the methods and results every
passage and table that bears on the variables, as numbered items, and says per variable
group how well the items can answer it.

    python3 -m scripts.extraction.passages --ids FILE [--workers 4] [--yes]

The reader sees the paper cut to methods, results and appendix tables (sections.py), the
abstract apart, and the codebook's variables as questions; it returns items — a verbatim
passage (one page) or a table (caption, header, rows, as the text layer prints them) — each
with the fields it bears on, and per variable group a confidence that the items suffice.
Every passage is checked against the page text (quote check, snapping, table cells) and
every table row's numbers against the page. Written to labeling/passages/<rid>.json;
pass 2 (extract.py --from-passages) answers from the items alone.
"""

import argparse
import hashlib
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import load_pool  # noqa: E402
from ..screening.fulltext_judge import check_quote, load_text, raw_pages, snap_quote  # noqa: E402
from ..textnorm import norm  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .checks import FOUND_ALL as FOUND, table_cells  # noqa: E402
from .extract import titles  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client  # noqa: E402
from .sections import cut_paper  # noqa: E402

PASSAGES = T.EXTRACTION / "passages"
STORE = T.EXTRACTION / "llm"
GROUPS = [("design", "study design: scale, research design, how AI enters, data source, unit of analysis, the design of each task's comparison"),
          ("sample", "the samples: who the people of each arm are, their type and expertise, how many, representativeness, countries; the data period"),
          ("tasks", "the tasks: what participants did, instructions, who performed it, time allotted, how the output was graded, the knowledge, "
                    "route, structure and resources the task demanded"),
          ("arms", "the arms: every condition, what the reference arm is, what each arm got (tool, model, access, training), its AI role, people per arm"),
          ("results", "the results: every outcome measured with a with-versus-without-AI contrast, per arm, subgroup and horizon: "
                      "n, means, standard deviations, effects, standard errors, intervals, p-values; the numbers the abstract states"),
          ("other_outcomes", "outcomes that are not work performance: behaviour, use of the tool, self-reports, learning, "
                             "labour-market outcomes, measured with a contrast")]

READER_SCHEMA = {"type": "object", "properties": {
    "items": {"type": "array", "items": {"type": "object", "properties": {
        "id": {"type": "integer"},
        "kind": {"type": "string", "enum": ["passage", "table"]},
        "page": {"type": "integer"},
        "text": {"type": "string"},
        "table": {"type": ["object", "null"], "properties": {
            "caption": {"type": "string"}, "header": {"type": "array", "items": {"type": "string"}},
            "rows": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}}},
            "required": ["caption", "header", "rows"]},
        "bears_on": {"type": "array", "items": {"type": "string"}},
        "note": {"type": "string"}},
        "required": ["id", "kind", "page", "text", "table", "bears_on", "note"]}},
    "groups": {"type": "array", "items": {"type": "object", "properties": {
        "group": {"type": "string"}, "answerable": {"type": "string", "enum": ["high", "medium", "low"]},
        "missing": {"type": "string"}}, "required": ["group", "answerable", "missing"]}}},
    "required": ["items", "groups"]}

READER_PROMPT = """# Reading a paper for extraction — pass 1: the evidence

You read the methods, results and appendix of one paper included in a systematic review of
the effects of generative AI on work. You do not decide anything. You collect, as numbered
items, every passage and every table that a second reader will need to fill the record
described below — that reader will see your items and nothing else of the paper.

Items:
- A **passage** is a verbatim span of 10 to 80 words from a single page, copied exactly as
  the text prints it (no paraphrase, no ellipsis, no joining of passages); `page` is the
  number in the `=== PAGE n ===` marker. Quote the sentence that states a fact, not the
  sentence that comments on it.
- A **table** is a table of the paper, or the part of it that bears on the record: give its
  caption, its header row and its rows as the text layer prints them, every cell a string
  copied as printed (numbers with their stars and parentheses), one row of the table per
  row; `text` holds the caption and the row labels so the table can be found on its page;
  `page` is where the table starts. A regression table's coefficient row and its
  standard-error row are one row each. Do not compute, round or convert.
- `bears_on` lists the fields of the record (their machine names below) the item speaks
  to; an item may bear on several. Prefer one item per fact to one long item; it is fine to
  return many items (thirty to eighty for a typical paper).
- `note`: a few words on what the item establishes, for the second reader.

Cover, for every task the participants did and every arm of it: what was done, by whom, how
many, how it was graded; every outcome measured with a with-versus-without-AI contrast,
including behaviour, self-reports, learning and labour-market outcomes, with their numbers,
per arm, subgroup and horizon; the sample as a whole, its setting and country. Completeness
comes before brevity: take **every table that reports an estimate of the effect of the AI
on any outcome, in full** — every outcome column and every row of coefficients with its
standard errors, means and sample sizes — and every descriptive table that gives arm sizes,
means or standard deviations; a result the second reader cannot find in your items is lost.
You are given the methods, results and appendix only: the abstract, introduction and
discussion are withheld on purpose, so that the record rests on what was done and found.

Then, for each variable group listed, say how well your items let the second reader answer
it (`answerable`: high, medium, low) and what is missing from the paper when it is not high.

"""


def questions_text():
    """The fields stage by stage, each stage with the instruction the second reader works under,
    so the items are tagged to the fields of the stage they serve."""
    lines = []
    for letter, st in zip(T.STAGE_LETTERS, T.STAGES):
        parts = [(lv, [v for v in (T.field(f, lv) for f in fs) if v["filled"] == "model"]) for lv, fs in T.stage_parts(st)]
        if not any(vs for _, vs in parts):
            continue
        own = any(vs for lv, vs in parts if lv == st["level"])        # a stage of code-filled tables titles by its rows
        kids = [c["level"] for c in st.get("children") or []]
        title = T.LEVEL_TITLE[st["level"]] if own else T.LEVEL_TITLE[kids[0]] if kids else T.LEVEL_TITLE[st["level"]]
        lines.append(f"\n### {letter}. {st['label']} — {title}"
                     + (", then " + " and ".join(T.LEVEL_TITLE[k] for k in kids) + " under each" if kids and own else ""))
        lines.append(" ".join(st["help"].split()))
        for lv, vs in parts:
            if lv != st["level"] and vs:
                lines.append(f"Per {lv}:")
            for v in vs:
                lines.append(f"- `{v['field']}`: {v['help'][:160]}")
    return "## The record to fill (machine names for `bears_on`, by stage)\n" + "\n".join(lines) + "\n\n## Variable groups\n" + \
        "\n".join(f"- `{g}`: {d}" for g, d in GROUPS) + "\n"


def system_prompt():
    return READER_PROMPT + questions_text()


def prompt_hash():
    return hashlib.sha256(json.dumps([system_prompt(), READER_SCHEMA, MODEL], sort_keys=True).encode()).hexdigest()[:10]


def table_text(tb):
    """Markdown of a table item, for Metalens and the second reader."""
    if not tb:
        return ""
    head = [h.strip() for h in tb.get("header") or []]
    out = [f"**{tb.get('caption', '').strip()}**" if tb.get("caption") else ""]
    if head:
        out.append("| " + " | ".join(head) + " |")
        out.append("|" + "---|" * len(head))
    for row in tb.get("rows") or []:
        cells = [str(c).strip() for c in row]
        if head and len(cells) < len(head):
            cells += [""] * (len(head) - len(cells))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(x for x in out if x)


def kept_pages_of(text):
    """The pages that have kept text after the cut (page markers precede the text they mark)."""
    out, cur, buf = set(), None, 0
    for line in text.splitlines():
        if line.startswith("=== PAGE "):
            if cur is not None and buf > 40:
                out.add(cur)
            cur, buf = int(line.split()[2]), 0
        else:
            buf += len(line.strip())
    if cur is not None and buf > 40:
        out.add(cur)
    return out


def in_sections(it, kept_norm, kept_pages, abstract_norm, front_norm):
    """'sections' | 'abstract' | 'front' | 'outside': where the item's text comes from. A table
    is placed by its page (its caption and rows are never contiguous in the text layer)."""
    t = norm(it.get("text") or "")[:160]
    if it.get("kind") == "table":
        return "sections" if int(it.get("page") or 0) in kept_pages else "outside"
    if t and t in kept_norm:
        return "sections"
    if t and t in abstract_norm:
        return "abstract"
    if t and t in front_norm:
        return "front"
    if int(it.get("page") or 0) in kept_pages and len(t) >= 30:
        return "sections"                          # a passage across a line break the normalisation did not fold
    return "outside"


def verify_items(items, pages, rpages):
    for it in items:
        q, pg = it.get("text") or "", int(it.get("page") or 0)
        if it.get("kind") == "table":
            cells = [c for row in (it.get("table") or {}).get("rows") or [] for c in row]
            nums = [c for c in cells if re.search(r"\d", str(c))]
            found = 0
            for c in nums[:40]:
                if table_cells(str(c), pg, pages) is not None:
                    found += 1
            it["check"] = "table_cells" if nums and found >= 0.7 * min(len(nums), 40) else ("empty" if not nums else "not_found")
            it["cells_found"] = f"{found}/{min(len(nums), 40)}"
            tp = table_cells(q, pg, pages)
            if tp is not None:
                it["page"] = tp
            continue
        st = check_quote(q, pg, pages)
        if st == "not_found":
            hit = snap_quote(q, pg, rpages)
            if hit:
                it["model_text"], it["text"], it["page"], st = q, hit[0], hit[1], "snapped"
            else:
                tp = table_cells(q, pg, pages)
                if tp is not None:
                    it["page"], st = tp, "table_cells"
        it["check"] = st
    return items


def read_paper(rid, title, client, model=MODEL, abstract=""):
    text, report, abs_found = cut_paper(rid)
    if text is None:
        return {"record_id": rid, "status": "no_text"}
    _, pages = load_text(rid)
    _, rpages = raw_pages(rid)
    abstract = abs_found or abstract or ""
    sdir = STORE / f"{prompt_hash()}_{model}"
    sdir.mkdir(parents=True, exist_ok=True)
    cache = Cache(sdir / f"{rid}.jsonl")
    user = f"Title: {title}\n\nMethods, results and appendix:\n\n{text}"      # no abstract, no front matter: what was done and found
    ans = cached_call(cache, client, "read:1", system_prompt(), user, READER_SCHEMA, model=model, max_tokens=48000)
    items = ans.get("items") or []
    for k, it in enumerate(items, 1):
        it["id"] = k                                     # ids are positions, whatever the model numbered
        if it.get("kind") == "table" and it.get("table"):
            it["markdown"] = table_text(it["table"])
    verify_items(items, pages, rpages)
    fields = {v["field"] for v in T.VARIABLES}
    kept_norm, kept_pages = norm(text), kept_pages_of(text)
    abs_norm, front_norm = norm(abstract), norm(report.get("front_matter", ""))
    for it in items:
        it["bears_on"] = [f for f in it.get("bears_on") or [] if f in fields]
        it["origin"] = in_sections(it, kept_norm, kept_pages, abs_norm, front_norm)
        if it["origin"] in ("abstract", "front"):
            it["origin"] = "outside"                   # the abstract is not evidence of what was done
        if it["origin"] == "outside" and it.get("check") in FOUND:
            it["check"] = "outside_sections"           # found in the paper, but not in what the reader was given
    usage = (cache.get("read:1") or {}).get("usage") or {}
    out = {"record_id": rid, "title": title, "status": "done", "model": model, "prompt_hash": prompt_hash(),
           "read_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "sections": report, "abstract": abstract,
           "items": items, "groups": ans.get("groups") or [],
           "n_items": len(items), "n_tables": sum(1 for it in items if it.get("kind") == "table"),
           "n_failed": sum(1 for it in items if it.get("check") not in FOUND),
           "n_outside": sum(1 for it in items if it.get("origin") == "outside"),
           "n_abstract": sum(1 for it in items if it.get("origin") in ("abstract", "front")), "usage": usage}
    PASSAGES.mkdir(parents=True, exist_ok=True)
    (PASSAGES / f"{rid}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return out


def load_passages(rid):
    p = PASSAGES / f"{rid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def items_text(p, only_found=True):
    """The items as the second reader (and the coder) see them: the sections' items first,
    the abstract's main-number sentences last and marked as such."""
    out = []
    order = sorted(p["items"], key=lambda it: (it.get("origin") in ("abstract", "front"), it["id"]))
    for it in order:
        if only_found and it.get("check") not in FOUND:
            continue
        src = ", from the abstract" if it.get("origin") in ("abstract", "front") else ""
        head = f"[{it['id']}] (p. {it['page']}, {it['kind']}{src}" + (f", bears on {', '.join(it['bears_on'])}" if it.get("bears_on") else "") + ")"
        body = it.get("markdown") or it.get("text") or ""
        out.append(head + ("\n" + body if it.get("kind") == "table" else f" “{body}”") + (f"\n  note: {it['note']}" if it.get("note") else ""))
    return "\n\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    ids = [x for x in Path(a.ids).read_text().split() if x]
    tt, pool = titles(), load_pool()
    print(f"{len(ids)} papers, reader prompt {prompt_hash()} ({len(system_prompt()) // 4:,} tokens of instructions)")
    if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
        return 1
    client = make_client()

    def work(rid):
        try:
            return read_paper(rid, tt.get(rid, ""), client, a.model, (pool.get(rid) or {}).get("abstract") or "")
        except Exception as e:
            return {"record_id": rid, "status": f"error: {str(e)[:200]}"}
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for k, f in enumerate(as_completed([ex.submit(work, rid) for rid in ids]), 1):
            r = f.result()
            if r.get("status") == "done":
                print(f"[{k}/{len(ids)}] {r['record_id']} items {r['n_items']} (tables {r['n_tables']}, failed {r['n_failed']}, "
                      f"abstract {r['n_abstract']}, outside the sections {r['n_outside']}); "
                      f"sections {r['sections']['mode']} {r['sections']['chars_kept'] * 100 // max(r['sections']['chars_total'], 1)}%; "
                      + " ".join(f"{g['group']}={g['answerable']}" for g in r["groups"]) + f"; usage {r['usage'].get('input_tokens')}/{r['usage'].get('output_tokens')}")
            else:
                print(f"[{k}/{len(ids)}] {r['record_id']} {r['status']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
