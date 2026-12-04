#!/usr/bin/env python3
"""The tables the Exploratory tab's query service reads, exported from the page's own computed rows (2 Dec 2026).

    python3 -m scripts.dashboard.explore_tables [--url http://127.0.0.1:8899] [--release R]

The service (explore_service/) runs SQL that a language model writes. So that such a query cannot leave the dashboard's
rules, it reads nothing but what the page itself derives: this script opens the dashboard headless, loads the release as
the analysis page does (js/load.js, js/derive.js: the ladder's percent change, the direction, the headline pick) and
writes, per estimate the effects figures draw (people with the AI against people without it, on an outcome that has a
better direction), one flat row with its ids. The idea is wetlands-v2's: the live numbers are the precomputed ones by
construction (boettiger-lab/wetlands-v2 scripts/build-explorer-sql.sh).

  explore_service/data/estimates.json   one row per estimate: ids, study, task, outcome, the percent change, the direction,
                                        the headline flags, and the properties of its arm and study a question may group by
  explore_service/data/studies.json     one row per study: reference, year, venue, DOI, design fields
  explore_service/data/evidence.json    per estimate, up to three passages it was read from (200 characters each, as the
                                        release's evidence policy has it), with page and source
  explore_service/data/tables.json      what the tables hold: release, counts, the columns with their meaning and values

The tables of the site's two other data sets (the labour-market studies, the exposure measures) are written by
explore_more_tables.py, which this script runs at its end: they need no browser, and tables.json holds all three.
"""
import argparse
import json
import socket
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from ..extraction.taxonomy import KIND_FINDING  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DASH = ROOT / "dashboard"
OUT = ROOT / "explore_service" / "data"
GATE_KEY = "gate:ack:937b7aab297a"

EXPORT = r"""async () => {
  const [{ loadAll }, C, P, S, V, D] = await Promise.all([import("/js/load.js"), import("/js/calc/common.js"), import("/js/calc/percent.js"), import("/js/charts/shared.js"), import("/js/calc/corpus.js"), import("/js/derive.js")]);
  const ctx = await loadAll(), { model, tables, labelOf, release } = ctx;
  const rid = S.ridOf(model);
  // the effects figures' rule (main.js): people with the AI against people without it, on outcomes with a better direction
  const core = model.rows.filter((d) => d.role !== "reference" && d.aiVsNoAi && !d.neutral);
  const head = new Set(C.headlines(core).map((d) => d.i)), headScale = new Set(C.headlines(core.filter((d) => d.pct || d.g)).map((d) => d.i));
  const fv = (x) => (x && typeof x === "object" && "value" in x ? x.value : x);
  const sf = (d, k) => { const v = fv((d.fields || {})[k]); return v == null || v === "" ? null : D.code(v); };
  const mk = (d) => { const v = d.row.get("measure_kind"); return v == null || v === "" ? null : D.code(v); };      // the result row's own field (sf reads the study's)
  const DIR = { improved: "better", worse: "worse", null: "no_clear_effect", notest: "no_test" };
  const r1 = (v) => (v == null || !Number.isFinite(v) ? null : Math.round(v * 1e4) / 1e4);     // as computed: rounding to one decimal turns a change of +0.04% into no change
  const kindLabel = (k) => (k === "productivity_time" ? "Time saved" : labelOf(tables.results, "finding_type", k));
  const len = (release.meta.evidence_policy || {}).max_chars || 200;
  const estimates = [], evidence = {};
  for (const d of core) {
    const id = S.estId(d, rid(d)), kind = P.kindKey(d), tt = d.taskLabel || "other";
    estimates.push({
      est_id: id, rid: rid(d), study: d.study, year: d.paper && d.paper.year ? +d.paper.year : null,
      task: d.taskName || d.task, task_type: tt, task_type_label: labelOf(tables.entries, "task_label", tt),
      outcome_kind: kind, outcome_kind_label: kindLabel(kind), measure: d.measure, unit: d.unit || null,
      measure_kind: mk(d), measure_kind_label: mk(d) ? labelOf(tables.results, "measure_kind", mk(d)) : null,
      subgroup: d.subgroup || null, horizon: d.horizon || null,
      role: d.role, full_sample: !d.subgroupRow, is_headline: head.has(d.i), is_headline_on_scale: headScale.has(d.i),
      pct: d.pct ? r1(d.pct.v) : null, pct_lo: d.pct ? r1(d.pct.lo) : null, pct_hi: d.pct ? r1(d.pct.hi) : null, pct_how: d.pct ? d.pct.how : null,
      direction: d.dir ? DIR[d.dir] || null : null, p: d.p || null, as_reported: d.effReported ? `${d.effReported}${d.effUnits ? " " + d.effUnits : ""}` : null,
      arm: d.arm ? S.armLabel(d.arm) : null, compared_with: d.vs ? S.armLabel(d.vs) : (d.contrast === "pre_vs_post" ? "the same people before they had the AI" : null),
      ai_role: V.valueOf.ai_role(d), ai_role_label: labelOf(tables.arms, "ai_role", V.valueOf.ai_role(d)),
      who: V.valueOf.sample_population_type(d) || null, who_label: V.valueOf.sample_population_type(d) ? labelOf(tables.arms, "sample_population_type", V.valueOf.sample_population_type(d)) : null,
      expertise: V.valueOf.sample_expertise(d) || null, agentic: V.valueOf.is_agentic(d) === "agentic",
      design: V.valueOf.research_design(d) || null, randomised: /_rct$/.test(V.valueOf.research_design(d) || ""), peer_reviewed: V.valueOf.peer_reviewed(d) === "yes" ? true : V.valueOf.peer_reviewed(d) === "no" ? false : null,
      preregistered: sf(d, "preregistered"), incentivized: sf(d, "incentivized"), unit_of_analysis: sf(d, "unit_of_analysis"),
      reversed_design: !!d.reversed,
    });
    // the passages behind the estimate, as the tooltip resolves them (lib/metalens-dash.js quotes): the first item per cell, once each
    const desc = S.describeEstimate(d, d.pct ? "pct" : (d.g ? "g" : null), tables), seen = new Map();
    const add = (ev) => { if (!ev) return; if (ev.kind === "derived") { ev.inputs.forEach(add); return; }
      for (const it of (ev.items || []).slice(0, 1)) { const k = `${it.page}|${it.source}|${it.snippet}`; if (!seen.has(k)) seen.set(k, { page: it.page ?? null, source: (it.source || "").trim() || null, text: String(it.snippet || "").slice(0, len) }); } };
    for (const r of desc.rows || []) for (const c of desc.columns || []) add(release.evidenceOf(r.unit || release.unitDefault, r.row, c.column));
    evidence[id] = [...seen.values()].slice(0, 3);
  }
  const used = new Set(estimates.map((e) => e.rid));
  const studies = model.papers.filter((p) => used.has(p.rid)).map((p) => ({ rid: p.rid, study: p.study, title: p.title, year: p.year ? +p.year : null, venue: p.journal || null, doi: p.doi || null,
    authors: (p.authors || []).slice(0, 6).join("; ") || null }));
  return { release: ctx.cfg.release, release_number: (ctx.meta.release || {}).number, estimates, studies, evidence };
}"""

# what each column means, for the planner's prompt and the page's column labels; values are filled in from the data
COLUMNS = {
    "est_id": "the estimate's id (study id, a colon, the estimate's id in the paper's record); unique",
    "rid": "the study's id (12 characters)", "study": "the study's short reference, e.g. 'Noy & Zhang (2023)'", "year": "year of the paper",
    "task": "the task as the paper names it", "task_type": "the task type (code)", "task_type_label": "the task type (label)",
    "outcome_kind": "the kind of outcome (code)", "outcome_kind_label": "the kind of outcome (label)", "measure": "the outcome as the paper measures it", "unit": "the measure's unit, as free text ('minutes', '5-point Likert scale', 'points')",
    "measure_kind": "for an outcome of performance (time, quality, dispersion), what the measure counts (code); `rating` is a judgement of the work on a scale (a 1 to 7 quality score, a grade); NULL for the other outcomes (attitudes, well-being, adoption …), whose scale is named only in `unit`",
    "measure_kind_label": "what the measure counts (label)",
    "subgroup": "the subgroup the estimate is for; NULL for the full sample", "horizon": "when the outcome was measured, where the paper says",
    "role": "main (the paper's main specification), supporting or robustness", "full_sample": "true when the estimate is for the full sample, false for a subgroup",
    "is_headline": "true for the headline estimate: one per outcome kind, task and arm pair of a study. The default set for every figure",
    "is_headline_on_scale": "the headline estimate picked among the estimates that have a percent change or a standardised effect; use it instead of is_headline when the figure shows pct",
    "pct": "the AI arm's change against the no-AI arm in percent, positive when the AI arm did better; NULL when the estimate cannot be put on the percent scale (a rating or score on a scale, an index, a standardised effect, or a paper that prints no level to divide by); why is not recorded per estimate: `measure_kind` and `unit` show what the measure is",
    "pct_lo": "lower end of the 95% interval of pct, where the paper gives one", "pct_hi": "upper end of the 95% interval of pct", "pct_how": "how pct was obtained from what the paper prints",
    "direction": "better (the AI arm significantly better, p < 0.05), worse (significantly worse), no_clear_effect (tested, not significant), no_test (the paper gives no test); NULL when there is no effect to sign",
    "p": "the p-value as the paper prints it (text)", "as_reported": "the effect as the paper prints it (text)", "arm": "the AI arm", "compared_with": "the no-AI arm it is compared with",
    "ai_role": "what the AI did in the arm (code)", "ai_role_label": "what the AI did in the arm (label)", "who": "who did the task (code)", "who_label": "who did the task (label)",
    "expertise": "the expertise of the people in the arm", "agentic": "true when the AI acted as an agent", "design": "the study's research design (code)", "randomised": "true for a randomised design (a field, lab or online RCT)",
    "peer_reviewed": "true when the venue is peer reviewed, false when not", "preregistered": "yes, no or not_stated", "incentivized": "whether performance was incentivised: yes, no or not_stated",
    "unit_of_analysis": "individual, team, …", "reversed_design": "true when the paper sets people without the AI against people with it (a ban, a removal) and the estimate was turned round",
}
LISTED = ["task_type", "outcome_kind", "measure_kind", "role", "direction", "ai_role", "who", "expertise", "design", "preregistered", "incentivized", "unit_of_analysis"]


def export(url=None, release=None):
    from playwright.sync_api import sync_playwright
    srv = None
    if not url:
        s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1", "-d", str(DASH)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        url = f"http://127.0.0.1:{port}"
        for _ in range(60):
            try:
                socket.create_connection(("127.0.0.1", port), timeout=1).close(); break
            except OSError:
                time.sleep(0.25)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.add_init_script(f"try{{sessionStorage.setItem('{GATE_KEY}','ok')}}catch(e){{}}")
            pg.route("**/*", lambda r: r.abort() if "fonts.g" in r.request.url else r.continue_())
            pg.goto(f"{url}/about.html" + (f"?release={release}" if release else ""), wait_until="domcontentloaded", timeout=120000)
            pg.add_script_tag(url=f"{url}/lib/d3.v7.min.js")
            d = pg.evaluate(EXPORT)
            b.close()
        return d
    finally:
        if srv:
            srv.terminate()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", help="a server that already serves dashboard/"); ap.add_argument("--release")
    a = ap.parse_args()
    d = export(a.url, a.release)
    OUT.mkdir(parents=True, exist_ok=True)
    est = d["estimates"]
    for e in est:                                   # the taxonomy's eight measure kinds; a term a paper's record proposed beside them ("word count", "views") is "other"
        if e["measure_kind"] is not None and e["measure_kind"] not in KIND_FINDING:
            e["measure_kind"], e["measure_kind_label"] = "other", "Another measure"
    ids = [e["est_id"] for e in est]
    assert len(set(ids)) == len(ids), "estimate ids are not unique"
    (OUT / "estimates.json").write_text(json.dumps(est, ensure_ascii=False), encoding="utf-8")
    (OUT / "studies.json").write_text(json.dumps(d["studies"], ensure_ascii=False), encoding="utf-8")
    (OUT / "evidence.json").write_text(json.dumps(d["evidence"], ensure_ascii=False), encoding="utf-8")
    cols = []
    for name in est[0].keys():
        c = {"name": name, "meaning": COLUMNS.get(name, "")}
        if name in LISTED:
            label = name + "_label" if name + "_label" in est[0] else None
            seen = {}
            for e in est:
                v = e[name]
                if v is None:
                    continue
                seen.setdefault(v, {"value": v, "label": e[label] if label else None, "studies": set()})["studies"].add(e["rid"])
            c["values"] = sorted(({"value": x["value"], **({"label": x["label"]} if x["label"] else {}), "studies": len(x["studies"])} for x in seen.values()), key=lambda x: -x["studies"])
        cols.append(c)
    meta = {"release": d["release"], "release_number": d.get("release_number"), "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "estimates": len(est), "studies": len(d["studies"]), "headline": sum(1 for e in est if e["is_headline"]), "with_pct": sum(1 for e in est if e["pct"] is not None),
            "with_passage": sum(1 for v in d["evidence"].values() if v), "columns": cols,
            "study_columns": [{"name": k, "meaning": m} for k, m in (("rid", "the study's id"), ("study", "short reference"), ("title", "title"), ("year", "year"), ("venue", "journal or series"), ("doi", "DOI"), ("authors", "the first authors"))]}
    (OUT / "tables.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {meta['estimates']:,} estimates of {meta['studies']} studies ({meta['headline']:,} headline, {meta['with_pct']:,} with a percent change, {meta['with_passage']:,} with a passage); release {d['release']}")
    from . import explore_more_tables                 # the labour-market findings and the exposure measures; adds `datasets` to tables.json
    return explore_more_tables.main()


if __name__ == "__main__":
    sys.exit(main())
