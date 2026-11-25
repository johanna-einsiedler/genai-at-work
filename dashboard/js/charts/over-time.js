// over-time.js — the effects against time, drawn as the direction figure above (the user, 25 Nov 2026): per kind of
// performance outcome (time saved, output quality) one diverging bar per year — worse to the left of zero, better to the right,
// no clear effect as a band across zero; estimates without a test are left out. Years by when the paper appeared or, switched,
// when the study started. The same mode (headline, main specifications, all), the same split and the same "count each study
// once" as the direction figure.
import { legend, countLine, esc, findings, andList, lc, describeCount, summarizeList } from "./shared.js";
import { drawDiverging, classifyDirection, studyUnits, countModeNow, directionRows, DIR } from "./radial.js";

const d3 = window.d3;
let basis = "published";          // "published" | "ran"
const KINDS = ["productivity_time", "productivity_quality"];      // the performance effects, as pooled

function yearOf(s) {
  const m = /^(\d{4})/.exec(String(s || ""));
  return m ? +m[1] : null;
}

export function drawOverTime(root, model, opts) {
  const { tips, classLabel, split, state } = opts;
  root.innerHTML = "";
  const h = document.createElement("h3"); h.textContent = "Effects over time"; root.appendChild(h);
  const cap = document.createElement("p"); cap.className = "caption";
  cap.textContent = "The time-saved and output-quality estimates by the year their paper appeared or, switched, the year the study started, drawn as the figure above: worse to the left of zero, better to the right, no clear effect across it. Estimates without a test are left out.";
  root.appendChild(cap);
  const paperOf = new Map(model.papers.map((p) => [p.title, p]));
  const yearOfRow = (d) => { const p = paperOf.get(d.title); return p ? yearOf(basis === "ran" ? p.ran : (p.date || p.year)) : null; };
  const kindOf = (d) => d.findingType || "other";
  const byStudy = countModeNow() === "studies";
  const base = directionRows(model, KINDS, state.mode).filter((d) => yearOfRow(d) != null && (!split || split.of(d)));
  const nRan = new Set(directionRows(model, KINDS, state.mode).filter((d) => { const p = paperOf.get(d.title); return p && p.ran; }).map((d) => d.title)).size;
  const nAll = new Set(directionRows(model, KINDS, state.mode).map((d) => d.title)).size;

  const ctl = document.createElement("div"); ctl.className = "controls";
  ctl.innerHTML = `<button class="seg${basis === "published" ? " on" : ""}" type="button" data-b="published">When the paper appeared</button>`
    + `<button class="seg${basis === "ran" ? " on" : ""}" type="button" data-b="ran">When the study started (${nRan} of ${nAll} studies)</button>`;
  ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { basis = b.dataset.b; drawOverTime(root, model, opts); }));
  root.appendChild(ctl);
  const dirs = byStudy ? ["improved", "null", "mixed", "worse"] : ["improved", "null", "worse"];
  legend(root, split ? dirs.flatMap((k) => ["a", "b"].map((g) => ({ label: `${DIR[k].short} · ${split[g].label}`, colour: DIR[k][g] })))
    : dirs.map((k) => ({ label: DIR[k].label, colour: DIR[k].one })));

  const unit = byStudy ? "studies" : "estimates";
  const lines = [], reg = [];
  let drawn = 0, untested = 0;
  for (const k of KINDS) {
    let rs = base.filter((d) => kindOf(d) === k);
    if (byStudy) rs = studyUnits(rs, (d) => `${d.study}${split ? `|${split.of(d)}` : ""}`);
    const tested = rs.filter((d) => { const c = classifyDirection(d); return c && c !== "notest"; });
    untested += rs.length - tested.length; drawn += tested.length;
    if (!tested.length) continue;
    const years = d3.groups(tested, yearOfRow).sort((a, b) => a[0] - b[0]);
    const cell = document.createElement("div"); cell.className = "body"; root.appendChild(cell);
    const title = document.createElement("p"); title.className = "label"; title.style.fontWeight = "600";
    title.textContent = `${classLabel(k)} · ${new Set(tested.map((d) => d.study)).size} studies, ${tested.length} ${byStudy ? "study units" : "estimates"} with a test`;
    cell.appendChild(title);
    drawDiverging(cell, years, {
      title: `${classLabel(k)} over time`, split, tips, unit,
      label: (y) => String(y),
      sub: (y, ys) => { const ns = new Set(ys.map((d) => d.study)).size; return `${ns} stud${ns === 1 ? "y" : "ies"} · ${ys.length} ${byStudy ? "units" : "est."}`; },
      describe: (s) => {
        const papers = [...new Set(s.items.map((d) => d.study))];
        const d = describeCount(`${classLabel(k)} · ${s.k} · ${DIR[s.dir].label}${s.grp ? ` · ${split[s.grp].label}` : ""}`, unit, `${s.items.length}`, papers,
          s.items.slice(0, 3).map((it) => ({ unit: "results", row: it.i })), [{ column: "measure", label: "Outcome", value: null }]);
        d.note = `Studies: ${summarizeList(papers, 8)}`;
        return d;
      },
    });
    // the paragraph: per kind, the share significantly better in each year
    const share = years.map(([y, ys]) => `${Math.round((100 * ys.filter((d) => classifyDirection(d) === "improved").length) / ys.length)}% of ${ys.length} in ${y}`);
    lines.push(`for ${lc(classLabel(k))} the share significantly better is ${andList(share)}`);
    reg.push({ kind: k, label: classLabel(k), by_year: years.map(([y, ys]) => ({ year: y, [unit]: ys.length, significantly_better: ys.filter((d) => classifyDirection(d) === "improved").length,
      significantly_worse: ys.filter((d) => classifyDirection(d) === "worse").length, no_clear_difference: ys.filter((d) => classifyDirection(d) === "null").length })) });
  }
  if (!drawn) { const p = document.createElement("p"); p.className = "muted small"; p.textContent = "No dated estimates with a test under the current settings."; root.appendChild(p); }
  findings(root, lines.length ? `By the year the ${basis === "ran" ? "study started" : "paper appeared"}, ${andList(lines)}. Few studies per year, many of them from a handful of papers: read it as a description of the papers so far, not as a trend.`
    : "Too few dated estimates with a test to compare years.",
  { key: "effects.over_time", data: { basis: basis === "ran" ? "the year the study started" : "the year the paper appeared", count: unit, split: split ? split.label : null, by_kind: reg } });
  countLine(root, `${drawn} ${unit} with a test and a ${basis === "ran" ? "study start" : "publication year"}${untested ? `; ${untested} without a test are left out` : ""}.`);
}
