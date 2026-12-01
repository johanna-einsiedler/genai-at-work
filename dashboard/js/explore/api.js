// api.js — the Exploratory tab's calls to its proxy (cloudflare/explore-worker; on a developer's machine the stand-in
// scripts/dashboard/explore_dev_server.py). The page sends a question, never a prompt: prompts, schemas and the model are
// fixed on the other side. What comes back is a request (explore/spec.js) that the page checks and computes itself.
const LOCAL = /^(127\.0\.0\.1|localhost)$/;

// where the proxy is: data/config.json explore_api; a page served locally may name a local stand-in with ?api=
export function apiBase(cfg) {
  const p = new URLSearchParams(location.search).get("api");
  if (p && LOCAL.test(location.hostname) && /^http:\/\/(127\.0\.0\.1|localhost):\d+$/.test(p)) return p;
  return (cfg && cfg.explore_api) || null;
}

async function post(base, route, body) {
  let r;
  try { r = await fetch(`${base}/${route}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) }); }
  catch (e) { throw new Error("the question service cannot be reached"); }
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error || `the question service answered ${r.status}`);
  return j;
}

// a question -> { answerable, request } or { answerable: false, cannot, try_instead }; retry = { previous, errors } when the
// page could not compute the first request
export const plan = (base, question, retry) => post(base, "plan", { question, ...(retry || {}) });

// the figure's own paragraph and numbers -> { sentences: [{ text, cites, numbers, kind, claim? }], model, prompt }
export const write = (base, body) => post(base, "write", body);
