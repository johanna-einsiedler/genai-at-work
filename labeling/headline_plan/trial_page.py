"""Build the HTML report of the headline-estimate trial from trial_plan.py's JSON.

    python3 trial_page.py TRIAL.json TREE.png TREE.tex OUT.html
"""
import base64, html, json, sys
from pathlib import Path

TRIAL, TREE_PNG, TREE_TEX, OUT = (Path(a) for a in sys.argv[1:5])
d = json.loads(TRIAL.read_text(encoding="utf-8"))
E = html.escape
ests = {x["estimate_id"]: x for x in d["estimates"]}
outs = {o["outcome_id"]: o for o in d["outcomes"]}
tasks = {t["task_id"]: t for t in d["tasks"]}
arms = {a["arm_id"]: a for a in d["arms"]}
by_est = {e["estimand_id"]: e for e in d["estimands"]}
units = {u["id"]: u for u in d["units"]}
decisions = {x["unit"]: x for x in d["decisions"]}
chains = list(d["chains"])                                # a list: several chains may share a claim id in the files written before 30 Nov 2026
atomic = {a["id"]: a for a in d["atomic_claims"]}
FT = {"productivity_time": "time taken", "productivity_quality": "output quality", "performance_dispersion": "dispersion", "adoption_usage": "adoption or usage",
      "task_shift": "task shift", "output_diversity": "output diversity", "secondary_outcome": "secondary outcome", "skill_split": "skill split",
      "employment_hiring": "employment", "wages_earnings": "earnings", "labor_demand": "labour demand", "other": "other"}


def src(x):
    s = x.get("source") or {}
    parts = [s.get("exhibit"), f"panel {s['panel']}" if s.get("panel") else None, f"col {s['column']}" if s.get("column") else None, f"row {s['row']}" if s.get("row") else None]
    return ", ".join(p for p in parts if p) + (f", p. {s['page']}" if s.get("page") else "")


def est_line(eid):
    x = ests.get(eid)
    if not x:
        return f"<code>{E(eid)}</code> (unknown)"
    eff = x.get("effect_reported") or x.get("effect_value")
    stat = f"{eff} {x.get('effect_units') or ''}".strip() if eff is not None else ", ".join(f"{k} {x[k]}" for k in ("mean_ref", "mean_treat", "n_ref", "n_treat") if x.get(k) is not None)
    return (f"<code>{E(eid)}</code> <span class='role {E(x.get('role') or '')}'>{E(x.get('role') or '')}</span> {E(by_est.get(x['estimand_id'], {}).get('statement', ''))}"
            f" <span class='mut'>— {E(stat)} · {E(x.get('specification') or '')} · {E(src(x))}</span>")


# ------------------------------------------------------------------ the tripartite graph as an inline SVG
def graph_svg():
    T_, U_, A_ = list(tasks), list(units), list(arms)
    rowh, w = 34, 980
    n = max(len(T_), len(U_), len(A_))
    h = rowh * (n + 1) + 20
    xs = {"t": 10, "u": 300, "a": 740}
    ws = {"t": 230, "u": 400, "a": 230}
    def ys(items):
        return {k: 20 + i * ((h - 40) / max(len(items), 1)) for i, k in enumerate(items)}
    yt, yu, ya = ys(T_), ys(U_), ys(A_)
    out = [f"<svg viewBox='0 0 {w} {h}' width='100%' role='img' aria-label='tasks, outcome units and arms'>"]
    for u in d["units"]:
        y = yu[u["id"]] + 12
        out.append(f"<path d='M{xs['t'] + ws['t']},{yt[u['task']] + 12} C {xs['t'] + ws['t'] + 40},{yt[u['task']] + 12} {xs['u'] - 40},{y} {xs['u']},{y}' class='lk'/>")
        for aid in sorted({a for pair in u["arm_pairs"] for a in pair}):
            if aid in ya:
                out.append(f"<path d='M{xs['u'] + ws['u']},{y} C {xs['u'] + ws['u'] + 40},{y} {xs['a'] - 40},{ya[aid] + 12} {xs['a']},{ya[aid] + 12}' class='lk {'ref' if arms[aid].get('is_reference') else ''}'/>")
    for k, y in yt.items():
        out.append(f"<rect x='{xs['t']}' y='{y}' width='{ws['t']}' height='26' rx='6' class='nt'/><text x='{xs['t'] + 8}' y='{y + 17}'>{E(k)} · {E(tasks[k]['name'][:30])}</text>")
    for k, y in yu.items():
        u = units[k]
        meas = ", ".join(outs[o]["measure"][:22] for o in u["outcomes"])
        out.append(f"<rect x='{xs['u']}' y='{y}' width='{ws['u']}' height='26' rx='6' class='nu'/>"
                   f"<text x='{xs['u'] + 8}' y='{y + 17}'>{E(k)} · {E(FT.get(u['category'], u['category']))} <tspan class='mut'>{E(meas[:44])}</tspan></text>")
    for k, y in ya.items():
        a = arms[k]
        out.append(f"<rect x='{xs['a']}' y='{y}' width='{ws['a']}' height='26' rx='6' class='{'nr' if a.get('is_reference') else 'na'}'/>"
                   f"<text x='{xs['a'] + 8}' y='{y + 17}'>{E(k)} · {E(a['label'][:28])}</text>")
    out.append(f"<text x='{xs['t']}' y='12' class='hd'>tasks</text><text x='{xs['u']}' y='12' class='hd'>outcome category × task (measures collapsed)</text><text x='{xs['a']}' y='12' class='hd'>arms (reference arms darker)</text>")
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ sections
def decisions_table():
    rows = []
    for u in d["units"]:
        x = decisions[u["id"]]
        mains = "<br>".join(est_line(e) for e in (x["main"] or [])) or "<span class='mut'>none</span>"
        named = [c for c in chains if c["claim_id"] == (x.get("chain") or "")]
        ch = next((c for c in named if c.get("verified")), named[0] if named else None)
        chip = ("<span class='chip ok'>number verified</span>" if ch and ch.get("verified") else "<span class='chip bad'>number not reproduced</span>" if ch else "")
        agg = "<br>".join(f"<span class='chip agg'>aggregate</span> {E(a)}" for a in x.get("aggregate") or [])
        rows.append(f"<tr><td><b>{E(u['id'])}</b><br><span class='mut'>{E(u['task'])} · {E(', '.join(a + ' vs ' + b for a, b in u['arm_pairs']))}</span></td>"
                    f"<td>{E(FT.get(u['category'], u['category']))}<br><span class='mut'>{E('; '.join(outs[o]['measure'] for o in u['outcomes']))}</span></td>"
                    f"<td>{', '.join(f'<code>{E(c)}</code>' for c in x['claims']) or '<span class=mut>—</span>'}</td>"
                    f"<td>{E(x['branch'] or '')}{(' <span class=mut>' + E(x['note']) + '</span>') if x.get('note') else ''}{('<br>' + agg) if agg else ''}</td>"
                    f"<td>{mains} {chip}</td></tr>")
    return ("<table><thead><tr><th>unit</th><th>outcome category · measures</th><th>claims</th><th>branch of the rule</th><th>main estimate</th></tr></thead><tbody>"
            + "".join(rows) + "</tbody></table>")


def attributes_table():
    rows = []
    for u in d["units"]:
        at = u.get("attributes") or {}
        lvl = f"{at.get('level') or '—'}" + (f" · {at['unit_size']}" if at.get("unit_size") else "")
        q = f"<div class='mut'>p. {at.get('level_page')} {'✓' if at.get('level_check') in ('page', 'near_page', 'other_page', 'elsewhere', 'fragments') else '✗'} “{E(at['level_quote'][:160])}”</div>" if at.get("level_quote") else "<div class='mut'>implied; the study codes " + E(str(at.get('study_unit_of_analysis'))) + "</div>"
        arms_html = "".join(
            f"<div><code>{E(a['arm_id'])}</code> {E(a['label'])}" + (" <span class='chip'>reference</span>" if a.get("is_reference") else
            f" — {E(str(a.get('ai_model')))} · {E(str(a.get('ai_role')))} · {'agentic' if a.get('is_agentic') else 'not agentic'} · <b>{E(str(a.get('ai_measure')))}</b>")
            + f"<br><span class='mut'>{E(str(a.get('sample_population_type')))} · {E(str(a.get('sample_expertise')))} · n {E(str(a.get('n_arm')))}</span></div>" for a in at.get("arms") or [])
        rows.append(f"<tr><td><b>{E(u['id'])}</b><br><span class='mut'>{E(FT.get(u['category'], u['category']))} · task {E(u['task'])}</span></td>"
                    f"<td>{E(lvl)}{q}<div class='mut'>measured on: {E(', '.join(at.get('measured_on') or []))}" + (f" · clustered on: {E(', '.join(at['cluster_levels']))}" if at.get("cluster_levels") else "") + "</div></td>"
                    f"<td>{E(', '.join(at.get('estimand_types') or []))}<br><span class='mut'>{E(', '.join(at.get('contrast_types') or []))}</span></td>"
                    f"<td>{arms_html}</td></tr>")
    return ("<table><thead><tr><th>unit</th><th>level of analysis</th><th>estimand · contrast</th><th>arms: AI model · role · agentic · how AI enters; population type · expertise · n</th></tr></thead><tbody>"
            + "".join(rows) + "</tbody></table>")


def appendix_section():
    ap = d.get("appendix") or {}
    head = ("The PDF carries an appendix." if ap.get("in_pdf") else "No appendix in the PDF") + (" The text refers to supplementary material " + str(len(ap.get("pointers") or [])) + " times." if ap.get("referenced") else " and the text refers to none.")
    rows = "".join(f"<tr><td><code>{E(x['id'])}</code><br><span class='mut'>p. {x['page']}</span></td><td>{E(x['text'])}</td><td>{E(x.get('may_hold') or '')}</td><td>{', '.join(f'<code>{E(u)}</code>' for u in x.get('unit_ids') or []) or '<span class=mut>—</span>'}</td></tr>" for x in ap.get("pointers") or [])
    return f"<p>{E(head)}</p>" + (f"<div class='wrap'><table><thead><tr><th>pointer</th><th>sentence</th><th>what it may hold</th><th>units it may inform</th></tr></thead><tbody>{rows}</tbody></table></div>" if rows else "")


def chain_block(ch):
    cells = "".join(f"<tr><td><code>{E(c['name'])}</code></td><td><code>{E(c['estimate_id'])}</code>.{E(c['field'])}</td><td>{E(str(c['value']))}</td><td>{E(c.get('source') or '')}{(' · p. ' + str(c['page'])) if c.get('page') else ''}</td></tr>"
                    for c in ch.get("cells") or [])
    head = (f"printed as it stands in <code>{E(ch['printed_in'])}</code>" if ch.get("printed_in") else
            f"formula <code>{E(ch['formula'])}</code>" if ch.get("formula") else "no formula over printed values found")
    comp = f" → computed {ch['computed']:.4g}" if isinstance(ch.get("computed"), (int, float)) else ""
    chip = "<span class='chip ok'>verified in code</span>" if ch.get("verified") else "<span class='chip bad'>not reproduced</span>" if ch.get("verified") is False else ""
    return (f"<div class='chain'><div><b>{E(ch['number'])}</b> ← {head}{comp} {chip}<div class='mut'>{E(ch.get('why') or '')}{(' · error: ' + E(ch['error'])) if ch.get('error') else ''}</div></div>"
            + (f"<table class='cells'><thead><tr><th>input</th><th>cell</th><th>value</th><th>where printed</th></tr></thead><tbody>{cells}</tbody></table>" if cells else "")
            + "<div class='mut'>rests on: " + ", ".join(f"<code>{E(e)}</code>" for e in ch.get("estimate_ids") or []) + "</div></div>")


def claims_section():
    out = []
    for s in d["abstract_sentences"]:
        if s["kind"] != "result":
            continue
        subs = [a for a in d["atomic_claims"] if a["sentence_id"] == s["id"]]
        cards = []
        for a in subs:
            u = units.get(a.get("unit_id") or "")
            restate = "".join(f"<li><code>{E(r['id'])}</code> <span class='mut'>p. {r['page']}</span> {E(r['text'])}</li>" for r in a.get("intro", []) + a.get("conclusion", []))
            chs = [c for c in chains if c["claim_id"] == a["id"] or c["claim_id"].startswith(a["id"] + "/")]
            cards.append(f"<div class='card'><div><b>{E(a['id'])}</b> {E(a['statement'])} <span class='mut'>→ {E(u['id'] + ' · ' + FT.get(u['category'], u['category']) + ' · task ' + u['task']) if u else 'no unit fits'}"
                         f" · {E(a['direction'])}{(' · ' + E(a['subgroup_or_horizon'])) if a.get('subgroup_or_horizon') else ''}</span> "
                         + (f"<span class='chip num'>number: {E(a['number'])}</span>" if a.get("number") else "<span class='chip'>no number</span>") + "</div>"
                         + (f"<details><summary>restated in the introduction and conclusion ({len(a.get('intro', [])) + len(a.get('conclusion', []))})</summary><ul>{restate}</ul></details>" if restate else "<div class='mut'>not restated in the introduction or the conclusion</div>")
                         + "".join(chain_block(ch) for ch in chs) + "</div>")
        out.append(f"<div class='sent'><p><b>{E(s['id'])}</b> “{E(s['text'])}”</p>{''.join(cards)}</div>")
    return "".join(out)


def evidence_section():
    out = []
    DIM = {"knowledge_education": "knowledge", "goal_path_specification": "goal & path", "interdependence": "interdependence", "resources_context": "resources", "what_was_done": "what was done"}
    for tid, rows in d["task_evidence"].items():
        found = sum(1 for r in rows if r["found"])
        items = "".join(f"<li class='{'' if r['found'] else 'miss'}'><span class='mut'>p. {r['page']} · {E(', '.join(DIM.get(x, x) for x in r.get('informs') or []))}</span><br>{E(r['text'])}{'' if r['found'] else ' <span class=chip>not located on the page</span>'}</li>" for r in rows)
        out.append(f"<details open><summary><b>{E(tid)}</b> {E(tasks.get(tid, {}).get('name', ''))} — {len(rows)} passages, {found} located verbatim, {sum(r.get('words', 0) for r in rows)} words</summary><ul class='ev'>{items}</ul></details>")
    return "".join(out)


def discussion_claims_section():
    subs = [a for a in d["atomic_claims"] if a.get("source") == "discussion"]
    if not subs:
        return "<p class='mut'>The abstract covers every unit; the discussion was not needed.</p>" if not d.get("uncovered_units") else f"<p class='mut'>Units the abstract does not cover: {E(', '.join(d['uncovered_units']))}. The discussion states no finding about them either.</p>"
    concl = {x["id"]: x for x in d["conclusion_sentences"]}
    cards = []
    for a in subs:
        u = units.get(a.get("unit_id") or "")
        sent = concl.get(a["sentence_id"], {})
        restate = "".join(f"<li><code>{E(r['id'])}</code> <span class='mut'>p. {r['page']}</span> {E(r['text'])}</li>" for r in a.get("intro", []) + a.get("conclusion", []))
        chs = [c for c in chains if c["claim_id"] == a["id"] or c["claim_id"].startswith(a["id"] + "/")]
        cards.append(f"<div class='card'><div><span class='mut'>{E(a['sentence_id'])} p. {sent.get('page', '')}:</span> “{E(sent.get('text', ''))}”</div>"
                     f"<div><b>{E(a['id'])}</b> {E(a['statement'])} <span class='mut'>→ {E(u['id'] + ' · ' + FT.get(u['category'], u['category']) + ' · task ' + u['task']) if u else 'no unit'} · {E(a['direction'])}</span> "
                     + (f"<span class='chip num'>number: {E(a['number'])}</span>" if a.get("number") else "<span class='chip'>no number</span>") + "</div>"
                     + (f"<details><summary>restated elsewhere ({len(a.get('intro', [])) + len(a.get('conclusion', []))})</summary><ul>{restate}</ul></details>" if restate else "")
                     + "".join(chain_block(ch) for ch in chs) + "</div>")
    return f"<p class='mut'>Units the abstract does not cover: {E(', '.join(d.get('uncovered_units') or []))}. The discussion's claims about them:</p>" + "".join(cards)


png = base64.b64encode(TREE_PNG.read_bytes()).decode()
tex = TREE_TEX.read_text(encoding="utf-8")
n_num = sum(1 for a in d["atomic_claims"] if a.get("number"))
n_ver = sum(1 for c in d["chains"] if c.get("verified"))
page = f"""<title>Headline Estimate Trial</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,600&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#fbfaf7;--fg:#1d1d1b;--mut:#6b6a66;--line:#e2dfd7;--card:#fff;--band:#eef3f9;--task:#dbe8f6;--unit:#fdeedd;--arm:#e4f1e0;--ref:#bcd9b4;--ok:#2d7d46;--bad:#b23a3a;--num:#7a5a00;--numbg:#fff3c4;--agg:#5b4b8a;--aggbg:#ece7f6;--code:#f1efe9}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--bg:#17181a;--fg:#ececea;--mut:#a3a39e;--line:#34363a;--card:#202225;--band:#1f2a37;--task:#2a3b52;--unit:#4a3a25;--arm:#2a3f2a;--ref:#3f5f3a;--ok:#7fd49b;--bad:#f08a8a;--num:#f3d36b;--numbg:#3b3414;--agg:#c3b4f0;--aggbg:#2d2743;--code:#2a2c30;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#17181a;--fg:#ececea;--mut:#a3a39e;--line:#34363a;--card:#202225;--band:#1f2a37;--task:#2a3b52;--unit:#4a3a25;--arm:#2a3f2a;--ref:#3f5f3a;--ok:#7fd49b;--bad:#f08a8a;--num:#f3d36b;--numbg:#3b3414;--agg:#c3b4f0;--aggbg:#2d2743;--code:#2a2c30;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:15px/1.5 Inter,system-ui,sans-serif;margin:0}}
main{{max-width:1080px;margin:0 auto;padding-block:24px 60px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
h1,h2{{font-family:Newsreader,Georgia,serif;font-weight:600;text-wrap:balance}}h1{{font-size:2rem;margin:0 0 4px}}h2{{font-size:1.35rem;margin:36px 0 10px;border-bottom:1px solid var(--line);padding-bottom:4px}}
.lede{{color:var(--mut);max-width:70ch}}.mut{{color:var(--mut)}}code{{background:var(--code);padding:1px 5px;border-radius:4px;font-size:.9em}}
table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{text-align:left;vertical-align:top;padding:6px 8px;border-bottom:1px solid var(--line)}}th{{color:var(--mut);font-weight:500}}
.wrap{{overflow-x:auto}}.card{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:8px 0;min-width:0;overflow-wrap:anywhere}}code{{overflow-wrap:anywhere}}.chain{{min-width:0}}.cells{{display:block;overflow-x:auto}}.sent,.band,p{{overflow-wrap:anywhere}}
.sent{{margin:18px 0}}.chain{{border-left:3px solid var(--line);padding:6px 10px;margin:8px 0}}.cells{{width:auto;margin:6px 0}}.cells td,.cells th{{padding:3px 8px}}
.chip{{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:0 8px;font-size:12px;margin-left:4px}}.chip.ok{{color:var(--ok);border-color:var(--ok)}}.chip.bad{{color:var(--bad);border-color:var(--bad)}}
.chip.num{{color:var(--num);background:var(--numbg);border-color:transparent}}.chip.agg{{color:var(--agg);background:var(--aggbg);border-color:transparent}}
.role{{font-size:11px;letter-spacing:.04em;text-transform:uppercase;color:var(--mut)}}.role.main{{color:var(--ok)}}
svg text{{font:12px Inter,system-ui,sans-serif;fill:var(--fg)}}svg .hd{{fill:var(--mut);font-size:11px;letter-spacing:.04em;text-transform:uppercase}}svg .mut{{fill:var(--mut)}}
svg .lk{{fill:none;stroke:var(--line);stroke-width:1.2}}svg .lk.ref{{stroke-dasharray:4 3}}svg .nt{{fill:var(--task)}}svg .nu{{fill:var(--unit)}}svg .na{{fill:var(--arm)}}svg .nr{{fill:var(--ref)}}
ul.ev{{padding-left:18px}}ul.ev li{{margin:3px 0}}li.miss{{color:var(--mut)}}details{{margin:6px 0}}summary{{cursor:pointer}}
img{{max-width:100%;border:1px solid var(--line);border-radius:8px;background:#fff}}pre{{background:var(--code);padding:10px;border-radius:8px;overflow-x:auto;font-size:12px}}
.band{{background:var(--band);border-radius:10px;padding:12px 16px;margin:14px 0}}.band b{{font-weight:600}}
</style>
<main>
<h1>Headline estimate trial</h1>
<p class="lede">{E(d['title'])} ({E(d['record_id'])}). The plan applied once: the units from the four-pass record, the passages a reader needs to judge each task, the abstract's claims split per unit and matched to the introduction and the discussion, the discussion's own claims for units the abstract leaves out, each claimed number traced to a printed cell or a formula over printed cells checked in code, then the rule applied per unit. Run {E(d['at'])} with {E(d['model'])}, about ${d['cost']:.2f}.</p>
<div class="band"><b>{len(d['units'])} units</b> from {len(d['tasks'])} tasks, {len(d['outcomes'])} measures and {len(d['estimands'])} estimands · <b>{len(d['atomic_claims'])} atomic claims</b> from {sum(1 for s in d['abstract_sentences'] if s['kind'] == 'result')} abstract sentences, {n_num} with a number · <b>{len(d['chains'])} number chains</b>, {n_ver} verified in code · units with a headline claim: {sum(1 for x in d['decisions'] if x['claims'])} of {len(d['units'])}</div>

<h2>1 · The tripartite graph</h2>
<p class="mut">Left the tasks, middle the units (an outcome category of one task; the measures of that outcome collapsed under it), right the arms the unit's estimands compare. Dashed links lead to a reference arm.</p>
<div class="card">{graph_svg()}</div>

<h2>2 · The decision per unit</h2>
<div class="wrap">{decisions_table()}</div>

<h2>3 · Each unit's level of analysis, estimand and arms</h2>
<p class="mut">The level the outcome is analysed on with the unit's size where it is a team or a firm, the estimand and contrast types of its estimates, and per arm the AI model, its role, whether it was agentic and how AI enters the arm (experimental access, exposure, adoption or observed usage), with the arm's population type and expertise.</p>
<div class="wrap">{attributes_table()}</div>

<h2>4 · The abstract's claims and their chains</h2>
<p class="mut">Each abstract sentence, its atomic claims, where the introduction and the discussion restate them, and for every number the cell that prints it or the formula that reproduces it from printed cells.</p>
{claims_section()}

<h2>5 · Claims from the discussion for units the abstract leaves out</h2>
{discussion_claims_section()}

<h2>6 · Everything a reader needs to judge each task</h2>
<p class="mut">Layer 1's second call: the passages a reader needs to judge the task on the four complexity dimensions and to know what was done, each located in the text layer by its first and last words and cut from there verbatim; the dimensions it informs are tagged.</p>
{evidence_section()}

<h2>7 · The appendix and what it may hold</h2>
{appendix_section()}

<h2>8 · The decision tree</h2>
<img src="data:image/png;base64,{png}" alt="the main-estimate decision tree">
<details><summary>TikZ source (standalone class; compiles with pdflatex)</summary><pre>{E(tex)}</pre></details>
</main>
"""
OUT.write_text(page, encoding="utf-8")
print(f"{OUT} ({len(page) // 1024} KB)")
