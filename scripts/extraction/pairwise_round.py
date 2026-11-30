#!/usr/bin/env python3
"""A rating round for the task-complexity comparison on the neutral cards: the pairs, and one self-contained page per
coder (labeling/complexity/pairwise/PLAN.md §2; the user, 24 Nov 2026).

    python3 -m scripts.extraction.pairwise_round --round 0 [--pairs 20] [--seed 20261124] [--coders coder1,coder2,coder3]
    python3 -m scripts.extraction.pairwise_round --round 0 --collect        # agreement from the coders' exports

Cards: one per task of the papers in cards_neutral/draw_<seed>.csv (task_card.py), with two or more verified passages;
the card shows the task's name, what was done, who did it and the passages, nothing of the model's reading. Pairs:
two cards from different papers, each card in at most one pair, drawn at random with the seed. Each coder's page
carries the same pairs in its own order, with A and B swapped at random per coder, the four dimensions' definitions
from labeling/complexity_rubric.md, and the answers (A, same, B, not enough information, unclear) kept in the browser
and exported as a JSON file the coder sends back; the pages open from a file, without a server. Written to
labeling/complexity/pairwise/round<N>/: pairs.json (the canonical pairs), <coder>.html, and, with --collect, the
agreement between the coders from round<N>/exports/*.json (pairwise agreement and Krippendorff's alpha per dimension,
with "not enough information" and "unclear" as missing).
"""

import argparse
import csv
import json
import random
import re
import sys
import time
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..paths import ROOT  # noqa: E402
from .pairwise import DIMS, rubric  # noqa: E402
from .task_card import OUT as CARDS, prompt_hash  # noqa: E402

ROUNDS = ROOT / "labeling" / "complexity" / "pairwise"
POOL = ROOT / "data" / "abstracts" / "pool.jsonl"
OPTS = [("a", "A is more complex"), ("same", "same"), ("b", "B is more complex"), ("no_info", "not enough information"), ("unclear", "mixed / genuinely unclear")]


def study_names():
    out = {}
    for l in POOL.open(encoding="utf-8"):
        p = json.loads(l)
        authors = [a for a in (p.get("authors") or []) if str(a).strip()]
        last = lambda a: (str(a).split(",")[0].split() or [str(a)])[-1]  # noqa: E731
        name = (f"{last(authors[0])} et al." if len(authors) > 2 else " and ".join(last(a) for a in authors)) if authors else (p.get("title") or p["record_id"])[:40]
        year = str(p.get("date") or p.get("year") or "")[:4]
        out[p["record_id"]] = name + (f" ({year})" if year else "")
    return out


def neutral_cards(seed):
    """The cards of the drawn papers, from cards_neutral; a card with fewer than two verified passages is left out."""
    draw = CARDS / f"draw_{seed}.csv"
    rids = [r["record_id"] for r in csv.DictReader(draw.open(encoding="utf-8"))]
    names = study_names()
    out, left = [], []
    for rid in rids:
        o = json.loads((CARDS / f"{rid}.json").read_text(encoding="utf-8"))
        for c in o["cards"]:
            if len(c["passages"]) < 2:
                left.append(f"{rid}:{c['task_id']}"); continue
            out.append({"id": f"{rid}:{c['task_id']}", "rid": rid, "task": c["task_id"], "study": names.get(rid, rid), "title": o["title"],
                        "name": c["name"], "what_was_done": c["what_was_done"], "who_did_it": c["who_did_it"],
                        "passages": [{"text": p["text"], "page": p["page"]} for p in c["passages"]]})
    return out, left, str(draw.relative_to(ROOT))


def draw_pairs(cards, n, rng):
    """n pairs of cards from different papers, each card in at most one pair."""
    order = list(cards); rng.shuffle(order)
    pairs, used = [], set()
    for i, a in enumerate(order):
        if len(pairs) >= n:
            break
        if a["id"] in used:
            continue
        b = next((x for x in order[i + 1:] if x["id"] not in used and x["rid"] != a["rid"]), None)
        if b is None:
            continue
        used |= {a["id"], b["id"]}
        pairs.append({"pair_id": f"r{len(pairs)}", "a": a["id"], "b": b["id"]})
    return pairs


CSS = """
.cmp .pair { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) 272px; gap: 16px; margin: 14px 0; align-items: start; }
.cmp .tcard { border: 1px solid var(--line); border-radius: 12px; padding: 16px 18px; background: var(--paper); min-width: 0; font-size: 14px; }
.cmp .tcard.a { background: var(--c1); border-color: transparent; } .cmp .tcard.b { background: var(--c2); border-color: transparent; }
.cmp .tcard .eyebrow { font-weight: 600; color: var(--ink); }
.cmp .tcard h3 { font-size: 19px; margin-bottom: 4px; }
.cmp .tcard .k { font-size: 11.5px; letter-spacing: .04em; text-transform: uppercase; color: var(--muted); margin-top: 10px; }
.cmp .tcard ul.passages { margin: 4px 0 0 16px; padding: 0; font-size: 13px; } .cmp .tcard ul.passages li { margin: 5px 0; }
.cmp .dims { display: grid; gap: 10px; position: sticky; top: 12px; }
.cmp .dim { border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; position: relative; background: var(--paper); }
.cmp .dim .name { font-weight: 600; cursor: help; display: inline-flex; align-items: center; gap: 6px; margin-bottom: 8px; }
.cmp .dim .name .i { display: inline-flex; width: 16px; height: 16px; border-radius: 50%; border: 1px solid var(--stroke); font-size: 11px; align-items: center; justify-content: center; font-weight: 500; }
.cmp .dim .def { display: none; position: absolute; right: calc(100% + 8px); top: 0; z-index: 20; width: min(560px, 70vw); background: var(--paper); border: 1px solid var(--stroke); border-radius: 10px; padding: 10px 14px; box-shadow: 0 8px 24px rgba(0,0,0,.12); font-size: 13px; }
.cmp .dim .name:hover + .def, .cmp .dim .name:focus + .def, .cmp .dim .def:hover { display: block; }
.cmp .choice { display: grid; gap: 5px; }
.cmp .choice button { font: 13px var(--sans); padding: 6px 10px; border: 1px solid var(--line); border-radius: 999px; background: var(--paper); cursor: pointer; text-align: left; }
.cmp .choice button.a { background: var(--c1); border-color: transparent; } .cmp .choice button.b { background: var(--c2); border-color: transparent; }
.cmp .choice button.on { border-color: var(--ink); box-shadow: inset 0 0 0 1px var(--ink); font-weight: 600; }
.cmp .choice button.a.on { background: var(--c1d); } .cmp .choice button.b.on { background: var(--c2d); }
.cmp .choice button.same.on, .cmp .choice button.no_info.on, .cmp .choice button.unclear.on { background: var(--grey); }
.cmp .bar { display: flex; flex-wrap: wrap; gap: 10px 18px; align-items: center; font-size: 14px; margin: 10px 0; }
.cmp .bar button, .cmp .nav button { font: 14px var(--sans); padding: 7px 14px; border: 1px solid var(--stroke); border-radius: 999px; background: var(--paper); cursor: pointer; }
.cmp .bar button.primary, .cmp .nav button.primary { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.cmp textarea { width: 100%; min-height: 120px; font: 12px var(--mono); }
.cmp .note { margin: 6px 0 10px; } .cmp .note textarea { width: 100%; min-height: 56px; font: 14px var(--sans); padding: 8px 10px; border: 1px solid var(--line); border-radius: 8px; }
.cmp .rubric { font-size: 14px; margin: 8px 0 14px; } .cmp .rubric li { margin: 4px 0; }
@media (max-width: 980px) { .cmp .pair { grid-template-columns: 1fr 1fr; } .cmp .dims { grid-column: 1 / -1; position: static; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); } .cmp .dim .def { right: auto; left: 0; top: calc(100% + 4px); } }
@media (max-width: 640px) { .cmp .pair { grid-template-columns: 1fr; } }
"""

JS = r"""
const P = JSON.parse(document.getElementById("bundle").textContent);
const KEY = `pairwise:${P.round_id}:${P.coder}`;
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const cards = Object.fromEntries(P.cards.map((c) => [c.id, c]));
const state = { i: 0 };
const load = () => { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } };
const save = (o) => { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) { /* storage blocked */ } };
function cardHtml(c, side) {
  const ps = c.passages.map((p) => `<li>“${esc(p.text)}” <span class="muted">(p. ${esc(p.page)})</span></li>`).join("");
  return `<div class="tcard ${side.toLowerCase()}"><div class="eyebrow">Card ${side}</div><h3>${esc(c.name)}</h3><div class="muted small">${esc(c.study)}</div>
    <div class="k">What was done</div><div>${esc(c.what_was_done)}</div><div class="k">Who did it</div><div>${esc(c.who_did_it)}</div>
    <div class="k">From the paper</div><ul class="passages">${ps}</ul></div>`;
}
function draw() {
  const n = P.pairs.length, pr = P.pairs[state.i], ans = load();
  const done = P.pairs.filter((p) => ans[p.pair_id] && P.dims.every((d) => ans[p.pair_id][d.code])).length;
  $("#progress").textContent = `${done} of ${n} pairs answered · pair ${state.i + 1}`;
  const cur = ans[pr.pair_id] || {};
  $("#pairbox").innerHTML = `<div class="pair">${cardHtml(cards[pr.a], "A")}${cardHtml(cards[pr.b], "B")}
    <div class="dims">${P.dims.map((d) => `<div class="dim" data-dim="${d.code}"><span class="name" tabindex="0">${esc(d.title)} <span class="i">i</span></span><div class="def"><b>More complex:</b> ${esc(d.more)}<br><b>Less complex:</b> ${esc(d.less)}</div>
      <div class="choice">${P.opts.map(([v, l]) => `<button data-v="${v}" class="${v} ${cur[d.code] === v ? "on" : ""}">${esc(l)}</button>`).join("")}</div></div>`).join("")}</div></div>`;
  $("#note").value = cur.note || "";
  $("#pairbox").querySelectorAll(".dim").forEach((el) => el.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
    const a = load(); a[pr.pair_id] = { ...(a[pr.pair_id] || {}), [el.dataset.dim]: b.dataset.v, a: pr.a, b: pr.b, at: new Date().toISOString() }; save(a); draw();
  })));
}
$("#note").addEventListener("input", () => { const pr = P.pairs[state.i]; const a = load(); a[pr.pair_id] = { ...(a[pr.pair_id] || {}), note: $("#note").value, a: pr.a, b: pr.b, at: new Date().toISOString() }; save(a); });
$("#prev").addEventListener("click", () => { state.i = (state.i - 1 + P.pairs.length) % P.pairs.length; draw(); });
$("#next").addEventListener("click", () => { state.i = (state.i + 1) % P.pairs.length; draw(); });
$("#export").addEventListener("click", () => {
  const out = { coder: P.coder, round: P.round, round_id: P.round_id, card_version: P.card_version, exported_at: new Date().toISOString(), judgments: load() };
  const txt = JSON.stringify(out, null, 1); $("#exportbox").hidden = false; $("#exporttext").value = txt;
  const a = document.createElement("a"); a.href = "data:application/json;charset=utf-8," + encodeURIComponent(txt); a.download = `pairwise_${P.round_id}_${P.coder}.json`; document.body.appendChild(a); a.click(); a.remove();
});
draw();
"""


def page(coder, bundle, css):
    data = json.dumps(bundle, ensure_ascii=False).replace("</", "<\\/")
    dims = "".join(f"<li><b>{d['title']}.</b> More complex: {d['more']} Less complex: {d['less']}</li>" for d in bundle["dims"])
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light only"><meta name="robots" content="noindex, nofollow">
<title>Which task is more complex? · round {bundle['round']} · {coder}</title>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}{CSS}</style></head>
<body class="cmp">
<header class="hero small"><div class="wrap">
  <div class="eyebrow">A Living Literature Review · AI and Work · task complexity · round {bundle['round']}</div>
  <h1>Which task is more complex?</h1>
  <p class="lede">Two task cards from the included studies: the task, what was done, who did it, and passages from the paper. For each of the four dimensions, say which task is the more complex one, or that nothing in the cards separates them. Judge the task as the people in the study faced it, from the cards alone; a longer card is not a more complex task. Your answers stay in this browser; when you are done, export them and send the file back.</p>
</div></header>
<main><section><div class="wrap">
  <details class="rubric"><summary>The four dimensions</summary><ul>{dims}</ul></details>
  <div id="judge">
    <div class="bar"><span>Coder <b>{coder}</b></span><span id="progress" class="muted"></span><button id="export">Export my judgments</button></div>
    <div id="pairbox"></div>
    <div class="note"><label>Note on this pair (optional)<br><textarea id="note" placeholder="anything that made this pair hard, or that the cards lack"></textarea></label></div>
    <div class="nav bar"><button id="prev">← previous</button><button id="next" class="primary">next →</button><span class="muted small">Answers are kept in this browser and exported as a file you send back.</span></div>
    <div id="exportbox" hidden><p class="small muted">Copy this or save the downloaded file.</p><textarea id="exporttext" readonly></textarea></div>
  </div>
</div></section></main>
<script id="bundle" type="application/json">{data}</script>
<script>{JS}</script>
</body></html>
"""


def build(a):
    cards, left, draw = neutral_cards(a.seed)
    rng = random.Random(a.seed + 100 + a.round)
    pairs = draw_pairs(cards, a.pairs, rng)
    out = ROUNDS / f"round{a.round}"; out.mkdir(parents=True, exist_ok=True)
    round_id = f"r{a.round}"
    meta = {"round": a.round, "round_id": round_id, "seed": a.seed, "draw": draw, "card_version": prompt_hash(), "built_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "cards": len(cards), "cards_left_out": left, "pairs": pairs}
    (out / "pairs.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
    (out / "cards.json").write_text(json.dumps(cards, indent=1, ensure_ascii=False), encoding="utf-8")
    css = (ROOT / "dashboard" / "css" / "style.css").read_text(encoding="utf-8")
    dims = [{"code": c, "title": t, **rubric()[c]} for c, _, t in DIMS]
    used = {x for p in pairs for x in (p["a"], p["b"])}
    for coder in a.coders.split(","):
        r = random.Random(f"{a.seed}:{a.round}:{coder}")
        mine = [dict(p) for p in pairs]; r.shuffle(mine)
        for p in mine:                                   # A and B swapped at random per coder; the export carries the shown a and b
            if r.random() < 0.5:
                p["a"], p["b"] = p["b"], p["a"]
        bundle = {"round": a.round, "round_id": round_id, "coder": coder, "card_version": meta["card_version"], "dims": dims, "opts": OPTS,
                  "cards": [c for c in cards if c["id"] in used], "pairs": mine}
        (out / f"{coder}.html").write_text(page(coder, bundle, css), encoding="utf-8")
    print(f"round {a.round}: {len(cards)} cards from {draw} ({len(left)} left out: fewer than two passages), {len(pairs)} pairs, "
          f"pages for {a.coders} -> {out.relative_to(ROOT)}/ ; exports go to {out.relative_to(ROOT)}/exports/")


def alpha_nominal(units, mirror=("a", "b")):
    """Krippendorff's alpha, nominal, units = list of lists of values (missing values left out), two or more values per unit.
    `mirror`: two values that are each other's image under an arbitrary labelling (which card of a pair sits in slot a is the
    order of a random draw). Their totals are shared out equally in the expected disagreement, so that alpha does not depend
    on the draw: with every pair's more complex card in slot a, twenty pairs and nineteen agreements gave alpha 0.00, with
    the slots balanced 0.90, for the same judgments (the code audit, 30 Nov 2026; before any round was collected)."""
    units = [[v for v in u if v is not None] for u in units]
    units = [u for u in units if len(u) >= 2]
    n = sum(len(u) for u in units)
    if n < 2:
        return None
    tot = Counter(v for u in units for v in u)
    if mirror and (tot[mirror[0]] or tot[mirror[1]]):
        half = (tot[mirror[0]] + tot[mirror[1]]) / 2
        tot[mirror[0]] = tot[mirror[1]] = half
    do = sum(sum(1 for x, y in combinations(u, 2) if x != y) / (len(u) - 1) for u in units)
    de = sum(tot[x] * tot[y] for x, y in combinations(sorted(tot), 2)) / (n - 1)
    return 1 - do / de if de else None


def collect(a):
    out = ROUNDS / f"round{a.round}"
    meta = json.loads((out / "pairs.json").read_text(encoding="utf-8"))
    canon = {p["pair_id"]: p for p in meta["pairs"]}
    files = sorted((out / "exports").glob("*.json")) if (out / "exports").exists() else []
    if not files:
        raise SystemExit(f"no exports under {out.relative_to(ROOT)}/exports/")
    flip = {"a": "b", "b": "a"}
    by = {}                                              # coder -> pair_id -> {code: a|same|b|None}
    for f in files:
        e = json.loads(f.read_text(encoding="utf-8"))
        coder = e.get("coder") or f.stem
        if coder in by:
            raise SystemExit(f"two exports of {coder} under {out.relative_to(ROOT)}/exports/: keep one (the second would replace the first)")
        ans, other = {}, 0
        for pid, j in (e.get("judgments") or {}).items():
            if pid not in canon:
                continue
            if {j.get("a"), j.get("b")} != {canon[pid]["a"], canon[pid]["b"]}:      # a judgment of other cards under this pair's id (answers kept from another build of the round)
                other += 1
                continue
            swapped = j.get("a") == canon[pid]["b"]
            ans[pid] = {c: (flip.get(v, v) if swapped else v) if v in ("a", "b", "same") else None for c, _, _ in DIMS for v in [j.get(c)]}
        if other:
            print(f"  {coder}: {other} judgments are of other cards than the round's pairs and are left out")
        by[coder] = ans
    coders = sorted(by)
    print(f"round {a.round}: {len(coders)} coders ({', '.join(coders)}), {len(canon)} pairs")
    for code, _, title in DIMS:
        units = [[by[c].get(pid, {}).get(code) for c in coders] for pid in canon]
        al = alpha_nominal(units)
        pw = []
        for x, y in combinations(coders, 2):
            both = [(by[x].get(pid, {}).get(code), by[y].get(pid, {}).get(code)) for pid in canon]
            both = [(u, v) for u, v in both if u is not None and v is not None]
            pw.append(f"{x}/{y} {sum(1 for u, v in both if u == v)}/{len(both)}")
        answered = sum(1 for u in units if sum(v is not None for v in u) >= 2)
        print(f"  {code} {title:40} alpha {al:+.2f}" if al is not None else f"  {code} {title:40} alpha n/a", f"| pairs with two or more answers {answered} | agreement " + "; ".join(pw))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--round", type=int, required=True)
    ap.add_argument("--pairs", type=int, default=20)
    ap.add_argument("--seed", type=int, default=20261124, help="the draw's seed (cards_neutral/draw_<seed>.csv)")
    ap.add_argument("--coders", default="coder1,coder2,coder3")
    ap.add_argument("--collect", action="store_true")
    a = ap.parse_args()
    collect(a) if a.collect else build(a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
