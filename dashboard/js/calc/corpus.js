// corpus.js — the numbers of the section "The corpus": the tasks by the role the AI played, and the studies by who did the work,
// by their expertise and by research design.
import { code } from "../derive.js";
import { tailRank } from "./common.js";

const d3 = window.d3;
const fv = (x) => (x && typeof x === "object" && "value" in x ? x.value : x);

// the category of an estimate under each field: a field of its AI arm, or of its study
export const valueOf = {
  task_label: (d) => d.taskLabel || "other",
  ai_role: (d) => (d.arm ? code(d.arm.get("ai_role")) || "none" : "none"),
  sample_population_type: (d) => (d.arm ? code(d.arm.get("sample_population_type")) : ""),
  sample_expertise: (d) => (d.arm ? code(d.arm.get("sample_expertise")) : ""),
  research_design: (d) => code(fv((d.fields || {}).research_design)) || "",
  scale: (d) => code(fv((d.fields || {}).scale)) || "",
  peer_reviewed: (d) => code(fv((d.fields || {}).peer_reviewed)) || "",       // yes | no, from the venue (scripts/dashboard/peer_reviewed.py)
  is_agentic: (d) => (d.arm ? (fv(d.arm.get("is_agentic")) === true ? "agentic" : "not agentic") : ""),
};

// Tasks by AI role: every task with a main full-sample estimate, under its task type and the role of the estimate's AI arm; a
// type or role outside the coded options counts under "other" (its own term kept). A cell holds its tasks, studies and arms.
const blank = (task, role) => ({ task, role, tasks: new Set(), peer: new Set(), taskNames: new Set(), papers: new Set(), rids: new Set(), arms: new Map(), armStudy: new Map(), terms: new Set(), page: new Map(), byStudy: new Map() });
export function taskRoleCells(model, taskOptions, roleOptions, rid) {
  const fold = (v, options) => (v && options.has(v) ? v : "other");
  const cells = new Map();
  for (const d of model.rows) {
    if (d.role !== "main" || !d.arm || d.subgroupRow) continue;
    const roleRaw = valueOf.ai_role(d), taskRaw = d.taskLabel || "other";
    const role = fold(roleRaw, roleOptions), task = fold(taskRaw, taskOptions);
    const k = `${task}|${role}`;
    if (!cells.has(k)) cells.set(k, blank(task, role));
    const c = cells.get(k), arm = `${d.rec.id}|${d.arm.get("arm_id")}`;
    c.tasks.add(`${d.rec.id}|${d.task}`); if (valueOf.peer_reviewed(d) === "yes") c.peer.add(`${d.rec.id}|${d.task}`);    // the tasks of peer-reviewed studies: the inner circle (the user, 3 Dec 2026)
    if (d.taskName) c.taskNames.add(d.taskName); c.papers.add(d.study); c.arms.set(arm, d.arm); c.armStudy.set(arm, d.study);
    if (rid(d)) { c.rids.add(rid(d)); if (!c.page.has(d.study)) c.page.set(d.study, rid(d)); }      // the study's page (papers/<id>.html)
    if (!c.byStudy.has(d.study)) c.byStudy.set(d.study, new Set()); if (d.taskName) c.byStudy.get(d.study).add(d.taskName);
    if (task === "other" && taskRaw !== "other") c.terms.add(`task: ${taskRaw}`);
    if (role === "other" && roleRaw !== "other") c.terms.add(`role: ${roleRaw}`);
  }
  const studiesByTask = new Map();
  for (const c of cells.values()) {
    c.nt = c.tasks.size; c.ns = c.papers.size; c.np = c.peer.size;
    if (!studiesByTask.has(c.task)) studiesByTask.set(c.task, new Set());
    for (const p of c.papers) studiesByTask.get(c.task).add(p);
  }
  const all = [...cells.values()];
  const taskTotal = (v) => d3.sum(all.filter((c) => c.task === v), (c) => c.nt), roleTotal = (v) => d3.sum(all.filter((c) => c.role === v), (c) => c.nt);
  // the task types by their number of studies, bundles, general work and other last; the roles by their number of tasks
  const tasks = [...studiesByTask.keys()].sort((a, b) => tailRank(a) - tailRank(b) || studiesByTask.get(b).size - studiesByTask.get(a).size || taskTotal(b) - taskTotal(a));
  const roles = [...new Set(all.map((c) => c.role))].sort((a, b) => (a === "other") - (b === "other") || roleTotal(b) - roleTotal(a));
  return { cells, studiesByTask, tasks, roles, taskTotal, roleTotal,
    studies: new Set(all.flatMap((c) => [...c.papers])).size, taskCount: new Set(all.flatMap((c) => [...c.tasks])).size,
    tasksOfRole: (r) => new Set(all.filter((c) => c.role === r).flatMap((c) => [...c.tasks])).size,
    studiesOfRole: (r) => new Set(all.filter((c) => c.role === r).flatMap((c) => [...c.papers])).size };
}
// several task types as one row: per role, the union of their tasks, studies and arms
export function mergeTasks(cells, taskTypes, key) {
  const which = new Set(taskTypes), agg = new Map(), kept = [];
  for (const c of cells.values()) {
    if (!which.has(c.task)) { kept.push(c); continue; }
    if (!agg.has(c.role)) agg.set(c.role, blank(key, c.role));
    const a = agg.get(c.role);
    for (const f of ["tasks", "peer", "taskNames", "papers", "terms", "rids"]) for (const v of c[f]) a[f].add(v);
    for (const f of ["arms", "armStudy", "page"]) for (const [k, v] of c[f]) if (f !== "page" || !a[f].has(k)) a[f].set(k, v);
    for (const [st, ts] of c.byStudy) { if (!a.byStudy.has(st)) a.byStudy.set(st, new Set()); for (const t of ts) a.byStudy.get(st).add(t); }
  }
  for (const a of agg.values()) { a.nt = a.tasks.size; a.ns = a.papers.size; a.np = a.peer.size; }
  return kept.concat([...agg.values()]);
}

// Studies per category of a field: a study counts under each category its estimates' AI arms have. A category with fewer than
// two studies, or coded as "other: …", is counted under Other.
export const OTHER_BAR = "__other__";
export function studiesBy(rows, field, rid) {
  const groups = new Map(), rids = new Map();
  for (const d of rows) {
    const v = valueOf[field](d); if (!v) continue;
    if (!groups.has(v)) { groups.set(v, new Set()); rids.set(v, new Set()); }
    groups.get(v).add(d.study); if (rid(d)) rids.get(v).add(rid(d));
  }
  let data = [...groups.entries()].map(([v, ps]) => ({ v, n: ps.size, papers: [...ps], rids: [...rids.get(v)] }));
  const small = data.filter((d) => d.n < 2 || /^other\b/i.test(String(d.v)));
  if (small.length) {
    const ps = new Set(small.flatMap((d) => d.papers));
    data = data.filter((d) => !small.includes(d)).concat([{ v: OTHER_BAR, codes: small.map((d) => d.v), n: ps.size, papers: [...ps], rids: [] }]);
  }
  data.sort((a, b) => (a.v === OTHER_BAR) - (b.v === OTHER_BAR) || b.n - a.n);
  return { data, studies: new Set(data.flatMap((d) => d.papers)).size };
}
