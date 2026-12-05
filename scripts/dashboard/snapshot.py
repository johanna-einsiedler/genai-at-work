#!/usr/bin/env python3
"""A snapshot of what the site's pages show, to compare before and after a change to the dashboard's code.

    python3 -m scripts.dashboard.snapshot --out DIR [--url http://127.0.0.1:8899]     # walk the pages and the figures' switches, write DIR/<state>.json
    python3 -m scripts.dashboard.snapshot --compare A B        # the states and cards whose text, marks or numbers differ

For every state (the analysis page as it loads, then each switch of each figure clicked on a fresh load) it stores, per
card: the text, the number of SVG marks by tag and a hash of the SVG (coordinates rounded to two decimals); and window.__sections, the numbers each figure
registers. The other pages (home, studies, one study, methods) are stored as text. The web fonts are not loaded, so that the
labels are cut at the same width on every run. Needs a local server (cd dashboard && python3 -m http.server 8899 --bind
127.0.0.1) and Playwright. To compare with an earlier commit, serve that commit's dashboard folder on another port
(git archive <commit> dashboard | tar -x -C DIR) and pass its --url.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

URL = "http://127.0.0.1:8899"
GATE = "try { sessionStorage.setItem('gate:ack:937b7aab297a', 'ok'); } catch (e) {}"
CARDS = ["#counts", "#corpus-overview", "#fx-radial", "#fx-meta", "#fx-pct", "#fx-time-bars", "#sub", "#cx-defs", "#cx-quad", "#cx-design"]
GRAB = """(sels) => { const out = {}; for (const s of sels) { const el = document.querySelector(s); if (!el) { out[s] = null; continue; }
  const marks = {}; for (const m of el.querySelectorAll('svg circle, svg rect, svg line, svg path, svg text')) marks[m.tagName] = (marks[m.tagName] || 0) + 1;
  out[s] = { text: el.textContent.replace(/\\s+/g, ' ').trim(), marks, svg: [...el.querySelectorAll('svg')].map((x) => x.outerHTML).join('').replace(/-?\\d+\\.\\d+/g, (m) => (+m).toFixed(2)) }; }
  return { cards: out, sections: window.__sections || {} }; }"""
# each state: a name and the clicks that lead to it from a fresh load (a CSS selector, or [selector, index])
STATES = [("default", [])]
STATES += [("count-estimates", ["#fx-radial button[data-count=estimates]"])]      # the choice of all main specifications left the page on 3 Dec 2026
STATES += [(f"split-{s}", [f"#fx-radial button[data-split={s}]"]) for s in ("sample_expertise", "is_agentic", "research_design", "sample_population_type", "ai_role")]
STATES += [(f"outcome-{i}", [["#fx-radial button[data-kind]", i]]) for i in range(1, 5)]
STATES += [("pct-by-type", ["#fx-pct button[data-by=type]"])] + [(f"pct-by-type-{i}", ["#fx-pct button[data-by=type]", ["#fx-pct button[data-kind]", i]]) for i in range(1, 5)]
STATES += [("time-estimates", ["#fx-time-bars button[data-c=estimates]"]), ("time-counts", ["#fx-time-bars button[data-v=count]"])]
STATES += [("sub-occupation", ["#sub button[data-tab=occupation]"]), ("sub-other", ["#sub button[data-tab=other]"])]
STATES += [(f"pooled-{e}", [f"#fx-meta button[data-est={e}]"]) for e in ("re", "fe", "unweighted")] + [("pooled-by-task", ["#fx-meta button[data-by=task]"])]
STATES += [(f"cx-quad-{i}", [["#cx-quad button.seg", i]]) for i in range(0, 12)]
STATES += [(f"corpus-{k}", [f"#corpus-overview button[data-dim={k}]"]) for k in ("design", "role", "sample", "expertise")] + [("corpus-year", ["#corpus-overview button[data-view=year]"])]   # The corpus's one chart since 3 Dec 2026
PAGES = ["index.html", "papers.html", "methods.html"]          # the taxonomies are a section of the Methods page since 2 Dec 2026


def snap(out, url=URL):
    from playwright.sync_api import sync_playwright
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1400, "height": 1000})
        errs = []
        pg.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
        pg.on("console", lambda m: errs.append(f"console: {m.text}") if m.type == "error" and "Failed to load resource" not in m.text else None)
        pg.add_init_script(GATE)
        pg.route("**/*", lambda r: r.abort() if "fonts.g" in r.request.url else r.continue_())
        for name, clicks in STATES:
            pg.goto(f"{url}/analysis.html"); pg.wait_for_function("window.__model && document.querySelector('#cx-design') && document.querySelector('#cx-design').childElementCount > 0", timeout=60000)
            pg.evaluate("window.__unfoldAll && window.__unfoldAll()")   # the page folds its later sections (js/fold.js, 5 Dec 2026)
            pg.wait_for_timeout(1200)
            ok = True
            for c in clicks:
                sel, i = (c, 0) if isinstance(c, str) else c
                loc = pg.locator(sel)
                if loc.count() <= i:
                    ok = False; break
                loc.nth(i).dispatch_event("click"); pg.wait_for_timeout(700)
            if not ok:
                continue
            o = pg.evaluate(GRAB, CARDS)
            for v in o["cards"].values():
                if v:
                    v["svg"] = hashlib.sha1(v["svg"].encode()).hexdigest()
            (out / f"{name}.json").write_text(json.dumps(o, indent=1, ensure_ascii=False, sort_keys=True), encoding="utf-8")
        study = None
        for p in PAGES + ["study"]:
            if p == "study":
                if not study:
                    continue
                pg.goto(f"{url}/{study}")
            else:
                pg.goto(f"{url}/{p}")
            pg.wait_for_timeout(3500)
            if p == "papers.html":
                study = pg.evaluate("(() => { const a = document.querySelector('a[href^=\"papers/\"]'); return a ? a.getAttribute('href') : null; })()")
            text = pg.evaluate("document.querySelector('main') ? document.querySelector('main').textContent.replace(/\\s+/g, ' ').trim() : document.body.textContent.replace(/\\s+/g, ' ').trim()")
            (out / f"page-{p.replace('.html', '')}.json").write_text(json.dumps({"page": study if p == "study" else p, "text": text}, indent=1, ensure_ascii=False), encoding="utf-8")
        b.close()
    print(f"{len(list(out.glob('*.json')))} states -> {out}; page errors: {errs[:5] or 'none'}")


def compare(a, b):
    na, nb = {f.name for f in a.glob("*.json")}, {f.name for f in b.glob("*.json")}
    diff = 0
    for n in sorted(na | nb):
        if n not in na or n not in nb:
            print(f"{n}: only in {'A' if n in na else 'B'}"); diff += 1; continue
        day = lambda s: re.sub(r"Built \d{4}-\d{2}-\d{2}", "Built DATE", s)      # the pooled card prints the day meta.json was built
        x, y = json.loads(day((a / n).read_text())), json.loads(day((b / n).read_text()))
        if x == y:
            continue
        diff += 1
        if "cards" not in x:
            i = next((k for k in range(min(len(x["text"]), len(y["text"]))) if x["text"][k] != y["text"][k]), 0)
            print(f"{n}: text differs at {i}: …{x['text'][max(0, i - 60):i + 80]!r} | …{y['text'][max(0, i - 60):i + 80]!r}"); continue
        for c in sorted(set(x["cards"]) | set(y["cards"])):
            u, v = x["cards"].get(c), y["cards"].get(c)
            if u == v:
                continue
            if not u or not v:
                print(f"{n} {c}: {'missing in B' if u else 'missing in A'}"); continue
            what = [k for k in ("text", "marks", "svg") if u[k] != v[k]]
            line = f"{n} {c}: {', '.join(what)} differ"
            if "text" in what:
                i = next((k for k in range(min(len(u["text"]), len(v["text"]))) if u["text"][k] != v["text"][k]), min(len(u["text"]), len(v["text"])))
                line += f"\n    A …{u['text'][max(0, i - 70):i + 90]}\n    B …{v['text'][max(0, i - 70):i + 90]}"
            if "marks" in what:
                line += f"\n    marks A {u['marks']} B {v['marks']}"
            print(line)
        for k in sorted(set(x["sections"]) | set(y["sections"])):
            if x["sections"].get(k) != y["sections"].get(k):
                print(f"{n} sections[{k}] differs")
    print(f"{diff} of {len(na | nb)} states differ" if diff else f"all {len(na | nb)} states identical")
    return 1 if diff else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out")
    ap.add_argument("--url", default=URL)
    ap.add_argument("--compare", nargs=2)
    a = ap.parse_args()
    if a.compare:
        return compare(Path(a.compare[0]), Path(a.compare[1]))
    snap(Path(a.out), a.url); return 0


if __name__ == "__main__":
    sys.exit(main())
