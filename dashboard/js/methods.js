// methods.js — the screening funnel (data/screening.json, written by scripts/dashboard/screening_flow.py) and the
// release counts of the extraction workflow (data/config.json). Every bar has its counts printed beside it, a
// tooltip and a row in the table view, so nothing rests on colour alone.

const DATA = new URL("../data/", import.meta.url);
const fmt = (n) => n.toLocaleString("en-US");
const pct = (a, b) => (b ? (100 * a / b) : 0);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

function tooltip() {
  const tip = document.createElement("div");
  tip.className = "ml-tip"; tip.hidden = true; tip.setAttribute("role", "tooltip");
  document.body.appendChild(tip);
  const place = (x, y) => {
    const r = tip.getBoundingClientRect(), pad = 12;
    tip.style.left = Math.max(8, Math.min(window.innerWidth - r.width - 8, x + pad)) + "px";
    tip.style.top = (y + pad + r.height > window.innerHeight ? y - r.height - pad : y + pad) + "px";
  };
  return {
    show(html, x, y) { tip.innerHTML = html; tip.hidden = false; place(x, y); },
    hide() { tip.hidden = true; },
  };
}

async function funnel() {
  const root = document.getElementById("funnel");
  if (!root) return;
  const desc = {};
  root.querySelectorAll("template[data-step]").forEach((t) => { desc[t.dataset.step] = t.innerHTML; });
  let data;
  try {
    const r = await fetch(new URL("screening.json", DATA), { cache: "no-cache" });
    data = await r.json();
  } catch (e) {
    root.innerHTML = `<p class="err">The screening counts could not be loaded.</p>`;
    return;
  }
  const stages = data.stages, top = stages[0].in, tip = tooltip();
  root.innerHTML = "";
  stages.forEach((s, i) => {
    const out = s.in - s.kept;
    const row = document.createElement("div");
    row.className = "funnel-step";
    const kw = pct(s.kept, top), ow = pct(out, top);
    row.innerHTML = `
      <div class="funnel-head">
        <span class="k">${i + 1}</span>
        <div><h3>${esc(s.name)}</h3>${desc[s.id] || ""}</div>
      </div>
      <div class="funnel-body">
        <p class="funnel-nums"><b>${fmt(s.kept)}</b> went on of ${fmt(s.in)} (${pct(s.kept, s.in).toFixed(0)}%) · ${fmt(out)} excluded${s.note ? ` · ${esc(s.note)}` : ""}</p>
        <div class="funnel-track">
          <span class="funnel-seg kept" tabindex="0" style="width:${kw}%" data-k="kept"></span><span class="funnel-seg out" tabindex="0" style="width:${ow}%" data-k="out"></span>
        </div>
        <ul class="funnel-reasons">${s.out.map((o) => `<li><b>${fmt(o.n)}</b> ${esc(o.reason)}</li>`).join("")}</ul>
      </div>`;
    const tipHtml = (k) => k === "kept"
      ? `<div class="ml-title">${esc(s.name)}</div><div class="ml-vals">${fmt(s.kept)} went on <span class="ml-slot">of ${fmt(s.in)} (${pct(s.kept, s.in).toFixed(1)}%)</span></div>${s.note ? `<div class="ml-note">${esc(s.note)}</div>` : ""}`
      : `<div class="ml-title">${esc(s.name)}</div><div class="ml-vals">${fmt(out)} excluded <span class="ml-slot">of ${fmt(s.in)} (${pct(out, s.in).toFixed(1)}%)</span></div>` +
        `<div class="ml-note">${s.out.map((o) => `${fmt(o.n)} ${esc(o.reason)}`).join("\n")}</div>`;
    row.querySelectorAll(".funnel-seg").forEach((seg) => {
      const k = seg.dataset.k;
      seg.setAttribute("aria-label", k === "kept" ? `${s.name}: ${fmt(s.kept)} went on of ${fmt(s.in)}` : `${s.name}: ${fmt(out)} excluded`);
      seg.addEventListener("pointermove", (e) => { seg.classList.add("hover"); tip.show(tipHtml(k), e.clientX, e.clientY); });
      seg.addEventListener("pointerleave", () => { seg.classList.remove("hover"); tip.hide(); });
      seg.addEventListener("focus", () => { const r = seg.getBoundingClientRect(); tip.show(tipHtml(k), r.left, r.bottom); });
      seg.addEventListener("blur", () => tip.hide());
    });
    root.appendChild(row);
  });
  const table = document.getElementById("funnel-table");
  if (table) {
    table.innerHTML = `<table><thead><tr><th>Step</th><th class="n">In</th><th class="n">Went on</th><th class="n">Excluded</th><th>Reasons</th></tr></thead><tbody>` +
      stages.map((s) => `<tr><td>${esc(s.name)}</td><td class="n">${fmt(s.in)}</td><td class="n">${fmt(s.kept)}</td><td class="n">${fmt(s.in - s.kept)}</td>` +
        `<td>${s.out.map((o) => `${fmt(o.n)} ${esc(o.reason)}`).join("; ")}</td></tr>`).join("") +
      `</tbody></table><p class="meta">Counts as of ${esc(data.built)}.</p>`;
  }
}

async function releaseCounts() {
  const ul = document.getElementById("release-counts");
  if (!ul) return;
  try {
    const cfg = await (await fetch(new URL("config.json", DATA), { cache: "no-cache" })).json();
    const u = cfg.units || {};
    const items = [[cfg.n_papers, "papers"], [u.entries, "tasks"], [u.arms, "arms"], [u.outcomes, "outcomes"]].filter(([n]) => n != null);
    ul.innerHTML = items.map(([n, l]) => `<li><b>${fmt(n)}</b> ${l}</li>`).join("") + `<li class="muted">in the current release</li>`;
  } catch (e) { ul.remove(); }
}

funnel();
releaseCounts();
