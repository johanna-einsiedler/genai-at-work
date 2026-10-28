// gate.js — a curtain, not a lock. The page stays hidden until the viewer types the password,
// which is compared with the SHA-256 hash below; a match is remembered for the browser session.
// GitHub Pages still serves every file (the release JSON included), so this keeps the pilot from
// casual visitors and search engines, nothing more. Set or remove the password with
// scripts/dashboard/gate.py; an empty HASH switches the gate off.
(function () {
  const HASH = "e0b9af43855350a562cef9733f949c1751aa79ceddd4070c4bd6f0c8599d133b"; // sha256(SALT + password), hex — written by scripts/dashboard/gate.py
  const SALT = "genai-at-work/";
  if (!HASH) return;
  const KEY = "gate:" + HASH.slice(0, 12);
  let ok = false; try { ok = sessionStorage.getItem(KEY) === "ok"; } catch (e) { /* storage blocked: ask every load */ }
  if (ok) return;
  const root = document.documentElement; root.classList.add("gated");
  const css = document.createElement("style");
  css.textContent = `
    html.gated body > :not(.gate) { visibility: hidden }
    .gate { position: fixed; inset: 0; z-index: 50; background: var(--band, #c1e2ff); display: grid; place-items: center;
      padding: 24px max(16px, env(safe-area-inset-right, 0px)) 24px max(16px, env(safe-area-inset-left, 0px)); font-family: var(--sans, sans-serif); }
    .gate form { background: var(--paper, #fff); border: 1px solid var(--line, #dadce0); border-radius: 12px; padding: 28px 28px 24px; width: min(100%, 380px); display: grid; gap: 12px; }
    .gate h1 { font-family: var(--serif, serif); font-weight: 400; font-size: 24px; line-height: 1.2; margin: 0; }
    .gate p { margin: 0; color: var(--muted, #5f6368); font-size: 13.5px; line-height: 1.5; }
    .gate input { font: inherit; padding: 9px 11px; border: 1px solid var(--line, #dadce0); border-radius: 8px; width: 100%; box-sizing: border-box; }
    .gate button { font: inherit; padding: 8px 16px; border-radius: 999px; border: 1px solid var(--stroke, #4a4a4a); background: var(--paper, #fff); cursor: pointer; justify-self: start; }
    .gate .gate-err { color: #b3261e; font-size: 13px; min-height: 1.2em; }`;
  document.head.appendChild(css);
  async function sha256(s) {
    const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
    return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
  }
  document.addEventListener("DOMContentLoaded", () => {
    const g = document.createElement("div"); g.className = "gate";
    g.innerHTML = `<form><h1>Generative AI at work</h1><p>A pilot of the living review's evidence page, not yet public. Enter the password you were given.</p>
      <input type="password" autocomplete="current-password" aria-label="Password"><div class="gate-err" aria-live="polite"></div><button type="submit">Open</button></form>`;
    document.body.appendChild(g);
    const form = g.querySelector("form"), input = g.querySelector("input"), err = g.querySelector(".gate-err");
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      let h = "";
      try { h = await sha256(SALT + input.value); } catch (x) { err.textContent = "This browser cannot check the password here (it needs https)."; return; }
      if (h === HASH) { try { sessionStorage.setItem(KEY, "ok"); } catch (x) { /* fine */ } g.remove(); root.classList.remove("gated"); }
      else { err.textContent = "That is not the password."; input.select(); }
    });
    input.focus();
  });
})();
