#!/usr/bin/env python3
"""The taxonomy page of the dashboard: how the extracted terms map to the higher-level categories.

    python3 -m scripts.dashboard.taxonomy_page

Three mappings, each from the current release (dashboard/data/<config.release>): (a) outcomes as the
papers name them (outcome_name) to the outcome category (finding type) and the measure kind; (b) tasks
as the papers describe them (task_name) to the task label of the taxonomy; (c) subgroup strings of the
result rows to the subgroup categories of scripts/extraction/subgroups.py (labeling/taxonomy/subgroups.json).
Writes dashboard/taxonomy.html, a static page with one table per mapping.
"""
import html
import json
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
ROOT = Path(__file__).resolve().parents[2]
DASH = ROOT / "dashboard"
E = html.escape


def table(path):
    t = json.loads(path.read_text(encoding="utf-8"))
    cols = [c["name"] for c in t["columns"]]
    opts = {c["name"]: {o["value"]: o.get("label", o["value"]) for o in (c.get("options") or [])} for c in t["columns"]}
    rows = [dict(zip(cols, r["v"])) for r in t["rows"]]
    return rows, opts


def lab(opts, col, v):
    if v in (None, ""):
        return "—"
    s = str(v)
    if s in opts.get(col, {}):
        return opts[col][s]
    return s.replace("other: ", "other: ").replace("_", " ")


def cut(s, n):
    return s if len(s) <= n else s[:n] + "…"


def section(title, lead, head, rows):
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f"<h2>{E(title)}</h2><p class='lead'>{lead}</p><div class='tablewrap'><table><thead><tr>"
            + "".join(f"<th>{E(h)}</th>" for h in head) + f"</tr></thead><tbody>{body}</tbody></table></div>")


def main() -> int:
    cfg = json.loads((DASH / "data" / "config.json").read_text())
    rel = DASH / "data" / cfg["release"]
    outs, oopt = table(rel / "tables" / "outcomes.json")
    ents, eopt = table(rel / "tables" / "entries.json")
    res, ropt = table(rel / "tables" / "results.json")
    # the quote behind a cell (evidence.json: cells[unit][row][column] -> item indices), and the paper's record id (studies.json by title)
    ev = json.loads((rel / "evidence.json").read_text(encoding="utf-8"))
    items, cells = ev.get("items") or [], ev.get("cells") or {}
    def quote_of(unit, i, cols):
        c = (cells.get(unit) or {}).get(str(i)) or {}
        for col in cols:
            for k in (c.get(col) or {}).get("i") or []:
                it = items[k] if k < len(items) else {}
                txt = it.get("text") or it.get("quote") or it.get("snippet") or ""
                if txt:
                    return txt[:300], it.get("page")
        return "", None
    studies = json.loads((rel / "studies.json").read_text(encoding="utf-8")).get("studies") or {}
    rid_of = {v.get("title"): k for k, v in studies.items()}
    def ref(unit, i, r, cols):
        q, pg = quote_of(unit, i, cols)
        return {"rid": rid_of.get(r.get("_title")), "study": r.get("_study") or "", "quote": q, "page": pg}
    def merge_refs(refs):
        seen, out = set(), []
        for x in refs:
            if x["study"] in seen:
                continue
            seen.add(x["study"]); out.append(x)
        return out[:12]
    # (a) outcomes: outcome_name → finding type / measure kind, with the studies
    a = defaultdict(lambda: {"studies": set(), "n": 0, "units": set(), "refs": []})
    for i, r in enumerate(outs):
        k = (str(r.get("outcome_name") or "").strip().lower(), str(r.get("outcome_finding") or ""), str(r.get("outcome_type") or ""))
        a[k]["studies"].add(r["_study"]); a[k]["n"] += 1
        a[k]["refs"].append(ref("outcomes", i, r, ["outcome_name", "how_measured", "outcome_unit"]))
        if r.get("outcome_unit"):
            a[k]["units"].add(str(r["outcome_unit"]))
    arows = sorted(a.items(), key=lambda kv: (kv[0][1], -len(kv[1]["studies"]), kv[0][0]))
    sec_a = section("a · Outcomes as extracted → outcome categories",
                    f"{len(a)} distinct outcome names across {len(outs)} outcome rows, each with the outcome category (finding type) and the measure kind the extraction assigned. Grouped by category.",
                    ["outcome as named in the paper", "outcome category", "measure kind", "unit(s)", "studies", "rows"],
                    [[E(k[0] or "—"), E(lab(oopt, "outcome_finding", k[1])), E(lab(oopt, "outcome_type", k[2])), E(", ".join(sorted(v["units"]))[:60]), E(cut("; ".join(sorted(v["studies"])), 120)), str(v["n"])] for k, v in arows])
    # (b) tasks: task_name → task_label; the labels of 26 Nov 2026 from the task_types sidecar where it has the task (single tasks
    # their label, bundles and general work their own groups, entries that are no task "Not a task"), else the release's label
    tt = json.loads((rel / "task_types.json").read_text(encoding="utf-8")) if (rel / "task_types.json").exists() else {}
    groups = {"bundle": "Bundle of tasks", "general_work": "General work", "not_a_task": "Not a task"}
    if tt.get("tasks"):
        eopt["task_label"] = {**eopt.get("task_label", {}), **(tt.get("labels") or {}), **groups}
        types = set(tt.get("task_types") or [])
        for r in ents:
            x = tt["tasks"].get(f"{rid_of.get(r.get('_title'))}|{r.get('task_id')}")
            if x and x.get("entry_type"):
                r["task_label"] = x.get("task_label") or (x["entry_type"] if x["entry_type"] in ("bundle", "general_work") else "other" if x["entry_type"] in types else "not_a_task")
                r["_kind"] = (tt.get("entry_types") or {}).get(x["entry_type"], x["entry_type"])
                r["_parts"] = ", ".join((tt.get("labels") or {}).get(c, c) for c in x.get("components") or [])
                r["_what"] = x.get("description") or ""; r["_why"] = x.get("reason") or ""; r["_quotes"] = x.get("quotes") or []
    tail = {"bundle": 1, "general_work": 2, "other": 3, "not_a_task": 4}
    b = defaultdict(list)
    for i, r in enumerate(ents):
        r["_ref"] = ref("entries", i, r, ["task_name", "task_label"])
        b[str(r.get("task_label") or "")].append(r)
    bl = sorted(b.items(), key=lambda kv: (tail.get(kv[0], 3 if kv[0].startswith("other") else 0), -len(kv[1]), kv[0]))
    brows = []
    for k, rs in bl:
        for r in sorted(rs, key=lambda r: r["_study"]):
            note = r.get("_parts") if k in ("bundle", "general_work") else (r.get("_kind") if k == "not_a_task" else "")
            brows.append([E(lab(eopt, "task_label", k)), E(str(r.get("task_name") or "")), E(note or "—"), E(str(r.get("_study") or "")), E(lab(eopt, "soc_major_group", r.get("soc_major_group")))])
    sec_b = section("b · Tasks as extracted → task labels",
                    f"{len(ents)} entries under {len(b)} groups. The label rests on the task's card (what people did, who did it, the paper's sentence, "
                    "what was measured, the task's complexity notes and the paper's other entries), not on the one passage shown; the tree's tooltip gives "
                    "the description, the model's reason and every passage the task carries. Each entry is first given a task type: a single task takes one of the twelve labels "
                    "(team_notes/task_labels.md, 26 Nov 2026); a bundle of tasks or general work lists the labels of its parts; an entry that is no "
                    "work task (a survey or test, the AI's own output, a programme or market result, a step of another entry) is grouped as Not a task "
                    "with its kind.",
                    ["task label or group", "task as named in the paper", "parts or kind", "study", "occupation (SOC)"], brows)
    # (c) subgroups: string → category
    sp = ROOT / "labeling" / "taxonomy" / "subgroups.json"
    sub = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}
    cstud, crefs, crow = defaultdict(set), defaultdict(list), defaultdict(int)
    for i, r in enumerate(res):
        s = str(r.get("subgroup") or "").strip()
        if s:
            cstud[s].add(r["_study"]); crow[s] += 1
            if len(crefs[s]) < 40:
                crefs[s].append(ref("results", i, r, ["subgroup", "effect_value", "mean"]))
    crows = sorted(sub.items(), key=lambda kv: (kv[1]["category"] == "other", kv[1]["category"], kv[1].get("kind", ""), kv[0]))
    sec_c = section("c · Subgroup strings → subgroup categories",
                    f"{len(sub)} distinct subgroup strings of the result rows, mapped by one model call to {len({v['category'] for v in sub.values()})} categories (scripts/extraction/subgroups.py; a string that contrasts two levels is marked as a contrast). The mapping is a layer over the rows; nothing in the record changes.",
                    ["subgroup string", "category", "kind", "why", "studies", "rows"],
                    [[E(s), E(v["category"].replace("_", " ")), E(v.get("kind", "")), E(v.get("note", "")), E(cut("; ".join(sorted(cstud.get(s, set()))), 100)), str(crow.get(s, 0))] for s, v in crows])
    # the hierarchies for the tree (js/taxonomy.js): root → category → term, with counts
    def node(name, children=None, **kw):
        d = {"name": name, **kw}
        if children is not None:
            d["children"] = children
        return d
    o_cat = defaultdict(list)
    for k, v in arows:
        o_cat[lab(oopt, "outcome_finding", k[1])].append(node(k[0] or "—", n=v["n"], studies=len(v["studies"]), _studies=set(v["studies"]), detail=f"{lab(oopt, 'outcome_type', k[2])}; {', '.join(sorted(v['units']))[:40]}", refs=merge_refs(v["refs"])))
    t_cat = defaultdict(list)
    for k, rs in bl:
        for r in rs:
            extra = r.get("_parts") if k in ("bundle", "general_work") else (r.get("_kind") if k == "not_a_task" else "")
            qs = [{"rid": r["_ref"]["rid"], "study": r["_ref"]["study"], "quote": q["text"], "page": q.get("page"), "for": ", ".join(q.get("for") or [])} for q in r.get("_quotes") or []]
            t_cat[lab(eopt, "task_label", k)].append(node(str(r.get("task_name") or "")[:70], n=1, studies=1, detail=str(r.get("_study") or ""), refs=qs or [r["_ref"]],
                                                           **({"parts": extra} if extra else {}), **({"what": r["_what"]} if r.get("_what") else {}), **({"why": r["_why"]} if r.get("_why") else {})))
    s_cat = defaultdict(list)
    for sname, v in crows:
        s_cat[v["category"].replace("_", " ")].append(node(sname, n=crow.get(sname, 0), studies=len(cstud.get(sname, set())), _studies=set(cstud.get(sname, set())), detail=f"{v.get('kind', '')}: {v.get('note', '')}", refs=merge_refs(crefs.get(sname, []))))
    tree = {"outcomes": node("outcomes", [node(c, sorted(ch, key=lambda x: -x["studies"]), n=sum(x["n"] for x in ch), studies=len({})) for c, ch in sorted(o_cat.items(), key=lambda kv: -len(kv[1]))]),
            "tasks": node("tasks", [node(c, ch, n=len(ch)) for c, ch in sorted(t_cat.items(), key=lambda kv: ({"Bundle of tasks": 1, "General work": 2, "Other": 3, "Not a task": 4}.get(kv[0], 3 if kv[0].lower().startswith("other") else 0), -len(kv[1])))]),
            "subgroups": node("subgroups", [node(c, sorted(ch, key=lambda x: -x["n"]), n=sum(x["n"] for x in ch)) for c, ch in sorted(s_cat.items(), key=lambda kv: (kv[0] == "other", -len(kv[1])))])}
    for t in tree.values():
        for c in t["children"]:
            # a category's studies, each counted once (a study with two outcomes or two subgroups of a category is one study)
            c["studies"] = len({x["detail"] for x in c["children"]}) if t["name"] == "tasks" else len(set().union(*[x["_studies"] for x in c["children"]]))
            for x in c["children"]:
                x.pop("_studies", None)
    (rel / "taxonomy.json").write_text(json.dumps(tree, ensure_ascii=False), encoding="utf-8")
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light only">
<meta name="robots" content="noindex, nofollow">
<title>Taxonomies — Generative AI at Work</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet" media="print" onload="this.media=\'all\'">
<link rel="stylesheet" href="css/style.css">
<script src="js/gate.js"></script>
<style>.tax h2{{margin:36px 0 8px}} .tax table{{font-size:13px}} .tax td{{max-width:38ch}} .tax details.table{{margin-top:18px}} .tax .node text{{font:12.5px var(--sans);fill:var(--ink)}} .tax .node.cat text{{font-weight:600;cursor:pointer}} .tax .link{{fill:none;stroke:var(--line);stroke-width:1.2}} .tax .node circle{{stroke:var(--stroke);stroke-width:1}} .tax .leaf-tip{{position:absolute;z-index:30;width:min(430px,86vw);background:var(--paper);border:1px solid var(--stroke);border-radius:10px;padding:10px 14px;box-shadow:0 8px 28px rgba(0,0,0,.14);font-size:13px}} .tax .leaf-tip ul{{margin:6px 0 0;padding-left:16px}} .tax .leaf-tip li{{margin:4px 0}} .tax .lt-name{{font-weight:600}} .tax .lt-detail{{color:var(--muted)}} .tax .lt-q{{color:var(--muted);font-style:italic}} .tax .lt-p{{font-style:normal}} .tax .lt-hint{{color:var(--muted);font-size:11.5px;margin-top:6px}}</style>
</head>
<body class="tax">
<header class="hero small">
  <div class="wrap">
    <div class="eyebrow">A Living Literature Review · AI and Work</div>
    <h1>Taxonomies.</h1>
    <p class="lede">How the terms the extraction took from the papers map to the categories the figures use: outcomes, tasks and subgroups. From release {E(cfg['release'])}.</p>
  </div>
</header>
<nav class="topnav wrap" aria-label="Pages">
  <span class="brand">metalens · evidence</span>
  <a href="index.html">Home</a><a href="analysis.html">Analysis</a><a href="adoption.html">Adoption</a><a href="papers.html">Studies</a><a href="taxonomy.html">Taxonomies</a><a href="about.html">About</a><a href="methods.html">Methods</a><a href="suggest.html">Feedback</a><a class="nav-cta" href="https://docs.google.com/forms/d/e/1FAIpQLSfe2PfUypnz-4T6mcht0BbQNWQiSBR8vNxnSIuf0DulX8NbUg/viewform" target="_blank" rel="noopener">Sign up for updates</a>
</nav>
<main><section><div class="wrap">
<div class="controls" id="tax-controls"><button class="seg on" data-tax="outcomes">Outcomes</button><button class="seg" data-tax="tasks">Tasks</button><button class="seg" data-tax="subgroups">Subgroups</button></div>
<p class="lead" id="tax-lead"></p>
<div class="card" id="tree"></div>
<details class="table"><summary>The three mappings as tables</summary>
{sec_a}
{sec_b}
{sec_c}
</details>
</div></section></main>
<script src="lib/d3.v7.min.js"></script>
<script type="module" src="js/taxonomy.js"></script>
</body>
</html>
"""
    (DASH / "taxonomy.html").write_text(page, encoding="utf-8")
    print(f"taxonomy.html: {len(a)} outcome names, {len(ents)} tasks under {len(b)} labels, {len(sub)} subgroup strings")
    return 0


if __name__ == "__main__":
    sys.exit(main())
