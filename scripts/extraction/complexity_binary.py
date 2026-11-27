#!/usr/bin/env python3
"""A binary complexity label per task from its neutral card (the user, 27 Nov 2026): the model reads the card (the task, what
was done, who did it, the verified passages; nothing of a model's reading) and the rubric (labeling/complexity_rubric.md),
scores the four dimensions yes or no and calls the task complex when at least three are yes (the rubric's rule). Two runs per
card; the label is adopted when both agree, else "split". Meant for the Batch API.

    python3 -m scripts.extraction.complexity_binary --ids FILE --skip FILE --batch NAME --model gemini-4-neon --thinking 16384 --yes
    python3 -m scripts.extraction.batch --collect NAME
    python3 -m scripts.extraction.complexity_binary --ids FILE --skip FILE --model gemini-4-neon --out DIR --yes      # writes labels.json and labels.csv

The card ids come from pairwise.load_cards (--ids, --skip as there). Cached under labeling/llm/complexity_binary_<hash>_<model>/.
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import batch as B  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client  # noqa: E402
from .pairwise import DIMS, card_text, load_cards  # noqa: E402
from ..paths import ROOT  # noqa: E402

STORE = ROOT / "labeling" / "llm"
RUBRIC = ROOT / "labeling" / "complexity_rubric.md"


def rubric_text():
    """The four dimensions' sections of the rubric, without the generated-file comment and the field references."""
    txt = RUBRIC.read_text(encoding="utf-8")
    txt = re.sub(r"<!--.*?-->\n*", "", txt, flags=re.S)
    txt = re.sub(r"\n+Scored from the `\w+` field\.\n", "\n", txt)
    txt = re.sub(r"Each task is scored on four binary.*?marks the sentences each score rests on\.\n", "", txt, flags=re.S)
    txt = re.sub(r"Score from the [^.]+? field\.\s*", "", txt)            # the model reads the card, not the extraction's fields
    txt = txt.replace("# Task complexity rubric\n", "## The rubric\n")
    return re.sub(r"\n{3,}", "\n\n", txt).strip()


PROMPT_HEAD = """# Is this task complex?

You are shown one task card from a study of people working with generative AI: the task, what was done, who did it, and
passages from the paper. Score the task on the four dimensions of the rubric below, yes or no, from the card alone; judge the
task as the people in the study faced it, and do not count the AI tool being studied as a resource. The task is complex when at
least three of the four dimensions are yes.

"""


def prompt():
    return (PROMPT_HEAD + rubric_text() + "\n\nAnswer as JSON: for each dimension its code (`K`, `G`, `I`, `R`) with \"yes\" or \"no\" and `<code>_why` "
            "(one sentence), `complex` (\"yes\" when at least three dimensions are yes, else \"no\"), `confidence` (1 when the card settles every "
            "dimension; 0.5 when one or two are close calls; lower when the card says too little), `reason` (one sentence on the overall call).")


SCHEMA = {"type": "object", "properties": {**{k: {"type": "string"} for code, _, _ in DIMS for k in (code, f"{code}_why")},
                                           "complex": {"type": "string"}, "confidence": {"type": "number"}, "reason": {"type": "string"}},
          "required": [k for code, _, _ in DIMS for k in (code, f"{code}_why")] + ["complex", "confidence", "reason"]}
RUNS = ("r1", "r2")


def phash():
    return hashlib.sha256((prompt() + json.dumps(SCHEMA, sort_keys=True)).encode()).hexdigest()[:10]


def label(cards, client, model, store):
    cache = Cache(store / "calls.jsonl")
    out = {}
    for c in cards:
        runs = {}
        for r in RUNS:
            runs[r] = cached_call(cache, client, f"card:{c['id']}:run={r}", prompt(), card_text(c), SCHEMA, model=model, max_tokens=20000)
        yn = lambda a, k: str(a.get(k, "")).strip().lower()
        votes = [yn(a, "complex") for a in runs.values()]
        # the rubric's rule on the dimensions, in case the answer's own call disagrees with its scores
        rule = ["yes" if sum(yn(a, code) == "yes" for code, _, _ in DIMS) >= 3 else "no" for a in runs.values()]
        adopted = votes[0] if len(set(votes)) == 1 and votes[0] in ("yes", "no") else "split"
        out[c["id"]] = {"study": c["study"], "task": c["name"], "runs": {r: {k: a.get(k) for k in list(SCHEMA["properties"])} for r, a in runs.items()},
                        "complex": adopted, "by_rule": rule, "yes_count": [sum(yn(a, code) == "yes" for code, _, _ in DIMS) for a in runs.values()],
                        "confidence": round(sum(float(a.get("confidence") or 0) for a in runs.values()) / len(runs), 2)}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", required=True); ap.add_argument("--skip"); ap.add_argument("--out"); ap.add_argument("--model", default=MODEL)
    ap.add_argument("--batch"); ap.add_argument("--thinking", type=int); ap.add_argument("--yes", action="store_true")
    a = ap.parse_args(); a.neutral = True
    cards = load_cards(a)
    print(f"{len(cards)} cards, prompt {phash()}, two runs each")
    if not a.yes:
        print("pass --yes to run"); return 0
    store = STORE / f"complexity_binary_{phash()}_{a.model}"; store.mkdir(parents=True, exist_ok=True)
    if a.batch:
        col = B.Collector(); label(cards, col, a.model, store); B.submit(col, a.model, a.batch, thinking_budget=a.thinking); return 0
    out = label(cards, make_client(), a.model, store)
    od = Path(a.out) if a.out else ROOT / "labeling" / "complexity" / f"binary_{a.model}"; od.mkdir(parents=True, exist_ok=True)
    (od / "labels.json").write_text(json.dumps({"prompt": phash(), "model": a.model, "tasks": out}, indent=1, ensure_ascii=False), encoding="utf-8")
    with (od / "labels.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["id", "study", "task", "complex", "yes_r1", "yes_r2", "K_r1", "G_r1", "I_r1", "R_r1", "K_r2", "G_r2", "I_r2", "R_r2", "confidence"])
        for cid, x in out.items():
            w.writerow([cid, x["study"], x["task"], x["complex"], *x["yes_count"], *[x["runs"][r].get(code) for r in RUNS for code, _, _ in DIMS], x["confidence"]])
    c = Counter(x["complex"] for x in out.values())
    print(f"{len(out)} tasks: complex {c['yes']}, not complex {c['no']}, split {c['split']} -> {od / 'labels.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
