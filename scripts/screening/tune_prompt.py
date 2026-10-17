#!/usr/bin/env python3
"""Prompt improvement loop: an agent rewrites the Guidance block, a held-out part picks.

    python3 -m scripts.screening.tune_prompt --start v0 [--runs 5 --max-iter 15 --patience 5]
    python3 -m scripts.screening.tune_prompt --start v0 --mock          # no API, exercises the loop
    python3 -m scripts.screening.tune_prompt --start f0 --stage fulltext

Each round:
  1. Screen the tuning set (tune_seen + tune_dev) with the current prompt
     (5 runs per abstract; one run per paper at full text). Runs are cached, so
     a round that changes nothing costs nothing.
  2. Score the prompt on tune_dev, which the agent never sees:
       primary    reference includes the model would exclude (lost_total; lower is better)
       secondary  mean per-criterion agreement with the reference labels
  3. Stop when the dev score has not improved for --patience rounds, or after
     --max-iter rounds. The best dev prompt is recorded in tuning/best.json;
     the test split is scored afterwards, once, by evaluate.py.
  4. Otherwise show the agent the tune_seen records — title, abstract, the
     model's answers per run, the reference labels, and which cells lost a paper
     (reference true, model false) or cost a full-text read (model unclear
     where the reference decided) — and ask for a revised Guidance block.
     The agent may rewrite explanations and examples only; the criteria are
     fixed, and it is told that a wrong "false" loses a paper for good while a
     wrong "unclear" costs one full-text read.

Every prompt version is written by prompts.write_prompt with its hash and parent;
tuning/tuning_log.jsonl keeps the per-round scores and tuning/iter_<i>_agent.json
the agent's input summary and output.
"""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import (ALL_CRITERIA, CRITERIA, SCREEN, TIERS, load_pool, load_reference,  # noqa: E402
                     load_sample, read_csv, reference_agg, write_jsonl)
from .evaluate import load_decisions, metrics  # noqa: E402
from .llm_screen import MODEL, screen, select  # noqa: E402
from .prompts import CRITERIA as CRITERIA_FILE, load_prompt, next_version, write_prompt  # noqa: E402
from .prompts import versions as load_versions  # noqa: E402

TUNING = SCREEN / "tuning"
AGENT_MODEL = MODEL
AGENT_SYSTEM = """You improve the system prompt of a literature screener for a systematic review.

The prompt has three blocks. The CRITERIA block is the review protocol: you may not change,
restate, shorten or weaken it, and you may not copy its sentences into your text. The OUTPUT
block is fixed. You rewrite only the GUIDANCE block: clarifications, boundary cases and short
examples that help the model apply the criteria the way the human reference labels do.

Costs are not symmetric. A wrong "false" removes a paper from the review for good. A wrong
"unclear" only costs one full-text read. A wrong "true" costs a full-text read as well. So:
prefer guidance that turns wrong "false" answers into "unclear" or "true", and only then
guidance that turns needless "unclear" answers into decided ones. Do not add rules that fit
single records; add rules that generalise. Keep the Guidance block under 6,000 characters,
written as a "## Guidance" section in Markdown.

The reference labels come from two human coders and an adjudication meeting. Coders stop at
the first unmet criterion of a tier, so a reference "-" after a false means "not assessed",
not "unknown". Lines starting with HUMANS: say where the two coders disagreed, why
(slip, ambiguous abstract, boundary case, different reading, stop order), and the rationale
or general rule the meeting settled on. A boundary case or a general rule is the best
material for guidance; a slip or an ambiguous abstract is not worth a rule.

When an OPTIMISATION HISTORY section is present, it lists every prompt version tried so far
with its change summary and two whole-sample scores: on the records shown to you ("seen") and on
a held-out set you never see ("held-out"). The held-out score decides which version is kept; a
version that raises the seen score and lowers the held-out score has overfitted the examples.
Use the history the way an optimiser uses its trajectory: do not repeat edits that did not help
on the held-out set, and prefer general rules over rules that fit the shown records.

Return JSON with two fields: "guidance" (the complete new Guidance block, starting with
"## Guidance") and "change_summary" (two or three sentences on what you changed and why)."""
AGENT_SCHEMA = {"type": "object",
                "properties": {"guidance": {"type": "string"}, "change_summary": {"type": "string"}},
                "required": ["guidance", "change_summary"], "additionalProperties": False}
LETTER = {"true": "T", "false": "F", "unclear": "U", None: "-"}


def _flags(dec, ref):
    out = []
    for c in ALL_CRITERIA:
        if c not in dec["agg"]:
            continue
        r, m = ref.get(c), dec["agg"].get(c)
        if r == "true" and m == "false":
            out.append(f"LOST {c}")
        elif r in ("true", "false") and m == "unclear":
            out.append(f"COST {c}")
        elif r == "false" and m == "true":
            out.append(f"KEPT {c}")
    return out


def adjudication_extra(ids):
    """HUMANS: lines per record from adjudication.csv — tuning records only, never dev or test."""
    p = SCREEN / "adjudication.csv"
    if not p.exists():
        return {}
    out = {}
    for r in read_csv(p):
        if r["record_id"] not in ids or r.get("split") != "tune_seen":
            continue
        bits = []
        if r.get("reasons"):
            bits.append("coders disagreed on " + ", ".join(
                f"{c} ({v.replace('=', ' ')})" for c, v in (x.split("=", 1) for x in r["reasons"].split("|"))))
        elif r.get("category") in ("verdict", "reason"):
            bits.append("coders disagreed (" + r["category"] + ")")
        if r.get("rationale"):
            bits.append("rationale: " + r["rationale"])
        if r.get("guidance"):
            bits.append("general rule: " + r["guidance"])
        if bits:
            out[r["record_id"]] = "HUMANS: " + "; ".join(bits)
    return out


def history_section(history, best_version):
    """OPRO-style trajectory: every version so far with whole-sample scores, no record-level data."""
    if not history:
        return []
    lines = ["=== OPTIMISATION HISTORY (whole-sample scores; the held-out set is never shown) ==="]
    seen_versions = set()
    for h in history:
        if h["version"] in seen_versions:
            continue
        seen_versions.add(h["version"])
        lines.append(f"{h['version']}{' (current best)' if h['version'] == best_version else ''}"
                     f"{' [earlier run]' if h.get('earlier_run') else ''}: "
                     f"seen agreement {h['seen']['mean_agreement']:.3f}, seen includes lost {h['seen']['lost_total']}; "
                     f"held-out agreement {h['dev']['mean_agreement']:.3f}, held-out includes lost {h['dev']['lost_total']}"
                     + (f" — change: {h['change_summary']}" if h.get('change_summary') else ""))
    return lines + [""]


def agent_payload(prompt, records, decisions, reference, extra=None, history=None, best_version=None):
    """What the agent sees: fixed criteria, the Guidance to improve, the trajectory, and the seen records."""
    parts = ["=== CRITERIA (fixed; read only) ===", prompt["fixed"], "",
             "=== CURRENT GUIDANCE (rewrite this) ===", prompt["guidance"], "",
             "=== OUTPUT RULES (fixed) ===", prompt["output"], "",
             *history_section(history, best_version),
             f"=== TUNING RECORDS ({len(records)}) ===",
             "Per criterion: the model's answer in each run (T/F/U), then the reference label "
             "(- = not assessed by the coders: they stop at the first false of a tier).",
             "Flags: LOST = reference true, model false (a paper lost); COST = reference decided, "
             "model unclear (a needless full-text read); KEPT = reference false, model true.", ""]
    for rec in records:
        rid = rec["record_id"]
        dec, ref = decisions.get(rid), reference_agg(reference[rid])
        parts.append(f"--- {rid}: {rec.get('title') or ''}")
        parts.append((rec.get("abstract") or "(no abstract)")[:1500])
        if dec:
            assessed = [t for t in TIERS if t in dec["decision"]["verdicts"]]
            for t in assessed:
                cells = [f"{c}: {''.join(LETTER.get(v) for v in dec['per_run'].get(c, []))}"
                         f"/{LETTER.get(ref.get(c))}" for c in CRITERIA[t]]
                parts.append(f"{t}  " + "  ".join(cells))
            parts.append("reference: " + ", ".join(
                f"{c}={LETTER.get(ref.get(c))}" for t in assessed for c in CRITERIA[t]))
            fl = _flags(dec, ref)
            if fl:
                parts.append("FLAGS: " + "; ".join(fl))
            if extra and extra.get(rid):
                parts.append(extra[rid])
        else:
            parts.append("(no model decision)")
        parts.append("")
    return "\n".join(parts)


def call_agent_cli(payload, model=AGENT_MODEL):
    """The improvement agent through the Claude Code CLI (the subscription), no tools, JSON output."""
    import subprocess
    deny = ("Bash,Read,Edit,Write,MultiEdit,Glob,Grep,LS,WebFetch,WebSearch,Agent,Task,NotebookEdit,"
            "NotebookRead,TodoWrite,Skill")
    cmd = ["claude", "-p", "--model", model, "--output-format", "json", "--json-schema",
           json.dumps(AGENT_SCHEMA), "--system-prompt", AGENT_SYSTEM, "--no-session-persistence",
           "--disallowedTools", deny, "--max-turns", "6"]
    r = subprocess.run(cmd, input=payload, capture_output=True, text=True, timeout=3600)
    try:
        d = json.loads(r.stdout)
    except json.JSONDecodeError:
        raise SystemExit(f"claude CLI returned no JSON (rc {r.returncode}): {r.stderr[:300]} {r.stdout[:300]}")
    if d.get("is_error") or not d.get("structured_output"):
        raise SystemExit(f"claude CLI: {d.get('subtype')} {str(d.get('result'))[:300]}")
    if d.get("permission_denials"):
        print(f"   agent tried to use tools, denied: {len(d['permission_denials'])}", file=sys.stderr)
    usage = {"models": list((d.get("modelUsage") or {}).keys()), "cost_usd": d.get("total_cost_usd"),
             **{k: (d.get("usage") or {}).get(k) for k in ("input_tokens", "output_tokens")}}
    return d["structured_output"], usage


def call_agent(payload, model=AGENT_MODEL):
    import anthropic
    client = anthropic.Anthropic(max_retries=5)
    with client.messages.stream(
            model=model, max_tokens=16000,
            system=[{"type": "text", "text": AGENT_SYSTEM, "cache_control": {"type": "ephemeral"}}],
            messages=[{"role": "user", "content": payload}],
            output_config={"effort": "high",
                           "format": {"type": "json_schema", "schema": AGENT_SCHEMA}}) as s:
        msg = s.get_final_message()
    text = next((b.text for b in msg.content if b.type == "text"), "")
    return json.loads(text), {k: getattr(msg.usage, k, 0) for k in ("input_tokens", "output_tokens")}


def guard(guidance, max_chars=8000):
    """Refuse guidance that is too long or restates the protocol."""
    if len(guidance) > max_chars:
        return f"guidance is {len(guidance):,} characters; the cap is {max_chars:,}"
    crit = CRITERIA_FILE.read_text(encoding="utf-8")
    sentences = [s.strip() for s in crit.replace("\n", " ").split(". ") if len(s.strip()) > 60]
    hits = [s[:60] for s in sentences if s in guidance.replace("\n", " ")]
    if hits:
        return "guidance copies protocol sentences: " + " | ".join(hits[:3])
    if not guidance.lstrip().startswith("## Guidance"):
        return "guidance must start with '## Guidance'"
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--start", required=True, help="prompt version to start from, e.g. v0")
    ap.add_argument("--stage", default="abstract", choices=["abstract", "fulltext"])
    ap.add_argument("--runs", type=int, default=5)
    ap.add_argument("--max-iter", type=int, default=15)
    ap.add_argument("--patience", type=int, default=5)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--effort", default="low")
    ap.add_argument("--agent-model", default=AGENT_MODEL)
    ap.add_argument("--agent-backend", default="claude-cli", choices=["claude-cli", "sdk"],
                    help="claude-cli: the Claude Code CLI under the subscription; sdk: the Anthropic API key")
    ap.add_argument("--batch", action="store_true")
    ap.add_argument("--mock", action="store_true", help="no API: mock screener and mock agent")
    ap.add_argument("--tiers", help="comma-separated tiers to tune for, e.g. T1: only records retrieved "
                                    "by these tiers are used and only their verdicts count in the metric")
    ap.add_argument("--no-history", action="store_true", help="do not show the agent the trajectory of versions and scores")
    ap.add_argument("--from-latest", action="store_true", help="improve the latest version each round instead of the best so far")
    a = ap.parse_args()

    if a.stage == "fulltext":
        from . import fulltext_screen as ft
        stage = ft.TuningStage(a)
    else:
        stage = None
    TUNING.mkdir(parents=True, exist_ok=True)
    log_path = TUNING / "tuning_log.jsonl"
    sample, reference = stage.sample_and_reference() if stage else (load_sample(), load_reference())
    if not reference:
        raise SystemExit("no labels_reference.csv yet; run adjudicate.py first")
    tiers = [x.strip() for x in a.tiers.split(",")] if a.tiers else None
    in_tiers = (lambda r: not tiers or any(t in (r.get("tiers") or "").split("|") for t in tiers))
    seen_ids = {rid for rid, r in sample.items() if r["split"] == "tune_seen" and rid in reference and in_tiers(r)}
    dev_ids = {rid for rid, r in sample.items() if r["split"] == "tune_dev" and rid in reference and in_tiers(r)}
    print(f"tuning{' for ' + ','.join(tiers) if tiers else ''}: {len(seen_ids)} seen records (shown to the "
          f"agent), {len(dev_ids)} dev records (held out); start {a.start}, max {a.max_iter} rounds, "
          f"patience {a.patience}")

    version, best, since_best = a.start, None, 0
    history = []
    change_summary = {}
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M")
    prefix = "f" if stage else re.sub(r"\d+$", "", a.start) or "v"
    if not a.no_history and log_path.exists():        # earlier runs of the same series: the agent sees them too
        notes = {v["version"]: v.get("note", "") for v in load_versions() if v.get("version")}
        for l in log_path.open():
            e = json.loads(l)
            if e.get("stage") == a.stage and (e.get("tiers") or None) == tiers and e["version"].startswith(prefix) \
                    and e["version"] not in {h["version"] for h in history}:
                e["change_summary"] = re.sub(r"^round \d+: ", "", notes.get(e["version"], ""))[:300]
                e["earlier_run"] = True
                history.append(e)
        if history:
            print(f"history seeded with {len(history)} versions from earlier runs")
    for it in range(1, a.max_iter + 1):
        prompt = load_prompt(version)
        if stage:
            decisions = stage.screen_and_decide(prompt, sorted(seen_ids | dev_ids))
        else:
            pool = load_pool()
            records = [pool[rid] for rid in sorted(seen_ids | dev_ids) if rid in pool]
            store = screen(records, prompt, runs=a.runs, model=a.model, effort=a.effort,
                           batch=a.batch, mock=a.mock, log=lambda s: print("   " + s))
            decisions = load_decisions(store.dir)
        dev = metrics(decisions, {r: reference[r] for r in dev_ids}, sample, tiers)
        seen = metrics(decisions, {r: reference[r] for r in seen_ids}, sample, tiers)
        key = (dev["lost_total"], -round(dev["mean_agreement"], 4))
        improved = best is None or key < best["key"]
        entry = {"iter": it, "version": version, "stage": a.stage, "tiers": tiers,
                 "dev": {"lost_total": dev["lost_total"], "lost_records": dev["record"]["lost_records"],
                         "mean_agreement": dev["mean_agreement"]},
                 "seen": {"lost_total": seen["lost_total"], "mean_agreement": seen["mean_agreement"]},
                 "improved": improved,
                 "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        entry["change_summary"] = change_summary.get(version, "")
        history.append(entry)
        with log_path.open("a") as f:
            f.write(json.dumps(entry) + "\n")
        print(f"round {it}: {version}  dev lost={dev['lost_total']} agreement={dev['mean_agreement']:.3f}"
              f"  seen lost={seen['lost_total']} agreement={seen['mean_agreement']:.3f}"
              f"{'  <- best' if improved else ''}")
        if improved:
            best, since_best = {"version": version, "key": key, "dev": entry["dev"], "iter": it}, 0
        else:
            since_best += 1
        if since_best >= a.patience:
            print(f"no dev improvement for {a.patience} rounds; stopping")
            break
        if it == a.max_iter:
            print("reached --max-iter; stopping")
            break

        # ask the agent for a new Guidance block
        pool = load_pool()
        seen_records = [pool[rid] for rid in sorted(seen_ids) if rid in pool]
        extra = dict(stage.extra_for_agent(sorted(seen_ids)) if stage else {})
        for rid, line in adjudication_extra(seen_ids).items():
            extra[rid] = (extra.get(rid, "") + "\n" + line).strip()
        base_version = version if a.from_latest else best["version"]
        if base_version != version:                       # improve the best so far, with its own answers
            prompt = load_prompt(base_version)
            if stage:
                decisions = stage.screen_and_decide(prompt, sorted(seen_ids | dev_ids))
            else:
                decisions = load_decisions(screen(records, prompt, runs=a.runs, model=a.model, effort=a.effort,
                                                  batch=a.batch, mock=a.mock, log=lambda s: None).dir)
        payload = agent_payload(prompt, seen_records, decisions, reference, extra,
                                history=None if a.no_history else history, best_version=best["version"])
        if a.mock:
            answer = {"guidance": f"## Guidance\n\nMock guidance, round {it}: no real content.",
                      "change_summary": "mock"}
            usage = {}
        else:
            agent = call_agent_cli if a.agent_backend == "claude-cli" else call_agent
            answer, usage = agent(payload, a.agent_model)
            problem = guard(answer["guidance"])
            if problem:
                print(f"   agent output rejected ({problem}); asking once more")
                answer, usage = agent(payload + f"\n\nYour previous answer was rejected: {problem}. "
                                      "Return a shorter Guidance block that does not restate "
                                      "the criteria.", a.agent_model)
                problem = guard(answer["guidance"])
                if problem:
                    print(f"   rejected again ({problem}); stopping")
                    break
        (TUNING / f"{run_id}_iter_{it}_agent.json").write_text(json.dumps(
            {"iter": it, "from": version, "payload_chars": len(payload), "usage": usage,
             "answer": answer}, indent=1, ensure_ascii=False))
        version = next_version("f" if stage else re.sub(r"\d+$", "", a.start) or "v")
        change_summary[version] = answer["change_summary"][:300]
        write_prompt(version, answer["guidance"], parent=prompt["version"],
                     note=f"round {it}: {answer['change_summary'][:200]}", output=prompt["output"])
        print(f"   wrote prompt {version}")

    best_out = {**best, "key": list(best["key"]), "stage": a.stage,
                "rounds": len(history), "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    (TUNING / f"best_{a.stage}.json").write_text(json.dumps(best_out, indent=1))
    print(f"best prompt: {best['version']} (dev lost={best['dev']['lost_total']}, "
          f"agreement={best['dev']['mean_agreement']:.3f}) -> tuning/best_{a.stage}.json\n"
          f"next: python3 -m scripts.screening.evaluate --prompt {best['version']} --split test   (once)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
