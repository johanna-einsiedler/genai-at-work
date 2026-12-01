// check.js — what the page checks of a model-written answer before showing it (the Exploratory tab, 1 Dec 2026). The rules
// are those of the section overviews (scripts/analysis/section_summary.py check(), scripts/extraction/claims.py numbers_in),
// carried over to the browser because here the text is written while the reader waits:
//   - every number a sentence states must be a number of the figure it sits under (its paragraph, its registered data, the
//     words that say what it shows), as written there or rounded to the decimals the sentence uses;
//   - every sentence must cite something, and only ids the figure's data hold (the figure itself, a study, an estimate);
//   - a sentence that compares groups or names a direction carries its claim in a small form, evaluated on the table.
// A sentence that fails is not removed: it is shown marked, with the reason (the user, 1 Dec 2026). What is said about a
// single study beyond its numbers is checked against the study's passages by a second call (not in this file).
export const FIGURE = "explore.result";
const NUMTOK = /(?<![A-Za-z\d.])[-−–]?\d[\d,]*(?:\.\d+)?%?/g;
const WORDS = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12, half: 0.5, twice: 2, double: 2, doubled: 2, doubles: 2, triple: 3, tripled: 3, thrice: 3, quarter: 0.25 };
const COUNTS = new Set(["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]);
const MODEL_NAME = /\b[A-Za-z]+[-‑]\d[\w.]*/g;            // GPT-4, Claude-3.5: a name, not a quantity
const RID = /^[0-9a-f]{12}$/, EST = /^[0-9a-f]{12}:.+$/;

// the quantities a run of text states, as { tok, v (absolute value), d (decimals) }; years left out unless asked
export function numbersIn(text, years = false) {
  const out = [];
  for (const m of String(text || "").matchAll(NUMTOK)) {
    const tok = m[0].replace(/,/g, "").replace(/%$/, "").replace(/^[-−–]/, ""), v = Number(tok);
    if (!Number.isFinite(v)) continue;
    if (!years && Number.isInteger(v) && v >= 1950 && v <= 2049) continue;
    out.push({ tok: m[0], v, d: tok.includes(".") ? tok.split(".")[1].length : 0 });
  }
  for (const w of String(text || "").toLowerCase().match(/[a-z]+/g) || []) if (w in WORDS) out.push({ tok: w, v: WORDS[w], d: Number.isInteger(WORDS[w]) ? 0 : 2 });
  return out;
}
const round = (x, d) => { const f = 10 ** d; return Math.round((x + Number.EPSILON) * f) / f; };
const foundIn = (v, d, pool) => { for (const x of pool) if (Math.abs(x - v) < 1e-9 || Math.abs(round(x, d) - v) < 1e-9) return true; return false; };

// the study and estimate ids anywhere in a figure's data
export function idsIn(data) {
  const rids = new Set(), ests = new Set();
  const walk = (x) => {
    if (Array.isArray(x)) { x.forEach(walk); return; }
    if (!x || typeof x !== "object") return;
    if (typeof x.rid === "string" && RID.test(x.rid)) rids.add(x.rid);
    for (const r of x.rids || []) if (typeof r === "string" && RID.test(r)) rids.add(r);
    if (typeof x.id === "string" && EST.test(x.id)) ests.add(x.id);
    Object.values(x).forEach(walk);
  };
  walk(data);
  return { rids, ests };
}

// a claim { a, b, measure, relation } on the figure's groups: { ok: true | false | null, why }
export function evalClaim(c, data) {
  if (!c || !c.relation) return { ok: null, why: "" };
  const groups = (data && data.groups) || [];
  const find = (k) => { k = String(k || "").trim().toLowerCase(); return k ? groups.find((g) => String(g.key).toLowerCase() === k || String(g.label).toLowerCase() === k) : null; };
  const A = find(c.a), B = find(c.b), m = c.measure;
  if (c.a && !A) return { ok: null, why: `the claim names a group the figure does not have (${c.a})` };
  if (c.b && !B) return { ok: null, why: `the claim names a group the figure does not have (${c.b})` };
  const src = A || data || {};
  if (c.relation === "majority_better" || c.relation === "majority_not_better") {
    const better = src.favour_ai ?? src.significantly_better, of = src.estimates ?? src.units;
    if (better == null || !of) return { ok: null, why: "the figure has no count to settle this" };
    const maj = better > of / 2;
    return { ok: c.relation === "majority_better" ? maj : !maj, why: `${better} of ${of}` };
  }
  const va = src[m];
  if (typeof va !== "number") return { ok: null, why: `the figure has no ${m || "measure"} for this` };
  if (c.relation === "positive") return { ok: va > 0, why: `${m} is ${va}` };
  if (c.relation === "negative") return { ok: va < 0, why: `${m} is ${va}` };
  if (!B) return { ok: null, why: "the claim compares with a group it does not name" };
  const vb = B[m];
  if (typeof vb !== "number") return { ok: null, why: `the figure has no ${m} for ${B.label}` };
  const ok = c.relation === "higher" ? va > vb : c.relation === "lower" ? va < vb : va === vb;
  return { ok, why: `${m}: ${va} for ${A.label}, ${vb} for ${B.label}` };
}

// sentences: what the writer returned; registered: { text, data } of the figure (shared.js findings); extra: further text of
// the page whose numbers count (what the figure shows). Returns the sentences with `flags` (the reasons a sentence is not
// confirmed) and the tallies for the status line.
export function checkAnswer(sentences, registered, extra = "") {
  const data = (registered && registered.data) || {};
  const seen = new Set(numbersIn(`${(registered && registered.text) || ""}\n${JSON.stringify(data)}\n${extra}`, true).map((x) => x.v));
  const { rids, ests } = idsIn(data), scope = new Set([FIGURE, ...rids, ...ests]);
  const tally = { sentences: 0, numbers: 0, numbers_ok: 0, cites: 0, claims: 0, claims_ok: 0, flagged: 0 };
  const out = (sentences || []).map((s) => {
    const text = String(s.text || "").trim(), flags = [];
    const cites = (s.cites || []).map((c) => String(c).trim().replace(/^[`[\]]+|[`[\]]+$/g, "")).filter(Boolean);
    const bad = cites.filter((c) => !scope.has(c));
    if (!cites.length) flags.push("it cites nothing");
    else if (bad.length) flags.push(`it cites what the figure does not hold (${bad.join(", ")})`);
    const nums = numbersIn(text.replace(MODEL_NAME, "")).filter((x) => !COUNTS.has(x.tok.toLowerCase())).map((x) => ({ number: x.tok, ok: foundIn(x.v, x.d, seen) }));
    const missing = nums.filter((n) => !n.ok).map((n) => n.number);
    if (missing.length) flags.push(`${missing.length === 1 ? "the number" : "the numbers"} ${missing.join(", ")} ${missing.length === 1 ? "is" : "are"} not in the figure's data`);
    let claim = null;
    if (s.claim && s.claim.relation) {
      claim = { ...s.claim, ...evalClaim(s.claim, data) }; tally.claims += 1;
      if (claim.ok === true) tally.claims_ok += 1;
      else if (claim.ok === false) flags.push(`the comparison does not hold on the table (${claim.why})`);
      else flags.push(`the comparison could not be checked: ${claim.why}`);
    }
    tally.sentences += 1; tally.numbers += nums.length; tally.numbers_ok += nums.filter((n) => n.ok).length; tally.cites += cites.filter((c) => scope.has(c)).length;
    if (flags.length) tally.flagged += 1;
    return { text, cites: cites.filter((c) => scope.has(c)), kind: s.kind || "aggregate", numbers: nums, claim, flags };
  });
  return { sentences: out, tally };
}
