// wait.js — what the Exploratory tab shows while a question is being answered (the user, 2 Dec 2026): a small version of
// the hero drawing's wheel, turning, with "Working on your query" beside it, and under it a one-button game to pass the
// ten seconds: the worker of the wheel hops over the paper stacks that slide in from the right (space, the up arrow, or a
// tap). The game is this page's own, drawn with the dashboard's strokes and colours; it starts only when the visitor
// presses, counts the stacks cleared, and ends when the answer arrives. Nothing moves under prefers-reduced-motion.
const NS = "http://www.w3.org/2000/svg";
const el = (name, attrs = {}, parent = null) => { const n = document.createElementNS(NS, name); for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v); if (parent) parent.appendChild(n); return n; };

// the wheel of the hero drawing, small: the dashed circle turning, three studies with their estimates, the pooled diamond,
// and the worker going round
export const WHEEL = `<svg class="wheel" viewBox="0 0 64 64" aria-hidden="true">
  <circle class="rim" cx="32" cy="32" r="27"/><circle class="hub" cx="32" cy="32" r="10"/>
  <g class="lines"><line x1="17" y1="22" x2="47" y2="22"/><rect x="36" y="19.5" width="5" height="5"/><line x1="20" y1="32" x2="44" y2="32"/><rect x="26" y="29.5" width="5" height="5"/><line x1="17" y1="42" x2="47" y2="42"/><rect x="33" y="39.5" width="5" height="5"/></g>
  <path class="diamond" d="M 32 47 l 5 3 l -5 3 l -5 -3 z"/>
  <g class="orbit"><circle class="ring" cx="32" cy="5" r="3.6"/><circle class="core" cx="32" cy="5" r="1.2"/></g></svg>`;

// host: the element that holds the waiting sign. Returns stop().
export function showWaiting(host, text = "Working on your query") {
  const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  host.innerHTML = `<div class="wait-head">${WHEEL}<span class="wait-text">${text}<span class="dots" aria-hidden="true"><i>.</i><i>.</i><i>.</i></span></span></div>`
    + (calm ? "" : `<div class="wait-game" tabindex="0" role="application" aria-label="A small game while you wait: press space or tap to hop over the paper stacks"><p class="wait-hint">While you wait: press <kbd>space</kbd> or tap here to hop over the paper stacks.</p></div>`);
  host.hidden = false;
  const stopGame = calm ? () => {} : game(host.querySelector(".wait-game"));
  if (!calm) host.querySelector(".wait-game").focus({ preventScroll: true });   // the keys go to the game, not to the button that was just pressed
  return () => { stopGame(); host.hidden = true; host.innerHTML = ""; };
}

function game(box) {
  const W = 560, H = 96, GROUND = 78, X = 70, R = 8;
  const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, class: "game", "aria-hidden": "true" }, box);
  el("line", { class: "ground", x1: 0, y1: GROUND, x2: W, y2: GROUND }, svg);
  const stacks = el("g", {}, svg), me = el("g", { class: "me" }, svg);
  el("circle", { class: "ring", r: R, cx: 0, cy: 0 }, me); el("circle", { class: "core", r: 2.6, cx: 0, cy: 0 }, me);
  const score = el("text", { class: "score", x: W - 6, y: 16, "text-anchor": "end" }, svg);
  let y = 0, vy = 0, items = [], cleared = 0, speed = 190, next = 0.9, last = 0, raf = 0, on = false, hit = 0;
  const place = () => { me.setAttribute("transform", `translate(${X},${GROUND - R - y})`); me.classList.toggle("hit", hit > 0); score.textContent = on ? `${cleared} cleared` : ""; };
  const jump = () => { if (!on) { on = true; last = 0; box.classList.add("on"); raf = requestAnimationFrame(tick); } if (y <= 0.5) vy = 330; };
  function tick(t) {
    const dt = last ? Math.min(0.04, (t - last) / 1000) : 0; last = t;
    vy -= 900 * dt; y = Math.max(0, y + vy * dt); if (y === 0) vy = 0;
    next -= dt; hit = Math.max(0, hit - dt);
    if (next <= 0) {                                                  // a new stack of one to three sheets
      const n = 1 + Math.floor(Math.random() * 3), g = el("g", { class: "stack" }, stacks);
      for (let k = 0; k < n; k++) el("rect", { x: -9 + (k % 2), y: -(k + 1) * 7, width: 18, height: 6, rx: 1 }, g);
      items.push({ g, x: W + 20, h: n * 7, done: false }); next = 0.95 + Math.random() * 0.9;
    }
    for (const it of items) {
      it.x -= speed * dt; it.g.setAttribute("transform", `translate(${it.x},${GROUND})`);
      if (!it.done && Math.abs(it.x - X) < 9 + R - 2 && y < it.h - 1) { it.done = true; hit = 0.35; }     // bumped: no penalty but the count
      else if (!it.done && it.x < X - 16) { it.done = true; cleared += 1; speed = Math.min(300, speed + 6); }
    }
    items = items.filter((it) => { if (it.x < -30) { it.g.remove(); return false; } return true; });
    place(); raf = requestAnimationFrame(tick);
  }
  const key = (e) => { if ((e.code === "Space" || e.code === "ArrowUp") && !/^(INPUT|TEXTAREA|SELECT|BUTTON|A)$/.test((e.target && e.target.tagName) || "")) { e.preventDefault(); jump(); } };
  const tap = (e) => { e.preventDefault(); jump(); };
  document.addEventListener("keydown", key); box.addEventListener("pointerdown", tap);
  box.addEventListener("keydown", (e) => { if (e.code === "Space" || e.code === "ArrowUp" || e.code === "Enter") { e.preventDefault(); e.stopPropagation(); jump(); } });
  place();
  return () => { cancelAnimationFrame(raf); document.removeEventListener("keydown", key); };
}
