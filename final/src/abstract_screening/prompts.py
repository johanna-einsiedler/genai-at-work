#!/usr/bin/env python3
"""Versioned prompt files for the screener.

    python3 -m scripts.screening.prompts --init v0      # first version: criteria + empty Guidance
    python3 -m scripts.screening.prompts --list
    python3 -m scripts.screening.prompts --approve v3 --by "JE"   # a human read it in full

A prompt file (screening/abstract/prompts/<version>.md) has three blocks:

    fixed      screening/criteria.md, verbatim. The human protocol. The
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

from ..paths import CRITERIA_FILE  # noqa: E402
from .common import SCREEN, TIERS  # noqa: E402

CRITERIA = CRITERIA_FILE
PROMPTS = SCREEN / "prompts"
LOG = PROMPTS / "versions.jsonl"

OUTPUT_BLOCK = """## Output

Answer every criterion of every tier, each as "true" (met), "false" (clearly not met
from the title and abstract) or "unclear" (the text does not let you decide; unclear
keeps the paper in). Answer the T2 and T3 criteria even when the paper is plainly a T1
experiment, and the T1 criteria even when it is plainly an exposure or labour-market
paper.

t1_n: the analytic sample of human participants, as an integer; -1 if not stated.
Do not decide a tier or an exclusion code; both are derived in code from your answers.
rationale: one or two sentences.
"""

OUTPUT_BLOCK_T1 = """## Output

Answer each of the four T1 criteria as "true" (met), "false" (clearly not met from the
title and abstract) or "unclear" (the text does not let you decide; unclear keeps the
paper in).

t1_n: the analytic sample of human participants, as an integer; -1 if not stated.
Do not decide inclusion or an exclusion code; both are derived in code from your answers.
rationale: one or two sentences.
"""

OUTPUT_BLOCK_T3 = """## Output

Answer each of the four T3 criteria as "true" (met), "false" (clearly not met from the
title and abstract) or "unclear" (the text does not let you decide; unclear keeps the
paper in).

Do not decide inclusion or an exclusion code; both are derived in code from your answers.
rationale: one or two sentences.
"""

_BLOCK = re.compile(r"<!-- (fixed|guidance|output):begin -->\n(.*?)\n<!-- \1:end -->", re.S)
_SECTION = re.compile(r"^## .*$", re.M)


def fixed_text(tiers=None):
    """criteria.md, or for a subset of tiers the same text without the other tiers' sections."""
    text = CRITERIA.read_text(encoding="utf-8")
    tiers = list(tiers or TIERS)
    if set(tiers) == set(TIERS):
        return text
    drop = {"T2": "## T2 criteria", "T3": "## T3 criteria"}
    for t, head in drop.items():
        if t in tiers:
            continue
        m = re.search(re.escape(head) + r".*?(?=^## )", text, re.S | re.M)
        if m:
            text = text[:m.start()] + text[m.end():]
    if tiers == ["T3"]:
        # labour-market screening on its own: no T1 criteria, no exclusion codes (the model does
        # not choose codes; the table's codes are T1 ones)
        m = re.search(r"^## Criteria \(judge each separately\).*?(?=^## )", text, re.S | re.M)
        text = text[:m.start()] + text[m.end():]
        m = re.search(r"^## Exclusion codes.*", text, re.S | re.M)
        if m:
            text = text[:m.start()].rstrip() + "\n"
        text = text.replace("Simulations and forecasts with no data, and commentary, are excluded.",
                            "Simulations and forecasts with no data, and commentary, are excluded. Only the T3\n"
                            "criteria are judged in this pass; the T1 criteria are screened separately.")
    if tiers == ["T1"]:
        text = text.replace(
            "A paper is a T1 candidate when criteria 1–4 are met or unclear. A paper that fails T1\n"
            "but fits T2 or T3 is **routed**, not excluded — say which tier it fits. The tiers are\n"
            "screened in one pass over the pooled records, so judge every record against all three.",
            "A paper is a T1 candidate when criteria 1–4 are met or unclear. Only the T1 criteria\n"
            "are judged in this pass; the T2 and T3 criteria are screened separately.")
        text = re.sub(r"^\| `E1[45]_[^\n]*\n", "", text, flags=re.M)
    return text


def output_block(tiers=None):
    tiers = list(tiers or TIERS)
    return OUTPUT_BLOCK_T1 if tiers == ["T1"] else OUTPUT_BLOCK_T3 if tiers == ["T3"] else OUTPUT_BLOCK


def assemble(fixed, guidance, output=OUTPUT_BLOCK):
    return (f"<!-- fixed:begin -->\n{fixed.strip()}\n<!-- fixed:end -->\n\n"
            f"<!-- guidance:begin -->\n{guidance.strip() or '## Guidance'}\n<!-- guidance:end -->\n\n"
            f"<!-- output:begin -->\n{output.strip()}\n<!-- output:end -->\n")


def prompt_tiers(version):
    """The tiers a prompt version screens (from versions.jsonl; all three by default)."""
    for v in versions():
        if v.get("version") == version and v.get("tiers"):
            return list(v["tiers"])
    return list(TIERS)


def load_prompt(version, check=True):
    """{"version", "text", "fixed", "guidance", "output", "tiers"}; raises if fixed != criteria.md
    (check=False reads a version as it was applied, for the record, whatever the criteria say now)."""
    p = PROMPTS / f"{version}.md"
    if not p.exists():
        raise SystemExit(f"no prompt version {version!r} under {PROMPTS}")
    text = p.read_text(encoding="utf-8")
    blocks = {m.group(1): m.group(2) for m in _BLOCK.finditer(text)}
    if set(blocks) != {"fixed", "guidance", "output"}:
        raise SystemExit(f"{p.name}: expected fixed, guidance and output blocks")
    tiers = prompt_tiers(version)
    if check and blocks["fixed"].strip() != fixed_text(tiers).strip():
        raise SystemExit(f"{p.name}: its fixed block differs from criteria.md — the criteria "
                         "changed after this prompt was written; start a new version")
    return {"version": version, "text": text, "tiers": tiers, **blocks}


def prompt_hash(text, extra=""):
    """Short hash of the prompt text plus whatever else shapes the request."""
    return hashlib.sha1((text + extra).encode("utf-8")).hexdigest()[:10]


def write_prompt(version, guidance, parent=None, note="", output=None, tiers=None):
    PROMPTS.mkdir(parents=True, exist_ok=True)
    p = PROMPTS / f"{version}.md"
    if p.exists():
        raise SystemExit(f"{p.name} exists; prompt versions are never overwritten")
    tiers = list(tiers or (prompt_tiers(parent) if parent else TIERS))
    text = assemble(fixed_text(tiers), guidance, output or output_block(tiers))
    p.write_text(text, encoding="utf-8")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"version": version, "hash": prompt_hash(text), "parent": parent,
                            "note": note, "tiers": tiers,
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
    ap.add_argument("--tiers", help="with --init: comma-separated tiers the prompt screens, e.g. T1")
    a = ap.parse_args()
    if a.approve:
        if not a.by:
            ap.error("--approve needs --by <name or initials>")
        approve(a.approve, a.by, a.note)
        print(f"approved {a.approve} by {a.by}")
    if a.init:
        tiers = [x.strip() for x in a.tiers.split(",")] if a.tiers else None
        p = write_prompt(a.init, "", note=f"initial: criteria.md ({','.join(tiers) if tiers else 'all tiers'}) + empty Guidance",
                         tiers=tiers)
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
