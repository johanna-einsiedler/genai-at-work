// wait.js — what the Exploratory tab shows while a question is being answered (the user, 2 Dec 2026): a small version of
// the hero drawing's wheel, turning, with "Working on your query" beside it, and under it a one-button game to pass the
// ten seconds, as wide as the question box: a small worker runs, robots stand in the way, and space, the up arrow or a
// tap makes the worker jump. A robot that is not cleared ends the run ("Game over"); the next press starts a new one. The
// game is this page's own, drawn with the dashboard's strokes and colours; it starts only when the visitor presses, counts
// the robots cleared, and is taken away when the answer arrives. Nothing moves under prefers-reduced-motion.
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
    + (calm ? "" : `<div class="wait-game" tabindex="0" role="application" aria-label="A small game while you wait: press space or tap to make the runner jump over the robots"><p class="wait-hint">While you wait: press <kbd>space</kbd> or tap here to jump over the robots.</p></div>`);
  host.hidden = false;
  const stopGame = calm ? () => {} : game(host.querySelector(".wait-game"));
  if (!calm) host.querySelector(".wait-game").focus({ preventScroll: true });   // the keys go to the game, not to the button that was just pressed
  return () => { stopGame(); host.hidden = true; host.innerHTML = ""; };
}

let best = 0;                                                         // the best run of this visit to the page

function game(box) {
  const H = 118, GROUND = 100, SCALE = 1.15;                          // the field's height, the ground, the runner's size
  const svg = el("svg", { class: "game", "aria-hidden": "true" }, box);
  const ground = el("line", { class: "ground", x1: 0, y1: GROUND, y2: GROUND }, svg), marks = el("line", { class: "marks", x1: 0, y1: GROUND + 6, y2: GROUND + 6 }, svg);
  const bots = el("g", {}, svg), me = el("g", { class: "me" }, svg);
  const legB = el("path", { class: "limb back" }, me), armB = el("path", { class: "limb back" }, me);
  el("path", { class: "limb", d: "M0 -14L2.4 -24" }, me);
  const legF = el("path", { class: "limb" }, me), armF = el("path", { class: "limb" }, me);
  el("circle", { class: "head", cx: 3.4, cy: -28.4, r: 3.6 }, me);
  const score = el("text", { class: "score", y: 13, "text-anchor": "end" }, svg);
  const over1 = el("text", { class: "over", y: 42, "text-anchor": "middle" }, svg), over2 = el("text", { class: "over-sub", y: 60, "text-anchor": "middle" }, svg);
  let W = 560, X = 70, state = "ready", y = 0, vy = 0, phase = 0, dist = 0, items = [], far = null, nextGap = 0, cleared = 0, speed = 190, last = 0, raf = 0, overAt = 0;

  // the field is as wide as the box: one unit of the drawing is one pixel
  const size = () => {
    W = Math.max(240, Math.round(svg.getBoundingClientRect().width) || 560); X = Math.max(54, Math.min(120, W * 0.14));
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`); ground.setAttribute("x2", W); marks.setAttribute("x2", W);
    score.setAttribute("x", W - 4); over1.setAttribute("x", W / 2); over2.setAttribute("x", W / 2);
  };

  // the runner: hip and shoulder fixed, each limb two segments; angles from straight down, forward positive
  const HIP = [0, -14], SHOULDER = [2.4, -24];
  const limb = (o, a1, l1, a2, l2) => { const kx = o[0] + l1 * Math.sin(a1), ky = o[1] + l1 * Math.cos(a1); return `M${o[0]} ${o[1]}L${kx.toFixed(1)} ${ky.toFixed(1)}L${(kx + l2 * Math.sin(a2)).toFixed(1)} ${(ky + l2 * Math.cos(a2)).toFixed(1)}`; };
  function figure() {
    let legs, arms;
    if (state === "ready") { legs = [[0.1, 0.1], [-0.12, -0.12]]; arms = [[0.12, 0.3], [-0.12, 0.1]]; }               // standing
    else if (y > 0.5 || state === "over") { legs = [[1.0, -0.2], [-0.35, -1.55]]; arms = [[2.3, 2.7], [-1.1, -0.5]]; }   // in the air
    else {                                                            // the stride: a leg bends as it swings forward, the arms go against the legs
      const leg = (p) => { const a = 0.75 * Math.sin(p); return [a, a - 0.2 - Math.max(0, Math.cos(p))]; };
      const arm = (p) => { const a = -0.9 * Math.sin(p); return [a, a + 1.2]; };
      legs = [leg(phase), leg(phase + Math.PI)]; arms = [arm(phase), arm(phase + Math.PI)];
    }
    legF.setAttribute("d", limb(HIP, legs[0][0], 7, legs[0][1], 7)); legB.setAttribute("d", limb(HIP, legs[1][0], 7, legs[1][1], 7));
    armF.setAttribute("d", limb(SHOULDER, arms[0][0], 5.2, arms[0][1], 4.8)); armB.setAttribute("d", limb(SHOULDER, arms[1][0], 5.2, arms[1][1], 4.8));
  }

  // a robot: two wheels, a body, a head with two eyes and an antenna; the tall one wears "AI". Its height for the jump is the head's top.
  function robot(x, tall) {
    const bh = tall ? 13 : 7, top = 4.4 + bh + 8, g = el("g", { class: "bot" }, bots);
    el("circle", { class: "foot", cx: -4.8, cy: -2.3, r: 2.2 }, g); el("circle", { class: "foot", cx: 4.8, cy: -2.3, r: 2.2 }, g);
    el("rect", { class: "body", x: -8, y: -(4.4 + bh), width: 16, height: bh, rx: 2 }, g);
    el("path", { class: "arm", d: `M-8 ${-(1.4 + bh)}l-3.4 4M8 ${-(1.4 + bh)}l3.4 4M0 ${-top}v-4` }, g);
    el("rect", { class: "face", x: -6.2, y: -top, width: 12.4, height: 7.4, rx: 2 }, g);
    el("circle", { class: "eye", cx: -2.6, cy: 3.7 - top, r: 1.15 }, g); el("circle", { class: "eye", cx: 2.6, cy: 3.7 - top, r: 1.15 }, g);
    el("circle", { class: "bulb", cx: 0, cy: -top - 5.2, r: 1.4 }, g);
    if (tall) el("text", { class: "tag", x: 0, y: -(4.4 + bh / 2) + 2.3, "text-anchor": "middle" }, g).textContent = "AI";
    items.push({ g, x, h: top, done: false });
  }
  const gap = () => Math.max(170, speed * (0.95 + Math.random() * 0.9));
  function place(x) { robot(x, Math.random() < 0.45); far = x; if (cleared >= 4 && Math.random() < 0.2) { far = x + 25; robot(far, false); } nextGap = gap(); }
  function fill() {                                                   // robots stand along the whole field; the first about two seconds ahead
    if (far === null) place(Math.min(X + 380, W + 40));
    while (far + nextGap < W + 60) place(far + nextGap);
  }

  function draw() {
    for (const it of items) it.g.setAttribute("transform", `translate(${it.x.toFixed(1)},${GROUND})`);
    figure();
    const bob = state === "run" && y <= 0.5 ? Math.abs(Math.sin(phase)) * 1.2 : 0;
    me.setAttribute("transform", `translate(${X.toFixed(1)},${(GROUND - y - bob).toFixed(1)})${state === "over" ? " rotate(32)" : ""} scale(${SCALE})`);
    marks.setAttribute("stroke-dashoffset", (dist % 26).toFixed(1));
    score.textContent = state === "ready" ? "" : `${cleared} cleared${best ? ` · best ${best}` : ""}`;
    over1.textContent = state === "over" ? "Game over" : "";
    over2.textContent = state === "over" ? `${cleared} robot${cleared === 1 ? "" : "s"} cleared. ${W < 430 ? "Tap" : "Press space or tap"} to run again.` : "";
  }
  function tick(t) {
    const dt = last ? Math.min(0.04, (t - last) / 1000) : 0, dx = speed * dt; last = t;
    vy -= 900 * dt; y = Math.max(0, y + vy * dt); if (y === 0) vy = 0;
    dist += dx; phase += dx / 13; far -= dx;
    for (const it of items) {
      it.x -= dx;
      if (!it.done && Math.abs(it.x - X) < 11 && y < it.h - 3) { state = "over"; overAt = performance.now(); best = Math.max(best, cleared); box.classList.add("over"); break; }   // ran into a robot
      if (!it.done && it.x < X - 15) { it.done = true; cleared += 1; speed = Math.min(330, speed + 5); }
    }
    items = items.filter((it) => { if (it.x < -30) { it.g.remove(); return false; } return true; });
    if (state === "run") { fill(); raf = requestAnimationFrame(tick); }
    draw();
  }
  function reset() { for (const it of items) it.g.remove(); items = []; far = null; cleared = 0; speed = 190; y = 0; vy = 0; phase = 0; state = "ready"; box.classList.remove("over"); fill(); }
  const press = (repeat) => {
    if (state === "over") { if (repeat || performance.now() - overAt < 450) return; reset(); }      // a held key does not start the next run
    if (state === "ready") { state = "run"; last = 0; box.classList.add("on"); raf = requestAnimationFrame(tick); }
    if (y <= 0.5) vy = 300;
  };
  const key = (e) => { if ((e.code === "Space" || e.code === "ArrowUp") && !/^(INPUT|TEXTAREA|SELECT|BUTTON|A)$/.test((e.target && e.target.tagName) || "")) { e.preventDefault(); press(e.repeat); } };
  const tap = (e) => { e.preventDefault(); press(false); };
  document.addEventListener("keydown", key); box.addEventListener("pointerdown", tap);
  box.addEventListener("keydown", (e) => { if (e.code === "Space" || e.code === "ArrowUp" || e.code === "Enter") { e.preventDefault(); e.stopPropagation(); press(e.repeat); } });
  const watch = "ResizeObserver" in window ? new ResizeObserver(() => { size(); if (state !== "run") { fill(); draw(); } }) : null;
  if (watch) watch.observe(box);
  size(); fill(); draw();
  return () => { cancelAnimationFrame(raf); state = "stopped"; document.removeEventListener("keydown", key); if (watch) watch.disconnect(); };
}
