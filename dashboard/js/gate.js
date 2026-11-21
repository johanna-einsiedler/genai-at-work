// gate.js — a curtain, not a lock. The page stays hidden until the viewer types the password,
// which is compared with the SHA-256 hash below; a match is remembered for the browser session.
// GitHub Pages still serves every file (the release JSON included), so this keeps the pilot from
// casual visitors and search engines, nothing more. Set or remove the password with
// scripts/dashboard/gate.py; an empty HASH switches the gate off.
(function () {
  const HASH = "937b7aab297aa80327673194183a84e5611c9976851fa5c637a3feaa812a5693"; // sha256(SALT + password), hex — written by scripts/dashboard/gate.py
  const SALT = "genai-at-work/";
  if (!HASH) return;
  const KEY = "gate:ack:" + HASH.slice(0, 12);
  let ok = false; try { ok = sessionStorage.getItem(KEY) === "ok"; } catch (e) { /* storage blocked: ask every load */ }
  if (ok) return;
  const root = document.documentElement; root.classList.add("gated");
  const css = document.createElement("style");
  css.textContent = `
    html.gated body > :not(.gate) { visibility: hidden }
    .gate { position: fixed; inset: 0; z-index: 50; background: var(--band, #c1e2ff); display: grid; place-items: center;
      padding: 24px max(16px, env(safe-area-inset-right, 0px)) 24px max(16px, env(safe-area-inset-left, 0px)); font-family: var(--sans, sans-serif); }
    .gate form { background: var(--paper, #fff); border: 1px solid var(--line, #dadce0); border-radius: 12px; padding: 36px 36px 30px; width: min(100%, 480px); display: grid; gap: 15px; }
    .gate h1 { font-family: var(--serif, serif); font-weight: 400; font-size: 32px; line-height: 1.15; margin: 0; max-width: none; color: var(--ink, #1f1f1f); }
    .gate .gate-sub { font-family: var(--serif, serif); font-size: 17px; line-height: 1.3; color: var(--muted, #5f6368); margin: -8px 0 2px; }
    .gate p { margin: 0; color: var(--muted, #5f6368); font-size: 15px; line-height: 1.5; }
    .gate input[type="password"] { font: inherit; font-size: 15px; padding: 11px 13px; border: 1px solid var(--line, #dadce0); border-radius: 8px; width: 100%; box-sizing: border-box; }
    .gate label.gate-ack { display: flex; align-items: flex-start; gap: 10px; font-size: 14.5px; line-height: 1.45; color: var(--ink, #1f1f1f); cursor: pointer; }
    .gate input[type="checkbox"] { margin: 3px 0 0; width: 16px; height: 16px; flex: 0 0 auto; accent-color: var(--ink, #1f1f1f); cursor: pointer; }
    .gate button { font: inherit; font-size: 15px; padding: 9px 20px; border-radius: 999px; border: 1px solid var(--stroke, #4a4a4a); background: var(--paper, #fff); color: var(--ink, #1f1f1f); cursor: pointer; justify-self: start; }
    .gate .gate-err { color: #b3261e; font-size: 14px; min-height: 1.2em; }`;
  document.head.appendChild(css);
  async function sha256(s) {
    const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
    return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
  }
  document.addEventListener("DOMContentLoaded", () => {
    const g = document.createElement("div"); g.className = "gate";
    g.innerHTML = `<form><h1>Generative AI at Work</h1><div class="gate-sub">A Live Research Observatory</div>
      <p>An early preview shared for feedback while results are still being verified. Enter the password to continue.</p>
      <input type="password" autocomplete="current-password" aria-label="Password" placeholder="Password">
      <label class="gate-ack"><input type="checkbox"><span>I understand this is preliminary work and agree not to share it further.</span></label>
      <div class="gate-err" aria-live="polite"></div><button type="submit">Open</button></form>`;
    document.body.appendChild(g);
    const form = g.querySelector("form"), input = g.querySelector('input[type="password"]'), ack = g.querySelector('input[type="checkbox"]'), err = g.querySelector(".gate-err");
    input.addEventListener("input", () => { err.textContent = ""; });
    ack.addEventListener("change", () => { err.textContent = ""; });
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (!ack.checked) { err.textContent = "Please check the box above to continue."; ack.focus(); return; }
      let h = "";
      try { h = await sha256(SALT + input.value); } catch (x) { err.textContent = "This browser cannot check the password here (it needs https)."; return; }
      if (h === HASH) { try { sessionStorage.setItem(KEY, "ok"); } catch (x) { /* fine */ } g.remove(); root.classList.remove("gated"); }
      else { err.textContent = "That is not the password."; input.select(); }
    });
    input.focus();
  });
})();
