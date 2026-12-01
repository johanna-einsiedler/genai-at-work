// rail.js — a thin index of the page's numbered sections at the right edge of a wide window (the user, 1 Dec 2026): 01 to 06
// beside the headings they repeat, the section being read marked, the track between them filling in as the reader scrolls.
// Built from the page's own headings (main > section[id] with a numbered h2), so it follows the markup; a hidden section has
// no entry. It appears once the first section is reached, and not on a phone or where the window leaves it no margin
// (css/style.css .rail).
const STEP = 34;                                                     // px between two entries, as in the stylesheet

export function sectionRail(scope = document.querySelector("main")) {
  if (!scope || document.querySelector("nav.rail")) return null;
  const secs = [...scope.querySelectorAll(":scope > section[id]")].map((el) => {
    const h = el.querySelector(".wrap > h2"), num = h && h.querySelector(".num");
    return h && num ? { el, num: num.textContent.trim(), title: h.textContent.replace(num.textContent, "").trim() } : null;
  }).filter(Boolean);
  if (secs.length < 2) return null;
  const nav = document.createElement("nav"); nav.className = "rail"; nav.setAttribute("aria-label", "Sections of this page");
  nav.innerHTML = `<span class="rail-track" aria-hidden="true"><span class="rail-fill"></span></span>`
    + secs.map((s, i) => `<a href="#${s.el.id}" data-i="${i}"><span class="rail-name">${s.title.replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]))}</span><span class="rail-num">${s.num}</span><i aria-hidden="true"></i></a>`).join("");
  document.body.appendChild(nav);
  const links = [...nav.querySelectorAll("a")], track = nav.querySelector(".rail-track"), fill = nav.querySelector(".rail-fill");
  let queued = false;
  const update = () => {
    queued = false;
    const live = secs.map((s, i) => ({ ...s, i, box: s.el.hidden ? null : s.el.getBoundingClientRect() })).filter((s) => s.box && s.box.height > 0);
    links.forEach((a, i) => { a.hidden = !live.some((s) => s.i === i); });
    if (live.length < 2) { nav.classList.remove("show"); return; }
    const probe = window.innerHeight * 0.35;                         // the line a section must cross to be the one being read
    nav.classList.toggle("show", live[0].box.top < window.innerHeight * 0.6 && live[live.length - 1].box.bottom > 80);
    let k = 0; live.forEach((s, j) => { if (s.box.top <= probe) k = j; });
    const cur = live[k], next = live[k + 1];
    const span = (next ? next.box.top : cur.box.bottom) - cur.box.top;
    const part = Math.max(0, Math.min(1, span > 0 ? (probe - cur.box.top) / span : 0));
    links.forEach((a) => {
      const j = live.findIndex((s) => s.i === +a.dataset.i);
      a.classList.toggle("on", j === k); a.classList.toggle("done", j >= 0 && j < k);
      if (j === k) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
    });
    track.style.height = `${(live.length - 1) * STEP}px`;
    fill.style.height = `${Math.min(live.length - 1, k + (next ? part : 0)) * STEP}px`;
  };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  addEventListener("scroll", ask, { passive: true }); addEventListener("resize", ask);
  if (window.ResizeObserver) new ResizeObserver(ask).observe(scope);  // figures change the sections' heights as they draw
  update();
  return nav;
}
