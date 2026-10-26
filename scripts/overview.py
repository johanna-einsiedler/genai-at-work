#!/usr/bin/env python3
"""Build results/overview.md and results/overview.json — one row per paper that
yielded at least one task.

Complements results/summary.md, which is one row per *task*.
"""

import glob
import json
import re
import sys
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.paths import LABELING_ARCHIVE  # noqa: E402
ROOT = LABELING_ARCHIVE
DIMS = ("knowledge_education", "goal_path_specification", "interdependence", "resources_context")


def cite(paper):
    """'Noy & Zhang (2023)' — first author surname, et al. where needed, plus year."""
    authors = paper.get("authors", "") or ""
    # strip parenthetical affiliations, then split on the usual separators
    authors = re.sub(r"\([^)]*\)", "", authors)
    parts = [a.strip() for a in re.split(r",|;| and |&", authors) if a.strip()]
    surnames = []
    for a in parts:
        toks = [t for t in a.split() if t and not t.endswith(".")]
        if toks:
            surnames.append(toks[-1])
    year = paper.get("year", "")
    if not surnames:
        return paper.get("short", "?").split(",")[0]
    if len(surnames) == 1:
        who = surnames[0]
    elif len(surnames) == 2:
        who = f"{surnames[0]} & {surnames[1]}"
    else:
        who = f"{surnames[0]} et al."
    return f"{who} ({year})"


def short_title(paper):
    """'AI Assistance in Legal Analysis' from the curated short field."""
    s = paper.get("short", "")
    # curated form is "Authors (Year), Title"; some entries carry no year paren
    if "), " in s:
        return s.split("), ", 1)[1]
    return s.rsplit(", ", 1)[-1] if ", " in s else s


def short_setting(s):
    """'other (long explanation...)' -> 'other'."""
    return (s or "—").split("(")[0].strip().rstrip(",") or "—"


def headline(task, limit=4):
    """Up to `limit` headline results, one per distinct outcome.

    Taking several distinct outcomes rather than several estimates of the same
    one matters: a paper whose first headline is "novelty -0.140" but whose
    second is "cost $27 vs $2,555" is badly served by the first number alone.
    """
    heads = [r for r in task.get("results", []) if r.get("is_headline")]
    if not heads:
        heads = task.get("results", [])[:1]
    picked, seen = [], set()
    for r in heads:
        key = (r.get("outcome") or "").strip().lower()
        if key in seen:
            continue
        seen.add(key)
        picked.append(
            {
                "outcome": r.get("outcome", "—"),
                "effect": str(r.get("effect", "—")),
                "comparison": (r.get("comparison") or "").strip(),
                "metric": r.get("metric"),
            }
        )
        if len(picked) == limit:
            break
    return (picked[0]["outcome"] if picked else "—"), picked


def collect():
    papers = []
    for f in sorted(glob.glob(str(ROOT / "workspaces" / "*" / "extraction.json"))):
        ws = Path(f).parent
        ext = json.loads(Path(f).read_text())
        if not ext.get("tasks"):
            continue
        # A workspace may be extracted but not yet classified. Render it with
        # null scores rather than crashing — monitoring a run in progress is
        # the entire point of processing the corpus in batches.
        tasks_path = ws / "tasks.json"
        scored = {}
        if tasks_path.exists():
            try:
                scored = {t["task_id"]: t for t in json.loads(tasks_path.read_text())}
            except (json.JSONDecodeError, KeyError, TypeError):
                print(f"  warning: {ws.name}/tasks.json unreadable, scores left null",
                      file=sys.stderr)
        tasks = []
        for t in ext["tasks"]:
            s = scored.get(t["task_id"], {})
            c = s.get("classification", {})
            d = s.get("dimensions", {})
            outcome, key_results = headline(t)
            tasks.append(
                {
                    "task_id": t["task_id"],
                    "name": t["task_name"],
                    "scores": {k: d.get(k, {}).get("score") for k in DIMS},
                    "yes_count": c.get("yes_count"),
                    "label": c.get("label"),
                    "outcome": outcome,
                    "key_results": key_results,
                    "n_results": len(t.get("results", [])),
                    "confidence": t.get("extraction_confidence"),
                    "setting": short_setting(t["task_literal"].get("setting")),
                    "time_allotted": t["task_literal"].get("time_allotted"),
                    "who": t["task_literal"].get("who"),
                }
            )
        papers.append(
            {
                "slug": ws.name,
                "cite": cite(ext["paper"]),
                "title": short_title(ext["paper"]),
                "venue": ext["paper"].get("venue_or_series", ""),
                "year": ext["paper"].get("year"),
                "study_type": ext["paper"].get("study_type") or "—",
                "n": ext["paper"].get("n_participants"),
                "setting": short_setting(ext["tasks"][0]["task_literal"].get("setting")),
                "tasks": tasks,
            }
        )
    # the no-task papers, for completeness
    na = []
    for f in sorted(glob.glob(str(ROOT / "workspaces" / "*" / "extraction.json"))):
        ws = Path(f).parent
        ext = json.loads(Path(f).read_text())
        if ext.get("tasks"):
            continue
        na_reason = ext.get("na_reason") or ""
        reason = na_reason.split(". ")[0] + "." if na_reason.strip() else "—"
        na.append({"slug": ws.name, "cite": cite(ext["paper"]),
                   "title": short_title(ext["paper"]), "reason": reason,
                   "study_type": ext["paper"].get("study_type") or "—"})
    return papers, na


def main():
    papers, na = collect()
    n_tasks = sum(len(p["tasks"]) for p in papers)
    out = [
        "# Paper overview",
        "",
        f"{len(papers)} papers yielding {n_tasks} tasks. {len(na)} further papers assign no task.",
        "",
        "Key results are the first reported headline estimates, one per distinct",
        "outcome - not the authors' own summary of their contribution.",
        "",
        "| Paper | Study | Design | N | Tasks | Complexity | Key results |",
        "|---|---|---|---|---|---|---|",
    ]
    for p in papers:
        labels = [t["label"] for t in p["tasks"]]
        nC, nS = labels.count("Complex"), labels.count("Simple")
        mix = f"{nC} Complex" if not nS else f"{nS} Simple" if not nC else f"{nC}C / {nS}S"
        n = f"{p['n']:,}" if isinstance(p["n"], int) else (p["n"] or "—")
        t0 = p["tasks"][0]
        kr = "<br>".join(
            f"{k['outcome'][:58]}: **{k['effect'][:58]}**" for k in t0["key_results"][:3]
        )
        out.append(
            f"| {p['cite']} | {p['title']} | {p['study_type']} | {n} | {len(p['tasks'])} "
            f"| {mix} | {kr} |"
        )

    out += ["", "## Tasks", "", "Dimensions in order: Knowledge / Goal-path / Interdependence / Resources.", ""]
    for p in papers:
        out.append(f"**{p['cite']}**")
        for t in p["tasks"]:
            marks = "".join({"Yes": "Y", "No": "N"}.get(t["scores"][k], "?") for k in DIMS)
            out.append(f"- {t['name']} — {marks} ({t['yes_count']}/4) **{t['label']}** · {t['n_results']} results")
        out.append("")

    out += ["## Papers with no assigned task", ""]
    for x in na:
        out.append(f"- **{x['cite']}**, {x['title']} ({x['study_type']}) — {x['reason']}")

    (ROOT / "results" / "overview.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    (ROOT / "results" / "overview.json").write_text(
        json.dumps({"papers": papers, "no_task": na}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print("\n".join(out))


if __name__ == "__main__":
    main()
