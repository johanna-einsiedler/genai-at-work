#!/usr/bin/env python3
"""One page per paper for the dashboard, from the headline-estimate trial's JSON, the split record
and the O*NET pass: the study in one paragraph (study_summary.py, when its numbers passed the check), the study's design facts, its tasks with their work activities, the task overview
(tasks, outcome-category units, arms), the main estimates with where each comes from and how a
claimed number was calculated from it, each unit's level of analysis and arms, the abstract's
claims with their number chains, the study's design facts and its results as reported by task.

    python3 -m scripts.dashboard.paper_pages [--ids FILE]   # every labeling/headline_plan/trial_<rid>.json, or the ids listed

Writes dashboard/papers/<rid>.html, dashboard/papers/pages.json ({rid: "papers/<rid>.html"}, read by
papers.html to link each study card) and dashboard/img/main_estimate_tree.png (copied once).
"""
import html
import json
import shutil
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.extraction import taxonomy as T                       # noqa: E402
from scripts.extraction.split import OUT as SPLIT                   # noqa: E402
from scripts.screening.common import load_papers as load_pool                      # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "labeling" / "headline_plan"
DASH = ROOT / "dashboard"
PAGES = DASH / "papers"
E = html.escape
FT = {"productivity_time": "time saved", "productivity_quality": "output quality", "performance_dispersion": "dispersion", "adoption_usage": "adoption or usage",
      "task_shift": "task shift", "output_diversity": "output diversity", "secondary_outcome": "secondary outcome", "skill_split": "skill split",
      "employment_hiring": "employment", "wages_earnings": "earnings", "labor_demand": "labour demand", "other": "other"}
LABEL = {v["field"]: v["label"] for v in T.VARIABLES}
OPT = {v["field"]: {o["code"]: o["label"] for o in (v["options"] or [])} for v in T.variables()}
# the study's facts sit in the overview card at the top of the page (the user, 3 Dec 2026): the card (js/study.js studyCard,
# from the release) shows design, identification, data, level, sample size, period and peer review; the page adds the rest
ON_CARD = {"research_design", "identification_strategy", "unit_of_analysis", "data_source", "sample_size", "peer_reviewed"}
FACTS = ["research_design", "identification_strategy", "experimental_design", "scale", "unit_of_analysis", "data_source", "sample_size", "preregistered", "incentivized", "vendor_affiliated", "peer_reviewed", "focus_topic", "focus_topic_secondary", "focus_dimension"]


def val(x):
    return x.get("value") if isinstance(x, dict) else x


def task_pill(r):
    """The task's type and label for its pill (team_notes/task_labels.md, 26 Nov 2026): a single task its label (Other with the paper's
    term), a bundle or general work the type and the labels of its parts, an entry that is no task "Not a task" and its kind."""
    et, lb = val(r.get("entry_type")), val(r.get("task_label"))
    comps = [c for c in (r.get("task_label_components") or []) if c]
    if lb:
        prop = (r.get("task_label") or {}).get("proposed") if isinstance(r.get("task_label"), dict) else None
        return lab("task_label", lb) + (f": {prop}" if lb == "other" and prop else "")
    if et in ("bundle", "general_work"):
        return lab("entry_type", et) + (f": {', '.join(lab('task_label', c) for c in comps)}" if comps else "")
    if et:
        return f"Not a task · {lab('entry_type', et)}"
    return ""


def lab(field, v):
    if v in (None, "", [], "None"):
        return None
    if isinstance(v, list):
        return ", ".join(OPT.get(field, {}).get(str(x), str(x)) for x in v)
    return OPT.get(field, {}).get(str(v), str(v))


class Page:
    def __init__(self, d, rec, onet, pool, heads=None):
        self.d, self.rec, self.onet, self.pool = d, rec, onet, pool
        self.heads = set(heads or [])                           # the release's headline estimate ids: what the analysis figures use (the user, 25 Nov 2026)
        self.ests = {x["estimate_id"]: x for x in d["estimates"]}
        self.outs = {o["outcome_id"]: o for o in d["outcomes"]}
        self.tasks = {t["task_id"]: t for t in d["tasks"]}
        self.arms = {a["arm_id"]: a for a in d["arms"]}
        self.by_est = {e["estimand_id"]: e for e in d["estimands"]}
        self.units = {u["id"]: u for u in d["units"]}
        self.decisions = {x["unit"]: x for x in d["decisions"]}
        self.chains = list(d["chains"])                         # a list: in the plans written before 30 Nov 2026 every number of a restatement sentence carries the same claim id, and a dict kept the last
        self.atomic = {a["id"]: a for a in d["atomic_claims"]}

    # ---- helpers
    def src(self, x):
        s = x.get("source") or {}
        parts = [s.get("exhibit"), f"panel {s['panel']}" if s.get("panel") else None, f"col {s['column']}" if s.get("column") else None, f"row {s['row']}" if s.get("row") else None]
        return ", ".join(p for p in parts if p) + (f", p. {s['page']}" if s.get("page") else "")

    def est_line(self, eid):
        x = self.ests.get(eid)
        if not x:
            return f"<code>{E(eid)}</code> (unknown)"
        eff = x.get("effect_reported") or x.get("effect_value")
        stat = f"{eff} {x.get('effect_units') or ''}".strip() if eff is not None else ", ".join(f"{k} {x[k]}" for k in ("mean_ref", "mean_treat", "n_ref", "n_treat") if x.get(k) is not None)
        return (f"<code>{E(eid)}</code> <span class='role {E(x.get('role') or '')}'>{E(x.get('role') or '')}</span> {E(self.by_est.get(x['estimand_id'], {}).get('statement', ''))}"
                f" <span class='mut'>— {E(stat)} · {E(x.get('specification') or '')} · {E(self.src(x))}</span>")

    def unit_name(self, u):
        return f"{u['id']} · {FT.get(u['category'], u['category'])} · task {u['task']}"

    # ---- sections
    def summary_section(self):
        """The study in one paragraph (scripts/extraction/study_summary.py), only when every number in it passed the check."""
        p = SPLIT / self.d["record_id"] / "summary.json"
        o = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
        out = ""
        if o.get("status") == "ok" and o.get("summary"):
            who = {"gemini-3.1-pro-preview": "Gemini 3.1 Pro"}.get(o.get("model"), o.get("model") or "a model")
            out += (f"<h2 id='summary'>Summary</h2>\n<section class='sum'><p>{E(o['summary'])}</p><p class='mut'>Written by {E(who)} from this study's extracted record "
                    "(its design, arms and headline estimates), not from the paper or its abstract. Every number was checked in code against "
                    "the estimates the sentence cites; the wording has not yet been read by a coder.</p></section>\n")
        # the paper's own abstract beside the model's summary (the user, 25 Nov 2026): from the search record; withheld from every model pass
        pe = self.pool if isinstance(self.pool, dict) and "abstract" in self.pool else (self.pool or {}).get(self.d["record_id"], {}) if isinstance(self.pool, dict) else {}
        ab = (pe or {}).get("abstract")
        if ab:
            out += (f"<h2 id='abstract'>Abstract from the authors</h2>\n<section class='sum abs'><p>{E(ab)}</p><p class='mut'>The paper's own abstract, as the search "
                    "record holds it. It was withheld from every model pass: the record above rests on the full text, and the summary on the record.</p></section>\n")
        return out

    def facts(self):
        st = self.rec.get("study") or {}
        rows = []
        for f in FACTS:
            if f in ON_CARD:
                continue
            v = lab(f, val(st.get(f)))
            if v:
                rows.append((LABEL.get(f, f), v))
        return "<dl class='db-facts db-more'>" + "".join(f"<div><dt>{E(k)}</dt><dd>{E(str(v))}</dd></div>" for k, v in rows) + "</dl>"

    def tasks_section(self):
        on = {t["task_id"]: t for t in (self.onet or {}).get("tasks") or []}
        rt = {t["task_id"]: t for t in self.rec.get("tasks") or []}
        out = []
        for tid, t in self.tasks.items():
            r, o = rt.get(tid, {}), on.get(tid, {})
            pills = f"<span class='pill blue'>{E(task_pill(r))}</span>"
            if val(r.get("soc_major_group")) not in (None, "", "not_applicable"):
                pills += f" <span class='pill'>SOC {E(lab('soc_major_group', val(r.get('soc_major_group'))) or '')}</span>"
            gw = "".join(f"<li><b>{E(g['gwa_title'])}</b> <span class='mut'>{E(g['gwa_id'])} — {E(g.get('why', ''))}</span></li>" for g in o.get("gwas") or [])
            iw = "".join(f"<li>{E(i['iwa_title'].rstrip('.'))} <span class='mut'>{E(i['iwa_id'])} — {E(i.get('why', ''))}</span></li>" for i in o.get("iwas") or [])
            onet = (f"<div class='onet'><div class='mut'>O*NET generalized work activities</div><ul>{gw}</ul><div class='mut'>intermediate work activities</div><ul>{iw}</ul></div>"
                    if gw or iw else "<div class='mut'>no O*NET activities yet</div>")
            out.append(f"<div class='card'><h4 class='task'>{E(tid)} · {E(t.get('name') or '')} {pills}</h4><p>{E(t.get('description') or '')}</p>"
                       f"<div class='mut'>Who did it: {E(t.get('sample') or '')}</div>{onet}</div>")
        return "".join(out)

    def graph_svg(self):
        """Tasks on the left; the study's outcomes in the middle, one node per outcome category with its measures
        under it (the outcome × task pairing is the links, not a node of its own); the arms on the right, reference
        arms darker, the links to them dashed."""
        d, tasks, arms, outs = self.d, self.tasks, self.arms, self.outs
        cats, meas, tlinks, alinks = [], {}, set(), {}
        for u in d["units"]:
            c = u["category"]
            if c not in cats:
                cats.append(c)
            meas.setdefault(c, [])
            for o in u["outcomes"]:
                m = (outs.get(o) or {}).get("measure", "")
                if m and m not in meas[c]:
                    meas[c].append(m)
            tlinks.add((u["task"], c))
            for pair in u["arm_pairs"]:
                for aid in pair:
                    alinks.setdefault(c, set()).add(aid)
        T_, C_, A_ = list(tasks), cats, list(arms)
        rowh, w = 34, 980
        n = max(len(T_), len(C_), len(A_))
        h = rowh * (n + 1) + 20
        xs = {"t": 10, "u": 300, "a": 740}
        ws = {"t": 230, "u": 400, "a": 230}
        def ys(items):
            return {k: 20 + i * ((h - 40) / max(len(items), 1)) for i, k in enumerate(items)}
        yt, yc, ya = ys(T_), ys(C_), ys(A_)
        out = [f"<svg viewBox='0 0 {w} {h}' width='100%' role='img' aria-label='tasks, outcomes and arms'>"]
        for t, c in sorted(tlinks):
            if t in yt and c in yc:
                out.append(f"<line x1='{xs['t'] + ws['t']}' y1='{yt[t] + 12}' x2='{xs['u']}' y2='{yc[c] + 12}' class='lk'/>")
        for c, aids in alinks.items():
            for aid in sorted(aids):
                if aid in ya and c in yc:
                    out.append(f"<line x1='{xs['u'] + ws['u']}' y1='{yc[c] + 12}' x2='{xs['a']}' y2='{ya[aid] + 12}' class='lk {'ref' if arms[aid].get('is_reference') else ''}'/>")
        for k, y in yt.items():
            out.append(f"<rect x='{xs['t']}' y='{y}' width='{ws['t']}' height='26' rx='6' class='nt'/><text x='{xs['t'] + 8}' y='{y + 17}'>{E(k)} · {E(tasks[k]['name'][:30])}</text>")
        for c, y in yc.items():
            ms = ", ".join(meas[c])
            out.append(f"<rect x='{xs['u']}' y='{y}' width='{ws['u']}' height='26' rx='6' class='nu'/>"
                       f"<text x='{xs['u'] + 8}' y='{y + 17}'>{E(FT.get(c, c))} <tspan class='mut'>{E(ms[:48])}{'…' if len(ms) > 48 else ''}</tspan></text>")
        for k, y in ya.items():
            a = arms[k]
            out.append(f"<rect x='{xs['a']}' y='{y}' width='{ws['a']}' height='26' rx='6' class='{'nr' if a.get('is_reference') else 'na'}'/>"
                       f"<text x='{xs['a'] + 8}' y='{y + 17}'>{E(k)} · {E(a['label'][:28])}</text>")
        out.append(f"<text x='{xs['t']}' y='12' class='hd'>tasks</text><text x='{xs['u']}' y='12' class='hd'>outcomes (their measures collapsed)</text><text x='{xs['a']}' y='12' class='hd'>arms (reference arms darker)</text>")
        out.append("</svg>")
        return "\n".join(out)

    def number_of(self, e):
        if e.get("effect_reported"):
            return str(e["effect_reported"])
        if e.get("effect_value") not in (None, ""):
            return f"{e['effect_value']} {e.get('effect_units') or ''}".strip()
        if e.get("mean_treat") not in (None, "") and e.get("mean_ref") not in (None, ""):
            return f"{e['mean_treat']} vs {e['mean_ref']}"
        return "—"

    def chain_line(self, ch, claim):
        src = {"abstract": "the abstract", "discussion": "the discussion"}.get((claim or {}).get("source") or "abstract", "the text")
        how = (f"printed as it stands in <code>{E(ch['printed_in'])}</code>" if ch.get("printed_in") else
               f"formula <code>{E(ch['formula'])}</code>" if ch.get("formula") else "no printed cell or formula found")
        comp = f" = {ch['computed']:.4g}" if isinstance(ch.get("computed"), (int, float)) else ""
        verdict = ("<span class='chip ok'>reproduced</span>" if ch.get("verified") else
                   f"<span class='chip bad'>claimed {E(ch['number'])}, the formula gives {ch['computed']:.3g}</span>" if ch.get("verified") is False and isinstance(ch.get("computed"), (int, float)) else "")
        cells = "; ".join(f"{E(c['name'])} = {E(str(c['value']))} ({E(c.get('source') or '')}{(', p. ' + str(c['page'])) if c.get('page') else ''})" for c in ch.get("cells") or [])
        return f"<li><b>{E(ch['number'])}</b> claimed in {src} ← {how}{comp} {verdict}{('<div class=mut>' + cells + '</div>') if cells else ''}</li>"

    def hover(self, u, x, e, em):
        sent = {sn["id"]: sn for sn in self.d["abstract_sentences"]}
        concl = {sn["id"]: sn for sn in self.d.get("conclusion_sentences") or []}
        where = E(self.src(e)) + (f" — “{E(str(e['quote'])[:240])}”" if e.get("quote") else "") + (f" <span class='mut'>(p. {e['page']})</span>" if e.get("page") else "")
        chs = [ch for ch in self.d["chains"] if e["estimate_id"] in (ch.get("estimate_ids") or []) and ch.get("verified") is not None]
        claims = [self.atomic.get(c) for c in (x.get("claims") or []) if self.atomic.get(c)]
        if chs:
            how = "<ul>" + "".join(self.chain_line(ch, self.atomic.get(ch["claim_id"].split("/")[0])) for ch in chs) + "</ul>"
        else:
            how = "<div>The number as printed; no claimed number is derived from it.</div>"
        refs = []
        for a in claims:
            sn = sent.get(a.get("sentence_id")) or concl.get(a.get("sentence_id")) or {}
            refs.append(f"<li><b>{E(a['id'])}</b> {E(a['statement'])}" + (f"<div class='mut'>{E(a.get('source') or 'abstract')}: “{E(sn.get('text', ''))}”</div>" if sn else "")
                        + "".join(f"<div class='mut'>{E(r['id'])} p. {r['page']}: “{E(r['text'][:220])}”</div>" for r in (a.get("intro") or []) + (a.get("conclusion") or []))[:2000] + "</li>")
        return (f"<div class='hv'><div class='hvh'>Where it comes from</div><div>{where}</div>"
                f"<div class='hvh'>How it was calculated</div>{how}"
                f"<div class='hvh'>Reference sentences</div>{('<ul>' + ''.join(refs) + '</ul>') if refs else '<div class=mut>no claim in the abstract or the discussion names this unit</div>'}"
                f"<div class='mut'>chosen as the main estimate: {E(x.get('branch') or '')}</div></div>")

    def in_figures(self, unit_id):
        """Whether the unit's main estimate is one the analysis figures use (the release's headline rule); true for every
        unit when the release carries no headline file for this paper."""
        x = self.decisions.get(unit_id) or {}
        return (not self.heads) or any(e in self.heads for e in (x.get("main") or []))

    def main_estimates_table(self):
        rows_in, rows_out = [], []
        for u in self.d["units"]:
            x = self.decisions[u["id"]]
            rows = rows_in if self.in_figures(u["id"]) else rows_out
            for eid in x.get("main") or []:
                e = self.ests.get(eid)
                if not e:
                    continue
                em = self.by_est.get(e["estimand_id"]) or {}
                arm = self.arms.get(em.get("arm_id") or "", {}).get("label", em.get("arm_id") or "")
                ref = self.arms.get(em.get("vs_arm_id") or "", {}).get("label", em.get("vs_arm_id") or "") if em.get("vs_arm_id") else "—"
                o = self.outs.get(em.get("outcome_id") or "", {})
                meas = o.get("measure", "") + (f" <span class='mut'>({E(o['unit'])})</span>" if o.get("unit") else "")
                sub = " · ".join(v for v in (em.get("subgroup"), em.get("horizon")) if v)
                p = e.get("p_reported") or (e.get("p_value") if e.get("p_value") not in (None, "", "None") else "")
                rows.append(f"<tr class='est' tabindex='0'><td><b>{E(u['id'])}</b> {E(FT.get(u['category'], u['category']))}<div class='mut'>{E(self.tasks.get(u['task'], {}).get('name', u['task'])[:60])}</div></td>"
                            f"<td>{E(o.get('measure', ''))}{(' <span class=mut>(' + E(o['unit']) + ')</span>') if o.get('unit') else ''}{('<div class=mut>' + E(sub) + '</div>') if sub else ''}</td>"
                            f"<td>{E(arm)} <span class='mut'>vs</span> {E(ref)}</td>"
                            f"<td class='num'><b>{E(self.number_of(e))}</b>{self.hover(u, x, e, em)}</td>"
                            f"<td>{E(str(p) if p else '—')}</td><td><code>{E(eid)}</code></td></tr>")
        head = "<table class='mains'><thead><tr><th>unit</th><th>measure</th><th>arms</th><th>main estimate</th><th>p</th><th>id</th></tr></thead><tbody>"
        out = head + "".join(rows_in) + "</tbody></table>" if rows_in else "<p class='mut'>No unit of this study enters the analysis figures.</p>"
        if rows_out:
            out += (f"<details><summary>{len(rows_out)} more main estimate{'s' if len(rows_out) != 1 else ''} not in the analysis figures (units whose "
                    "headline the release's rule did not pick: subgroup-only, variant or pooled contrasts)</summary>" + head + "".join(rows_out) + "</tbody></table></details>")
        return out

    def attributes_table(self):
        rows_in, rows_out = [], []
        for u in self.d["units"]:
            rows = rows_in if self.in_figures(u["id"]) else rows_out
            at = u.get("attributes") or {}
            lvl = f"{at.get('level') or '—'}" + (f" · {at['unit_size']}" if at.get("unit_size") else "")
            q = (f"<div class='mut'>p. {at.get('level_page')} {'✓' if at.get('level_check') in ('page', 'near_page', 'other_page', 'elsewhere', 'fragments') else '✗'} “{E(at['level_quote'][:160])}”</div>"
                 if at.get("level_quote") else "<div class='mut'>implied; the study codes " + E(str(at.get('study_unit_of_analysis'))) + "</div>")
            arms_html = "".join(
                f"<div><code>{E(a['arm_id'])}</code> {E(a['label'])}" + (" <span class='chip'>reference</span>" if a.get("is_reference") else
                f" — {E(str(a.get('ai_model')))} · {E(str(a.get('ai_role')))} · {'agentic' if a.get('is_agentic') else 'not agentic'} · <b>{E(str(a.get('ai_measure')))}</b>")
                + f"<br><span class='mut'>{E(str(a.get('sample_population_type')))} · {E(str(a.get('sample_expertise')))} · n {E(str(a.get('n_arm')))}</span></div>" for a in at.get("arms") or [])
            rows.append(f"<tr><td><b>{E(u['id'])}</b><br><span class='mut'>{E(FT.get(u['category'], u['category']))} · task {E(u['task'])}</span></td>"
                        f"<td>{E(lvl)}{q}<div class='mut'>measured on: {E(', '.join(at.get('measured_on') or []))}" + (f" · clustered on: {E(', '.join(at['cluster_levels']))}" if at.get("cluster_levels") else "") + "</div></td>"
                        f"<td>{E(', '.join(at.get('estimand_types') or []))}<br><span class='mut'>{E(', '.join(at.get('contrast_types') or []))}</span></td>"
                        f"<td>{arms_html}</td></tr>")
        head = "<table><thead><tr><th>unit</th><th>level of analysis</th><th>estimand · contrast</th><th>arms: AI model · role · agentic · how AI enters; population type · expertise · n</th></tr></thead><tbody>"
        out = head + "".join(rows_in) + "</tbody></table>" if rows_in else "<p class='mut'>No unit of this study enters the analysis figures.</p>"
        if rows_out:
            out += f"<details><summary>{len(rows_out)} more unit{'s' if len(rows_out) != 1 else ''} not in the analysis figures</summary>" + head + "".join(rows_out) + "</tbody></table></details>"
        return out

    def chain_block(self, ch):
        cells = "".join(f"<tr><td><code>{E(c['name'])}</code></td><td><code>{E(c['estimate_id'])}</code>.{E(c['field'])}</td><td>{E(str(c['value']))}</td><td>{E(c.get('source') or '')}{(' · p. ' + str(c['page'])) if c.get('page') else ''}</td></tr>"
                        for c in ch.get("cells") or [])
        head = (f"printed as it stands in <code>{E(ch['printed_in'])}</code>" if ch.get("printed_in") else
                f"formula <code>{E(ch['formula'])}</code>" if ch.get("formula") else "no formula over printed values found")
        comp = f" → computed {ch['computed']:.4g}" if isinstance(ch.get("computed"), (int, float)) else ""
        chip = ("<span class='chip ok'>reproduced in code</span>" if ch.get("verified") else
                f"<span class='chip bad'>claimed {E(ch['number'])}, the formula gives {ch['computed']:.3g}</span>" if ch.get("verified") is False and isinstance(ch.get("computed"), (int, float)) else "")
        return (f"<div class='chain'><div><b>{E(ch['number'])}</b> ← {head}{comp} {chip}<div class='mut'>{E(ch.get('why') or '')}{(' · error: ' + E(ch['error'])) if ch.get('error') else ''}</div></div>"
                + (f"<table class='cells'><thead><tr><th>input</th><th>cell</th><th>value</th><th>where printed</th></tr></thead><tbody>{cells}</tbody></table>" if cells else "")
                + "<div class='mut'>rests on: " + ", ".join(f"<code>{E(e)}</code>" for e in ch.get("estimate_ids") or []) + "</div></div>")

    def claim_card(self, a, lead=""):
        u = self.units.get(a.get("unit_id") or "")
        restate = "".join(f"<li><code>{E(r['id'])}</code> <span class='mut'>p. {r['page']}</span> {E(r['text'])}</li>" for r in a.get("intro", []) + a.get("conclusion", []))
        chs = [c for c in self.chains if c["claim_id"] == a["id"] or c["claim_id"].startswith(a["id"] + "/")]
        return (f"<div class='card'>{lead}<div><b>{E(a['id'])}</b> {E(a['statement'])} <span class='mut'>→ {E(self.unit_name(u)) if u else 'no unit fits'}"
                f" · {E(a.get('direction') or '')}{(' · ' + E(a['subgroup_or_horizon'])) if a.get('subgroup_or_horizon') else ''}</span> "
                + (f"<span class='chip num'>number: {E(a['number'])}</span>" if a.get("number") else "<span class='chip'>no number</span>") + "</div>"
                + (f"<details><summary>restated in the introduction and conclusion ({len(a.get('intro', [])) + len(a.get('conclusion', []))})</summary><ul>{restate}</ul></details>" if restate else "<div class='mut'>not restated in the introduction or the conclusion</div>")
                + "".join(self.chain_block(ch) for ch in chs) + "</div>")

    def claim_groups(self, atoms):
        """Atomic claims with the same wording, grouped: the trial states one abstract sentence once per unit it covers."""
        groups = []
        for a in atoms:
            g = next((g for g in groups if g[0]["statement"] == a["statement"]), None)
            (g.append(a) if g else groups.append([a]))
        return groups

    def claim_group_card(self, atoms, lead=""):
        if len(atoms) == 1:
            return self.claim_card(atoms[0], lead)
        a = atoms[0]
        units = "".join(
            f"<li><b>{E(x['id'])}</b> → {E(self.unit_name(self.units[x['unit_id']])) if x.get('unit_id') in self.units else 'no unit fits'}"
            f" · {E(x.get('direction') or '')}{(' · ' + E(x['subgroup_or_horizon'])) if x.get('subgroup_or_horizon') else ''} "
            + (f"<span class='chip num'>number: {E(x['number'])}</span>" if x.get("number") else "") + "</li>" for x in atoms)
        restate = "".join(f"<li><code>{E(r['id'])}</code> <span class='mut'>p. {r['page']}</span> {E(r['text'])}</li>" for r in a.get("intro", []) + a.get("conclusion", []))
        chs = [c for x in atoms for c in self.chains if c["claim_id"] == x["id"] or c["claim_id"].startswith(x["id"] + "/")]
        return (f"<div class='card'>{lead}<div><b>{E(atoms[0]['id'])}–{E(atoms[-1]['id'])}</b> {E(a['statement'])} "
                + ("<span class='chip'>no number</span>" if not any(x.get("number") for x in atoms) else "") + "</div>"
                f"<div class='mut'>one claim, made for {len(atoms)} units:</div><ul>{units}</ul>"
                + (f"<details><summary>restated in the introduction and conclusion ({len(a.get('intro', [])) + len(a.get('conclusion', []))})</summary><ul>{restate}</ul></details>" if restate else "<div class='mut'>not restated in the introduction or the conclusion</div>")
                + "".join(self.chain_block(ch) for ch in chs) + "</div>")

    def claims_section(self):
        """Each result sentence of the abstract in italics; folded under it the intro and conclusion sentences that restate it and
        the estimands and estimates its claims were matched to, in words, without the internal ids (the user, 25 Nov 2026)."""
        out = []
        for s in self.d["abstract_sentences"]:
            if s["kind"] != "result":
                continue
            atoms = [a for a in self.d["atomic_claims"] if a.get("sentence_id") == s["id"] and a.get("source") != "discussion"]
            restate = {}
            for a in atoms:
                for r in (a.get("intro") or []) + (a.get("conclusion") or []):
                    restate[r["id"]] = r
            rs = sorted(restate.values(), key=lambda r: (not str(r["id"]).startswith("I"), r.get("page") or 0))
            restated = (f"<details><summary>Restated in the introduction and conclusion ({len(rs)})</summary><ul class='ev'>"
                        + "".join(f"<li>{E(r['text'])} <span class='mut'>p. {E(str(r.get('page') or ''))}</span></li>" for r in rs) + "</ul></details>"
                        if rs else "<div class='mut small'>Not restated in the introduction or the conclusion.</div>")
            groups = self.claim_groups(atoms)
            items = "".join(f"<li><div>{E(g[0]['statement'])}</div>{''.join(self.claim_match_words(x) for x in g)}</li>" for g in groups)
            matched = (f"<details><summary>Matched estimands and estimates ({len(groups)} claim{'s' if len(groups) != 1 else ''})</summary><ul class='claims'>{items}</ul></details>"
                       if groups else "<div class='mut small'>No claim of this sentence was matched to an estimand.</div>")
            out.append(f"<div class='sent'><p class='abs-sent'>“{E(s['text'])}”</p>{restated}{matched}</div>")
        return "".join(out) or "<p class='mut'>The abstract states no result.</p>"

    def claim_match_words(self, a):
        """One claim's unit, numbers and estimates in words."""
        u = self.units.get(a.get("unit_id") or "")
        if not u:
            return "<div class='mut'>No estimand of the record fits this claim.</div>"
        task = self.tasks.get(u["task"], {}).get("name") or ""
        arms = "; ".join(f"{self.arms.get(x, {}).get('label', x)} against {self.arms.get(y, {}).get('label', y)}" for x, y in u.get("arm_pairs") or [])
        meas = ", ".join(m for m in (self.outs.get(o, {}).get("measure", "") for o in (u.get("outcomes") or [])[:3]) if m)
        sub = a.get("subgroup_or_horizon")
        head = f"{FT.get(u['category'], u['category'])} in {task}" + (f" · {arms}" if arms else "") + (f" · {meas}" if meas else "") + (f" · {sub}" if sub else "")
        chs = [c for c in self.chains if c["claim_id"] == a["id"] or c["claim_id"].startswith(a["id"] + "/")]
        nums = "".join(self.chain_words(ch) for ch in chs)
        x = self.decisions.get(u["id"]) or {}
        ests = "".join(self.est_words(e) for e in (x.get("main") or [])[:2])
        return f"<div class='match'><div class='mut'>{E(head)}</div>{nums}{ests}</div>"

    def chain_words(self, ch):
        where = sorted({(c.get("source") or "") + (f", p. {c['page']}" if c.get("page") else "") for c in ch.get("cells") or [] if c.get("source")})
        how = (f"printed as it stands in {ch['printed_in']}" if ch.get("printed_in") else f"computed as {ch['formula']}" if ch.get("formula")
               else "no formula over the printed values reproduces it")
        chip = (f"<span class='chip ok'>{E(ch['number'])} reproduced</span>" if ch.get("verified") else
                f"<span class='chip bad'>{E(ch['number'])} not reproduced</span>" if ch.get("verified") is False else f"<span class='chip'>{E(ch['number'])}</span>")
        return f"<div class='small'>{chip} {E(how)}{(' from ' + E('; '.join(where))) if where else ''}</div>"

    def est_words(self, eid):
        x = self.ests.get(eid)
        if not x:
            return ""
        em = self.by_est.get(x["estimand_id"]) or {}
        p = x.get("p_reported") or (x.get("p_value") if x.get("p_value") not in (None, "", "None") else "")
        return (f"<div class='small'>Estimate: {E(em.get('statement', ''))} <b>{E(self.number_of(x))}</b>"
                + (f" · p {E(str(p))}" if p else "") + f" <span class='mut'>· {E(self.src(x))}</span></div>")

    def discussion_section(self):
        d = self.d
        subs = [a for a in d["atomic_claims"] if a.get("source") == "discussion"]
        if not subs:
            return ("<p class='mut'>The abstract covers every unit; the discussion was not needed.</p>" if not d.get("uncovered_units")
                    else f"<p class='mut'>Units the abstract does not cover: {E(', '.join(d['uncovered_units']))}. The discussion states no finding about them either.</p>")
        concl = {x["id"]: x for x in d.get("conclusion_sentences") or []}
        cards = []
        for g in self.claim_groups(subs):
            a = g[0]
            sent = concl.get(a.get("sentence_id"), {})
            cards.append(self.claim_group_card(g, lead=f"<div><span class='mut'>{E(str(a.get('sentence_id')))} p. {sent.get('page', '')}:</span> “{E(sent.get('text', ''))}”</div>"))
        return f"<p class='mut'>Units the abstract does not cover: {E(', '.join(d.get('uncovered_units') or []))}. The discussion's claims about them:</p>" + "".join(cards)

    def task_head(self, tid):
        """The task as the paper describes it, its label and occupation, and its O*NET work activities."""
        t = self.tasks.get(tid, {})
        on = {x["task_id"]: x for x in (self.onet or {}).get("tasks") or []}.get(tid, {})
        r = {x["task_id"]: x for x in self.rec.get("tasks") or []}.get(tid, {})
        pills = f"<span class='pill blue'>{E(task_pill(r))}</span>"
        if val(r.get("soc_major_group")) not in (None, "", "not_applicable"):
            pills += f" <span class='pill'>SOC {E(lab('soc_major_group', val(r.get('soc_major_group'))) or '')}</span>"
        gw = "".join(f"<li><b>{E(g['gwa_title'])}</b> <span class='mut'>{E(g['gwa_id'])} — {E(g.get('why', ''))}</span></li>" for g in on.get("gwas") or [])
        iw = "".join(f"<li>{E(i['iwa_title'].rstrip('.'))} <span class='mut'>{E(i['iwa_id'])} — {E(i.get('why', ''))}</span></li>" for i in on.get("iwas") or [])
        onet = (f"<div class='onet'><div class='mut'>O*NET generalized work activities</div><ul>{gw}</ul><div class='mut'>intermediate work activities</div><ul>{iw}</ul></div>"
                if gw or iw else "<div class='mut'>no O*NET activities yet</div>")
        return (f"<h4 class='task'>{E(tid)} · {E(t.get('name') or '')} {pills}</h4><p>{E(t.get('description') or '')}</p>"
                f"<div class='mut'>Who did it: {E(t.get('sample') or '')}</div>{onet}")

    def evidence_section(self):
        DIM = {"knowledge_education": "knowledge", "goal_path_specification": "goal & path", "interdependence": "interdependence", "resources_context": "resources", "what_was_done": "what was done"}
        out = []
        ev = self.d.get("task_evidence") or {}
        for tid in self.tasks:
            rows = ev.get(tid) or []
            found = sum(1 for r in rows if r.get("found"))
            items = "".join(f"<li class='{'' if r.get('found') else 'miss'}'><span class='mut'>p. {r.get('page')} · {E(', '.join(DIM.get(x, x) for x in r.get('informs') or []))}</span><br>{E(r['text'])}{'' if r.get('found') else ' <span class=chip>not located on the page</span>'}</li>" for r in rows)
            out.append(f"<div class='card'>{self.task_head(tid)}<details><summary>{len(rows)} passages a reader needs to judge the task, {found} located verbatim, {sum(r.get('words', 0) for r in rows)} words</summary><ul class='ev'>{items}</ul></details></div>")
        return "".join(out)

    def appendix_section(self):
        ap = self.d.get("appendix") or {}
        head = ("The PDF carries an appendix." if ap.get("in_pdf") else "No appendix in the PDF") + (" The text refers to supplementary material " + str(len(ap.get("pointers") or [])) + " times." if ap.get("referenced") else " and the text refers to none.")
        rows = "".join(f"<tr><td><code>{E(x['id'])}</code><br><span class='mut'>p. {x['page']}</span></td><td>{E(x['text'])}</td><td>{E(x.get('may_hold') or '')}</td><td>{', '.join(f'<code>{E(u)}</code>' for u in x.get('unit_ids') or []) or '<span class=mut>—</span>'}</td></tr>" for x in ap.get("pointers") or [])
        return f"<p>{E(head)}</p>" + (f"<div class='tablewrap'><table><thead><tr><th>pointer</th><th>sentence</th><th>what it may hold</th><th>units it may inform</th></tr></thead><tbody>{rows}</tbody></table></div>" if rows else "")

    def render(self):
        d, pool = self.d, self.pool
        authors = pool.get("authors") or []
        if isinstance(authors, str):
            authors = [a.strip(" '\"") for a in authors.strip("[]").split(",") if a.strip()]
        by = (f"{authors[0]} et al." if len(authors) > 3 else ", ".join(authors)) if authors else ""
        doi = pool.get("doi") or ""
        n_num = sum(1 for a in d["atomic_claims"] if a.get("number"))
        n_ver = sum(1 for c in d["chains"] if c.get("verified"))
        n_ch = sum(1 for c in d["chains"] if c.get("verified") is not None)        # numbers that name an estimate; counts, model names and figure numbers are left out
        n_other = sum(1 for c in d["chains"] if c.get("verified") is None)
        summ = self.summary_section()
        # the row of section buttons under the navigation, as on the other pages (the user, 3 Dec 2026): the numbered sections
        # only; the summary and the abstract are right under the buttons
        pills = [
            ("task-overview", "1", "Task overview"), ("claims", "2", "Abstract claims"), ("main-estimates", "3", "Main estimates"), ("results-by-task", "4", "Results by task")]
        rows = []
        for a, n, t in pills:
            num = '<span class="jump-num">' + n + '</span>' if n else ""
            rows.append('    <a class="jump-pill' + (" p" + n if n else "") + '" href="#' + a + '">' + num + t + '</a>\n')
        jump = ('<div class="wrap jump-bar">\n  <a class="jump-back" href="../papers.html#p-' + E(d["record_id"]) + '">← Database</a>\n'
                '  <span class="meta">Jump to:</span>\n  <div class="jump-pills" aria-label="Jump to section">\n' + "".join(rows) + "  </div>\n</div>\n")
        return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light only">
<meta name="robots" content="noindex, nofollow">
<title>{E(d['title'][:80])}</title>
<meta name="description" content="The study's units, the abstract's claims traced to printed cells, and the evidence on each task.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet" media="print" onload="this.media=\'all\'">
<link rel="stylesheet" href="../css/style.css">
<script src="../js/gate.js"></script>
<style>
:root{{--task:#c1e2ff;--unit:#f4e5c8;--arm:#c4e6dd;--ref:#9fd0c0;--ok:#1b6b3a;--bad:#a63d3d;--num:#6b4d00;--numbg:#fff2a8;--agg:#4f4484;--aggbg:#e5e3f1;--code:#f1f1f1}}
.pp main{{max-width:1120px;margin:0 auto;padding-block:8px 60px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
.pp h2{{font-family:var(--serif);font-weight:500;font-size:1.4rem;margin:40px 0 10px;border-bottom:1px solid var(--line);padding-bottom:4px;text-wrap:balance}}
.pp h4.task{{font-family:var(--serif);font-weight:500;font-size:1.1rem;margin:0 0 6px}}
.pp .mut{{color:var(--muted)}}.pp code{{background:var(--code);padding:1px 5px;border-radius:4px;font-size:.9em;overflow-wrap:anywhere}}
.pp table{{border-collapse:collapse;width:100%;font-size:14px}}.pp th,.pp td{{text-align:left;vertical-align:top;padding:6px 8px;border-bottom:1px solid var(--line)}}.pp th{{color:var(--muted);font-weight:500}}
.pp .tablewrap{{overflow-x:auto}}.pp .card{{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0;min-width:0;overflow-wrap:anywhere}}
.pp .sent{{margin:18px 0}}.pp .chain{{border-left:3px solid var(--line);padding:6px 10px;margin:8px 0;min-width:0}}.pp .cells{{display:block;overflow-x:auto;width:auto;margin:6px 0}}.pp .cells td,.pp .cells th{{padding:3px 8px}}
.pp .chip{{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:0 8px;font-size:12px;margin-left:4px}}.pp .chip.ok{{color:var(--ok);border-color:var(--ok)}}.pp .chip.bad{{color:var(--bad);border-color:var(--bad)}}
.pp .chip.num{{color:var(--num);background:var(--numbg);border-color:transparent}}.pp .chip.agg{{color:var(--agg);background:var(--aggbg);border-color:transparent}}
.pp .role{{font-size:11px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}}.pp .role.main{{color:var(--ok)}}
.pp svg text{{font:12px var(--sans,Inter,system-ui,sans-serif);fill:var(--ink)}}.pp svg .hd{{fill:var(--muted);font-size:11px;letter-spacing:.04em;text-transform:uppercase}}.pp svg .mut{{fill:var(--muted)}}
.pp svg .lk{{fill:none;stroke:var(--line);stroke-width:1.2}}.pp svg .lk.ref{{stroke-dasharray:4 3}}.pp svg rect{{stroke:var(--stroke);stroke-width:.6}}.pp svg .nt{{fill:var(--task)}}.pp svg .nu{{fill:var(--unit)}}.pp svg .na{{fill:var(--arm)}}.pp svg .nr{{fill:var(--ref)}}
.pp ul.ev{{padding-left:18px}}.pp ul.ev li{{margin:3px 0}}.pp li.miss{{color:var(--muted)}}.pp details{{margin:6px 0}}.pp summary{{cursor:pointer}}
.pp .onet ul{{margin:2px 0 8px;padding-left:18px}}.pp img.tree{{max-width:100%;border:1px solid var(--line);border-radius:8px;background:#fff}}
.pp .hero h1{{font-size:clamp(1.4rem,2.6vw,2rem);line-height:1.15;margin:4px 0 6px;max-width:64ch}}.pp .hero.small .wrap{{padding-block:22px 18px}}.pp .hero .lede{{font-size:1rem;margin:0}}
.pp .facts{{margin:10px 0}}
.pp .abs-sent{{font-family:var(--serif);font-style:italic;font-size:17px;line-height:1.55;margin:0 0 4px;max-width:75ch}}.pp .sent{{margin:22px 0;padding-left:12px;border-left:3px solid var(--line)}}.pp ul.claims{{padding-left:18px}}.pp ul.claims li{{margin:10px 0}}.pp .match{{margin:4px 0 0}}.pp .small{{font-size:13.5px}}
.pp .sum{{margin:22px 0 4px;max-width:75ch}}.pp .sum p:first-child{{font-family:var(--serif);font-size:17px;line-height:1.55;color:var(--ink);margin:0 0 6px}}.pp .sum p.mut{{font-size:12.5px;margin:0}}
.pp table.mains td{{vertical-align:top}}.pp td.num{{position:relative;cursor:help;white-space:nowrap}}
.pp .hv{{display:none;position:absolute;right:0;top:100%;z-index:20;width:min(620px,88vw);background:var(--paper);border:1px solid var(--stroke);border-radius:10px;padding:10px 14px;box-shadow:0 8px 28px rgba(0,0,0,.14);font-size:13px;line-height:1.45;text-align:left;white-space:normal;overflow-wrap:anywhere}}
.pp tr.est:hover .hv,.pp tr.est:focus-within .hv,.pp tr.est.open .hv{{display:block}}.pp .hvh{{font-weight:600;margin:8px 0 2px;color:var(--muted);font-size:11.5px;letter-spacing:.04em;text-transform:uppercase}}.pp .hvh:first-child{{margin-top:0}}
.pp .hv ul{{margin:2px 0;padding-left:16px}}.pp .hv li{{margin:3px 0}}
@media (max-width: 720px){{.pp table.mains{{display:block;overflow-x:auto;max-width:100%}}.pp .hv{{position:fixed;left:12px;right:12px;bottom:12px;top:auto;width:auto;max-height:60vh;overflow:auto}}}}
</style>
</head>
<body class="pp">
<header class="hero small">
  <div class="wrap">
    <div class="eyebrow">A Living Literature Review · AI and Work · one study</div>
    <h1>{E(d['title'])}</h1>
    <p class="lede">{E(by)}{(' · ' + E(pool.get('venue') or '')) if pool.get('venue') else ''}{(' · ' + str(pool.get('year'))) if pool.get('year') else ''}{(f' · <a href="https://doi.org/{E(doi)}" target="_blank" rel="noopener">doi:{E(doi)}</a>') if doi else ''}</p>
  </div>
</header>
<nav class="topnav wrap" aria-label="Pages">
  <span class="brand">metalens · evidence</span>
  <a href="../index.html">Home</a><a href="../analysis.html">Experimental Evidence</a><a href="../adoption.html">Adoption &amp; Exposure</a><a href="../labor_market.html">Labor Market Impacts</a><a href="../papers.html">Database</a><a href="../about.html">About</a><a class="nav-beta" href="../explore.html">Explore with AI <span class="beta">Beta</span></a><a href="../methods.html">Methods</a><a class="nav-cta" href="https://docs.google.com/forms/d/e/1FAIpQLSfe2PfUypnz-4T6mcht0BbQNWQiSBR8vNxnSIuf0DulX8NbUg/viewform" target="_blank" rel="noopener">Sign up for updates</a>
</nav>
{jump}<main>
<h2 id="study-overview">Overview</h2>
<div class="db-card study-top" id="overview" data-rid="{E(d['record_id'])}">{self.facts()}</div>
{summ}<h2 id="task-overview">1 · Task overview</h2>
<p class="mut">Left the tasks, middle the study's outcomes (one node per outcome category, its measures under it), right the arms. A link from a task to an outcome means that outcome was measured on that task; the units in the tables below are those pairings. Dashed links lead to a reference arm.</p>
<div class="card">{self.graph_svg()}</div>

<h2 id="claims">2 · What the abstract claims</h2>
<p class="mut">Each sentence of the abstract that states a result; under it where the introduction and the conclusion restate it, and the estimands and estimates the claim was matched to, with whether its numbers could be reproduced from the printed cells.</p>
{self.claims_section()}

<h2 id="main-estimates">3 · Main estimates</h2>
<p class="mut">One row per main estimate the analysis figures use (the release's headline rule), the number as the paper reports it. Hover a number (or tap it) for where it comes from, how a claimed number was calculated from it, and the sentences that state it; the units the rule passed over are folded below the table.</p>
{self.main_estimates_table()}

<h2 id="results-by-task">4 · The results as reported, by task</h2>
<p class="mut">From the current release: per task its arms and the main estimates as reported, one table per treatment arm; a cell's tint is the sign of the effect once the better side is known, and hovering a cell shows the passage it was read from.</p>
<article class="paper" id="results" data-rid="{E(d['record_id'])}"><p class="mut">loading the release…</p></article>
<div id="panel"></div>
</main>
<script>document.querySelectorAll("tr.est").forEach((tr) => tr.addEventListener("click", () => tr.classList.toggle("open")));</script>
<script src="../lib/d3.v7.min.js"></script>
<script type="module" src="../js/study-results.js"></script>
</body>
</html>
"""


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", help="record ids, one per line: only these papers get a page (default: every trial); pages of other papers are removed")
    a = ap.parse_args()
    keep = set(Path(a.ids).read_text().split()) if a.ids else None
    PAGES.mkdir(parents=True, exist_ok=True)
    pool = load_pool()
    cfg = json.loads((ROOT / "dashboard" / "data" / "config.json").read_text(encoding="utf-8"))
    hp = ROOT / "dashboard" / "data" / cfg["release"] / "headlines.json"
    heads_all = (json.loads(hp.read_text(encoding="utf-8")).get("papers") or {}) if hp.exists() else {}
    pages = {}
    for f in sorted(PLAN.glob("trial_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        rid = d["record_id"]
        if keep is not None and rid not in keep:
            continue
        rec = json.loads((SPLIT / rid / "record.json").read_text(encoding="utf-8"))
        rec = rec.get("record", rec)
        op = SPLIT / rid / "onet.json"
        onet = json.loads(op.read_text(encoding="utf-8")) if op.exists() else {}
        page = Page(d, rec, onet, pool.get(rid) or {}, (heads_all.get(rid) or {}).get("headlines") or []).render()
        (PAGES / f"{rid}.html").write_text(page, encoding="utf-8")
        pages[rid] = f"papers/{rid}.html"
        print(f"  {rid} {d['title'][:60]} ({len(page) // 1024} KB)")
    for stale in PAGES.glob("*.html"):                          # a paper no longer on the dashboard loses its page
        if stale.stem not in pages:
            stale.unlink(); print(f"  {stale.name} removed")
    (PAGES / "pages.json").write_text(json.dumps(pages, indent=1), encoding="utf-8")
    print(f"{len(pages)} pages -> {PAGES.relative_to(ROOT)}/ and pages.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
