// compare.js — pairwise judgments of task complexity: the pairs of data/<release>/pairwise.json, two cards side by
// side, one answer per dimension (A, same, B, cannot tell), kept per coder in localStorage and exported as JSON;
// a second tab shows the model's Bradley–Terry positions per dimension.
const d3 = window.d3;
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const OPTS = [["a", "A is more complex"], ["same", "same"], ["b", "B is more complex"], ["no_info", "not enough information"], ["unclear", "mixed / genuinely unclear"]];

async function main() {
  const DATA = new URL("../data/", import.meta.url);
  const cfg = await (await fetch(new URL("config.json", DATA), { cache: "no-cache" })).json();
  const P = await (await fetch(new URL(`${cfg.release}/pairwise.json`, DATA), { cache: "no-cache" })).json();
  const cards = Object.fromEntries(P.cards.map((c) => [c.id, c]));
  const state = { i: 0, who: "" };
  try { state.who = localStorage.getItem("pairwise:who") || ""; } catch (e) { /* none */ }
  $("#who").value = state.who;
  $("#who").addEventListener("input", () => { state.who = $("#who").value.trim(); try { localStorage.setItem("pairwise:who", state.who); } catch (e) { /* none */ } draw(); });
  const key = () => `pairwise:${state.who || "anonymous"}`;
  const load = () => { try { return JSON.parse(localStorage.getItem(key()) || "{}"); } catch (e) { return {}; } };
  const save = (obj) => { try { localStorage.setItem(key(), JSON.stringify(obj)); } catch (e) { /* storage blocked */ } };
  // a coder sees the pairs in an order fixed by their name, so two coders do not share the order
  const order = () => { const h = [...(state.who || "x")].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7); const idx = P.human_pairs.map((_, i) => i); let x = h; for (let i = idx.length - 1; i > 0; i--) { x = (x * 1664525 + 1013904223) >>> 0; const j = x % (i + 1); [idx[i], idx[j]] = [idx[j], idx[i]]; } return idx; };

  function cardHtml(c, side) {
    const fields = P.dims.map((d) => { const f = c.fields[d.code]; return f && f.value ? `<div class="k">${esc(d.title)}</div><div>${esc(f.value)}</div>${f.quote ? `<div class="q">“${esc(f.quote.slice(0, 220))}”</div>` : ""}` : ""; }).join("");
    const ev = c.evidence && c.evidence.length ? `<details><summary>${c.evidence.length} sentences from the paper</summary><ul>${c.evidence.map((e) => `<li>${esc(e)}</li>`).join("")}</ul></details>` : "";
    return `<div class="tcard ${side.toLowerCase()}"><div class="eyebrow">Card ${side}</div><h3>${esc(c.name)}</h3><div class="muted small">${esc(c.study)}${c.task_label ? ` · ${esc(String(c.task_label).replace(/^other:\s*/, "").replace(/_/g, " "))}` : ""}</div>
      ${c.description ? `<div class="k">What was done</div><div>${esc(c.description)}</div>` : ""}${c.sample ? `<div class="k">Who did it</div><div>${esc(c.sample)}</div>` : ""}${fields}${ev}</div>`;
  }

  function draw() {
    const idx = order(), n = idx.length, pr = P.human_pairs[idx[state.i]], ans = load();
    const done = idx.filter((k) => ans[P.human_pairs[k].pair_id] && P.dims.every((d) => ans[P.human_pairs[k].pair_id][d.code])).length;
    $("#progress").textContent = `${done} of ${n} pairs answered · pair ${state.i + 1}`;
    const cur = ans[pr.pair_id] || {};
    $("#pairbox").innerHTML = `<div class="pair">${cardHtml(cards[pr.a], "A")}${cardHtml(cards[pr.b], "B")}
      <div class="dims">${P.dims.map((d) => `<div class="dim" data-dim="${d.code}"><span class="name" tabindex="0">${esc(d.title)} <span class="i">i</span></span><div class="def"><b>More complex:</b> ${esc(d.more)}<br><b>Less complex:</b> ${esc(d.less)}</div>
        <div class="choice">${OPTS.map(([v, l]) => `<button data-v="${v}" class="${v} ${cur[d.code] === v ? "on" : ""}">${l}</button>`).join("")}</div></div>`).join("")}</div></div>`;
    $("#note").value = cur.note || "";
    $("#pairbox").querySelectorAll(".dim").forEach((el) => el.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
      const a = load(); a[pr.pair_id] = { ...(a[pr.pair_id] || {}), [el.dataset.dim]: b.dataset.v, a: pr.a, b: pr.b, at: new Date().toISOString() }; save(a); draw();
    })));
  }
  $("#note").addEventListener("input", () => { const idx = order(), pr = P.human_pairs[idx[state.i]]; const a = load(); a[pr.pair_id] = { ...(a[pr.pair_id] || {}), note: $("#note").value, a: pr.a, b: pr.b, at: new Date().toISOString() }; save(a); });
  $("#prev").addEventListener("click", () => { state.i = (state.i - 1 + P.human_pairs.length) % P.human_pairs.length; draw(); });
  $("#next").addEventListener("click", () => { state.i = (state.i + 1) % P.human_pairs.length; draw(); });
  $("#export").addEventListener("click", () => {
    const out = { coder: state.who, exported_at: new Date().toISOString(), release: cfg.release, judgments: load() };
    const txt = JSON.stringify(out, null, 1); $("#exportbox").hidden = false; $("#exporttext").value = txt;
    const a = document.createElement("a"); a.href = "data:application/json;charset=utf-8," + encodeURIComponent(txt); a.download = `pairwise_${state.who || "anonymous"}.json`; document.body.appendChild(a); a.click(); a.remove();
  });
  draw();

}
main().catch((e) => { console.error(e); $("#pairbox").innerHTML = `<p class="err">Could not load the pairs: ${esc(e.message)}. The model's judgments may not have been run yet.</p>`; });
