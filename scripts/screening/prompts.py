#!/usr/bin/env python3
"""Versioned prompt files for the screener.

    python3 -m scripts.screening.prompts --init v0      # first version: criteria + empty Guidance
    python3 -m scripts.screening.prompts --list
    python3 -m scripts.screening.prompts --approve v3 --by "JE"   # a human read it in full

A prompt file (search/screening/prompts/<version>.md) has three blocks:

    fixed      search/screening/criteria.md, verbatim. The human protocol. The
               tuning agent never touches it; load_prompt() refuses a version
               whose fixed block no longer matches criteria.md.
    guidance   clarifications and examples. The only block the prompt-tuning
               agent may rewrite.
    output     how to answer (three-valued answers, recorded fields). Fixed.

Every version is logged in prompts/versions.jsonl with its hash, parent and a
note, so the paper can say which prompt produced which decisions. The prompts
the tuning agent writes are read by the authors before use: --approve records
who read a version and when, and the screener warns before applying an
unapproved version to the pool or scoring it on the test split.
"""

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import SCREEN  # noqa: E402

CRITERIA = SCREEN / "criteria.md"
PROMPTS = SCREEN / "prompts"
LOG = PROMPTS / "versions.jsonl"

OUTPUT_BLOCK = """## Output

Answer every criterion of every tier, each as "true" (met), "false" (clearly not met
from the title and abstract) or "unclear" (the text does not let you decide; unclear
keeps the paper in). Answer the T2 and T3 criteria even when the paper is plainly a T1
experiment, and the T1 criteria even when it is plainly an exposure or labour-market
paper.

t1_n: the analytic sample of human participants, as an integer; -1 if not stated.
participants: who did the task (workers_professionals, students,
online_or_crowd_participants, patients_or_consumers, no_humans, other, unclear).
Do not decide a tier or an exclusion code; both are derived in code from your answers.
rationale: one or two sentences.
"""

_BLOCK = re.compile(r"<!-- (fixed|guidance|output):begin -->\n(.*?)\n<!-- \1:end -->", re.S)


def assemble(fixed, guidance, output=OUTPUT_BLOCK):
    return (f"<!-- fixed:begin -->\n{fixed.strip()}\n<!-- fixed:end -->\n\n"
            f"<!-- guidance:begin -->\n{guidance.strip() or '## Guidance'}\n<!-- guidance:end -->\n\n"
            f"<!-- output:begin -->\n{output.strip()}\n<!-- output:end -->\n")


def load_prompt(version):
    """{"version", "text", "fixed", "guidance", "output"}; raises if fixed != criteria.md."""
    p = PROMPTS / f"{version}.md"
    if not p.exists():
        raise SystemExit(f"no prompt version {version!r} under {PROMPTS}")
    text = p.read_text(encoding="utf-8")
    blocks = {m.group(1): m.group(2) for m in _BLOCK.finditer(text)}
    if set(blocks) != {"fixed", "guidance", "output"}:
        raise SystemExit(f"{p.name}: expected fixed, guidance and output blocks")
    if blocks["fixed"].strip() != CRITERIA.read_text(encoding="utf-8").strip():
        raise SystemExit(f"{p.name}: its fixed block differs from criteria.md — the criteria "
                         "changed after this prompt was written; start a new version")
    return {"version": version, "text": text, **blocks}


def prompt_hash(text, extra=""):
    """Short hash of the prompt text plus whatever else shapes the request."""
    return hashlib.sha1((text + extra).encode("utf-8")).hexdigest()[:10]


def write_prompt(version, guidance, parent=None, note="", output=OUTPUT_BLOCK):
    PROMPTS.mkdir(parents=True, exist_ok=True)
    p = PROMPTS / f"{version}.md"
    if p.exists():
        raise SystemExit(f"{p.name} exists; prompt versions are never overwritten")
    text = assemble(CRITERIA.read_text(encoding="utf-8"), guidance, output)
    p.write_text(text, encoding="utf-8")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"version": version, "hash": prompt_hash(text), "parent": parent,
                            "note": note,
                            "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
                + "\n")
    return p


def versions():
    return [json.loads(l) for l in LOG.open(encoding="utf-8")] if LOG.exists() else []


def approve(version, by, note=""):
    """Record that a person read this version in full and accepted its Guidance."""
    load_prompt(version)                                   # must exist and match criteria.md
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"version": version, "approved_by": by, "note": note,
                            "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
                + "\n")


def approvals(version):
    return [v for v in versions() if v.get("version") == version and v.get("approved_by")]


def next_version(prefix="v"):
    """Next free number for a prefix: v0, v1, ... for abstracts; f0, f1, ... for full text."""
    nums = [int(m.group(1)) for v in versions()
            for m in [re.match(rf"{prefix}(\d+)$", v["version"])] if m]
    return f"{prefix}{max(nums) + 1 if nums else 0}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--init", metavar="VERSION", help="write the first version (empty Guidance)")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--approve", metavar="VERSION", help="record a human approval of this version")
    ap.add_argument("--by", help="with --approve: who read it")
    ap.add_argument("--note", default="")
    a = ap.parse_args()
    if a.approve:
        if not a.by:
            ap.error("--approve needs --by <name or initials>")
        approve(a.approve, a.by, a.note)
        print(f"approved {a.approve} by {a.by}")
    if a.init:
        p = write_prompt(a.init, "", note="initial: criteria.md + empty Guidance")
        print(f"wrote {p.relative_to(SCREEN.parent.parent) if SCREEN.is_relative_to(SCREEN.parent.parent) else p}")
    if a.list or not (a.init or a.approve):
        for v in versions():
            if v.get("approved_by"):
                print(f"{v['version']:<6} approved by {v['approved_by']} at {v['at']}  {v['note'][:50]}")
            else:
                print(f"{v['version']:<6} {v['hash']}  parent={v['parent'] or '-':<6} {v['note'][:70]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
