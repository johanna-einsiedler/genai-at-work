#!/usr/bin/env python3
"""A neutral task card per task of a paper, for the pairwise complexity judgments: the task's name, what was done,
who did it, and two to four verbatim passages a reader needs to judge how demanding the task was — with no dimension
labels, no description of the dimensions and no score, so that the human raters and the model's pairwise judge read
the same card and the raters' judgments stay independent of the model's reading (the user, 24 Nov 2026;
labeling/complexity/pairwise/PLAN.md).

    python3 -m scripts.extraction.task_card --rid RID [--rid …] | --ids FILE [--workers 3] [--yes]
    python3 -m scripts.extraction.task_card --draw 30 [--seed 20261124] [--release R] [--yes]
                                                                  # a seeded draw of release papers (cards_neutral/draw_<seed>.csv), then their cards
    python3 -m scripts.extraction.task_card --show RID            # the text the model sees, no call
    python3 -m scripts.extraction.task_card --preview             # cards_neutral/preview.md from the written cards

The draw is the paper set of the first human rating rounds (PLAN.md §2: round 0 and round 1 draw their pairs from these
cards): the release's papers in a seeded random order, the first N with a text layer; --ids also reads that CSV.

The model sees the paper cut to methods, results and appendix tables (sections.py; the abstract withheld) and the
record's task ids and names; it returns per task the name, what was done, who did it, and the passages, each verbatim
with its page. Every passage is checked against the text layer (the quote check of the screening judge: found on its
page, snapped to the paper's wording, or dropped); words that judge the task (complex, simple, easy, hard, routine,
demanding, trivial) are flagged. Written to labeling/complexity/cards_neutral/<rid>.json; calls cached under
labeling/llm/task_card_<hash>_<model>/ (one call per paper, about $0.05 to $0.15).
"""

import argparse
import csv
import hashlib
import json
import random
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..paths import ROOT  # noqa: E402
from ..screening.fulltext_judge import load_text, raw_pages  # noqa: E402
from . import batch as B  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from .sections import cut_paper  # noqa: E402
from .split import check_passage  # noqa: E402

OUT = ROOT / "labeling" / "complexity" / "cards_neutral"
SPLIT = ROOT / "labeling" / "split"
STORE = ROOT / "labeling" / "llm"
JUDGING = re.compile(r"\b(complex|complexity|simple|simplicity|easy|easier|hard|harder|difficult|difficulty|routine|demanding|trivial|sophisticated|straightforward)\b", re.I)

PROMPT = """# A task card, for readers who will judge how demanding a task was

You are given a paper from a review of experiments on generative AI at work, cut to its methods and results, and the
list of the work tasks the review coded in it (an id and a name each). For each task, write a card that lets a reader
who has not seen the paper judge how demanding the task was: what knowledge and training it takes, how well defined
the goal and the way to it are, how much its parts depend on each other or on other people, and what resources and
context it rests on. Do not judge any of this yourself, and do not sort or label the passages by those aspects: the
card holds facts and the paper's own words only.

Per task:
- `task_id`: as given.
- `name`: the task in at most eight words.
- `what_was_done`: one or two plain sentences on what the people in the study had to do, as the paper describes it.
- `who_did_it`: one sentence: who the participants were, how many, their occupation or training.
- `passages`: two to four verbatim passages from the paper, each 20 to 80 words, copied exactly (no edits, no
  ellipses, no added words), with the page they are on, chosen because they tell a reader what the task demanded:
  what one must know or be trained in to do it, how the goal and the procedure were specified, what the task's steps or
  inputs depended on, what tools, data, information or people were available. Prefer the task's own description over
  the study's design or its results; do not quote the introduction or the results.
- No evaluation, no effects or numbers of results, and none of the words complex, simple, easy, hard, difficult,
  routine, demanding, trivial, sophisticated or straightforward in what you write (a passage may contain them).
"""

SCHEMA = {"type": "object", "properties": {"tasks": {"type": "array", "items": {"type": "object", "properties": {
    "task_id": {"type": "string"}, "name": {"type": "string"}, "what_was_done": {"type": "string"}, "who_did_it": {"type": "string"},
    "passages": {"type": "array", "items": {"type": "object", "properties": {"text": {"type": "string"}, "page": {"type": "integer"}}, "required": ["text", "page"]}}},
    "required": ["task_id", "name", "what_was_done", "who_did_it", "passages"]}}}, "required": ["tasks"]}


def prompt_hash():
    return hashlib.sha256(json.dumps([PROMPT, SCHEMA, MODEL], sort_keys=True).encode()).hexdigest()[:10]


def val(x):
    return x.get("value") if isinstance(x, dict) else x


def tasks_of(rid):
    rec = json.loads((SPLIT / rid / "record.json").read_text(encoding="utf-8"))
    r = rec.get("record") or rec
    return rec.get("title") or "", [{"task_id": val(t.get("task_id")), "name": val(t.get("task_name")) or ""} for t in r.get("tasks") or []]


def user_text(rid):
    title, tasks = tasks_of(rid)
    text, report, _ = cut_paper(rid)
    if text is None:
        raise RuntimeError("no text layer")
    head = [f"Title: {title}", "", "## The tasks coded in this paper"] + [f"- {t['task_id']}: {t['name']}" for t in tasks]
    return "\n".join(head) + "\n\n## The paper (methods, results and appendix; page markers kept)\n\n" + text, tasks, report


def readable(text, floor=0.5):
    """False when the text is not prose: a PDF whose fonts decode to symbols gives a text layer of punctuation and
    single letters, which a quote check then 'verifies'. Share of tokens that are words of two or more letters
    (prose sits at 0.75 to 0.95, appendix tables near 0.5, a symbol layer below 0.05)."""
    toks = text.split()
    return bool(toks) and sum(1 for w in toks if re.fullmatch(r"[A-Za-zÀ-ÿ’'\-]{2,}[.,;:)]?", w)) / len(toks) >= floor


def check_cards(ans, rid, tasks):
    """Each passage against the text layer; judging words flagged; a task the model left out noted."""
    _, pages = load_text(rid)
    _, rpages = raw_pages(rid)
    out, flags = [], []
    by_id = {t["task_id"]: t for t in ans.get("tasks") or []}
    for t in tasks:
        c = by_id.get(t["task_id"])
        if not c:
            flags.append(f"{t['task_id']}: no card"); continue
        passages = []
        for p in c.get("passages") or []:
            obj = check_passage({"quote": (p.get("text") or "").strip(), "page": p.get("page")}, pages, rpages)
            if obj["check"] in ("page", "snapped", "table_cells") and not readable(obj["quote"]):
                flags.append(f"{t['task_id']}: the text layer is unreadable on page {obj['page']} (a passage of symbols); the paper needs OCR")
            elif obj["check"] in ("page", "snapped", "table_cells"):
                passages.append({"text": obj["quote"], "page": obj["page"], "check": obj["check"], "words": len(obj["quote"].split())})
            else:
                flags.append(f"{t['task_id']}: a passage was not found on page {p.get('page')}: “{(p.get('text') or '')[:60]}…”")
        for field in ("name", "what_was_done", "who_did_it"):
            m = JUDGING.search(c.get(field) or "")
            if m:
                flags.append(f"{t['task_id']}: {field} uses “{m.group(0)}”")
        if len(passages) < 2:
            flags.append(f"{t['task_id']}: only {len(passages)} passage(s) verified")
        out.append({"task_id": t["task_id"], "record_name": t["name"], "name": (c.get("name") or "").strip(), "what_was_done": (c.get("what_was_done") or "").strip(),
                    "who_did_it": (c.get("who_did_it") or "").strip(), "passages": passages, "n_passages_given": len(c.get("passages") or [])})
    return out, flags


def card_text(c):
    lines = [f"Task: {c['name']}", f"What was done: {c['what_was_done']}", f"Who did it: {c['who_did_it']}", "From the paper:"]
    lines += [f"  (p. {p['page']}) “{p['text']}”" for p in c["passages"]]
    return "\n".join(lines)


def run(rid, client, model=MODEL):
    text, tasks, report = user_text(rid)
    sdir = STORE / f"task_card_{prompt_hash()}_{model}"; sdir.mkdir(parents=True, exist_ok=True)
    cache = Cache(sdir / f"{rid}.jsonl")
    key = f"card:{prompt_hash()}:{hashlib.sha256(text.encode()).hexdigest()[:8]}"
    ans = cached_call(cache, client, key, PROMPT, text, SCHEMA, model=model, max_tokens=12000)
    usage = (cache.get(key) or {}).get("usage") or {}
    cards, flags = check_cards(ans, rid, tasks)
    o = {"record_id": rid, "title": tasks_of(rid)[0], "model": model, "prompt_hash": prompt_hash(), "written_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
         "text_mode": report.get("mode"), "cards": cards, "flags": flags, "usage": usage,
         "cost": cost(usage.get("input_tokens", 0), usage.get("output_tokens", 0) + usage.get("thinking_tokens", 0), model)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{rid}.json").write_text(json.dumps(o, indent=1, ensure_ascii=False), encoding="utf-8")
    return o


def release_ids(release=None):
    """The record ids of the current dashboard release (dashboard/config.json), or of the one named."""
    rel = release or json.loads((ROOT / "dashboard" / "data" / "config.json").read_text(encoding="utf-8"))["release"]
    st = json.loads((ROOT / "dashboard" / "data" / rel / "studies.json").read_text(encoding="utf-8"))["studies"]
    ids = list(st) if isinstance(st, dict) else [s.get("rid") or s.get("record_id") for s in st]
    return rel, sorted(i for i in ids if i)


def draw(n, seed, release=None):
    """A seeded draw of n release papers with a text layer: the paper set of the first human rating rounds."""
    rel, ids = release_ids(release)
    order = list(ids); random.Random(seed).shuffle(order)
    chosen, skipped = [], []
    for rid in order:
        if len(chosen) >= n:
            break
        try:
            text, _, _ = user_text(rid)
            if not readable(text.split("## The paper", 1)[-1][:20000], floor=0.3):      # the methods, not the appendix tables
                skipped.append((rid, "unreadable text layer")); continue
            chosen.append(rid)
        except Exception as e:                                   # noqa: BLE001
            skipped.append((rid, str(e)[:60]))
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / f"draw_{seed}.csv"
    with p.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["record_id", "order", "seed", "release", "drawn_at"])
        for k, rid in enumerate(chosen, 1):
            w.writerow([rid, k, seed, rel, time.strftime("%Y-%m-%d")])
    print(f"{len(chosen)} papers drawn from the {len(ids)} of {rel} (seed {seed}) -> {p.relative_to(ROOT)}"
          + (f"; skipped: {', '.join(f'{r} ({why})' for r, why in skipped)}" if skipped else ""))
    return p


def read_ids(path):
    p = Path(path); txt = p.read_text(encoding="utf-8")
    if p.suffix == ".csv":
        return [r["record_id"] for r in csv.DictReader(txt.splitlines()) if r.get("record_id")]
    return [x for x in txt.split() if x]


def preview():
    files = sorted(OUT.glob("*.json"))
    lines = ["# Neutral task cards — preview", "", f"{len(files)} papers; written by `scripts/extraction/task_card.py` ({time.strftime('%d %b %Y')}). "
             "Each card: the task, what was done, who did it, and verified passages from the paper; no dimension labels, no scores.", ""]
    for f in files:
        o = json.loads(f.read_text(encoding="utf-8"))
        lines += [f"## {o['title']}  `{o['record_id']}`", ""]
        for c in o["cards"]:
            lines += [f"### {c['task_id']} · {c['name']}", "", f"**What was done.** {c['what_was_done']}", "", f"**Who did it.** {c['who_did_it']}", ""]
            lines += [f"- (p. {p['page']}) “{p['text']}”" for p in c["passages"]] + [""]
        if o["flags"]:
            lines += ["Flags: " + "; ".join(o["flags"]), ""]
    (OUT / "preview.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(files)} papers -> {(OUT / 'preview.md').relative_to(ROOT)}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append", default=[])
    ap.add_argument("--ids")
    ap.add_argument("--show")
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--draw", type=int, help="draw this many release papers (seeded) and write their cards")
    ap.add_argument("--seed", type=int, default=20261124)
    ap.add_argument("--release")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--batch", help="collect the papers whose card call is not cached and submit them as one batch job (batch.py --collect NAME, then run again without --batch)")
    a = ap.parse_args()
    if a.show:
        text, tasks, report = user_text(a.show)
        print(text); print(f"\n[{len(tasks)} tasks; {len(text)} characters; {report.get('mode')}]", file=sys.stderr); return 0
    if a.preview:
        preview(); return 0
    ids = list(a.rid) + (read_ids(a.ids) if a.ids else [])
    if a.draw:
        ids += read_ids(draw(a.draw, a.seed, a.release))
    ids = list(dict.fromkeys(ids))
    if not ids:
        ap.error("--rid, --ids, --draw, --show or --preview")
    print(f"task cards, prompt {prompt_hash()}; {len(ids)} paper(s), one call each (about $0.05 to $0.15 a paper)")
    if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
        return 1
    if a.batch:                                     # one request per paper whose call the cache lacks; the cards are written by the next ordinary run
        col = B.Collector()
        for rid in ids:
            try:
                text, _, _ = user_text(rid)
            except Exception as e:                       # noqa: BLE001
                print(f"{rid}: no text ({str(e)[:80]})"); continue
            sdir = STORE / f"task_card_{prompt_hash()}_{MODEL}"; sdir.mkdir(parents=True, exist_ok=True)
            cached_call(Cache(sdir / f"{rid}.jsonl"), col, f"card:{prompt_hash()}:{hashlib.sha256(text.encode()).hexdigest()[:8]}", PROMPT, text, SCHEMA, model=MODEL, max_tokens=12000)
        B.submit(col, MODEL, a.batch)
        return 0
    client = make_client()

    def work(rid):
        try:
            return run(rid, client)
        except Exception as e:                                   # noqa: BLE001
            return {"record_id": rid, "error": str(e)[:200]}

    total = 0.0
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for k, f in enumerate(as_completed([ex.submit(work, rid) for rid in ids]), 1):
            o = f.result()
            if "error" in o:
                print(f"[{k}/{len(ids)}] {o['record_id']} error: {o['error']}"); continue
            total += o["cost"]
            print(f"[{k}/{len(ids)}] {o['record_id']} {len(o['cards'])} cards, {sum(len(c['passages']) for c in o['cards'])} passages verified, ${o['cost']:.2f}"
                  + (f"; flags: {'; '.join(o['flags'][:3])}" if o["flags"] else ""), flush=True)
    print(f"total ${total:.2f}")
    preview()
    return 0


if __name__ == "__main__":
    sys.exit(main())
