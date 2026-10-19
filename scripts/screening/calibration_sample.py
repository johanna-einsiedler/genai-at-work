#!/usr/bin/env python3
"""Draw the T1 calibration sample for the full-text stage and assign it to the coders.

    python3 -m scripts.screening.calibration_sample            # draw once; refuses to redraw
    python3 -m scripts.screening.calibration_sample --status   # PDFs present, what to download

The population is every record the abstract screener kept for T1, drawn before PDF
retrieval is complete so that the sample is not limited to open-access papers. The
draw is one seeded random order of that population: the first N records are the
sample, the next R the reserve. A sampled paper whose full text cannot be retrieved at
all is replaced by the first unused reserve paper, in order; such a paper cannot be
screened from its full text in the run either, so the replacement keeps the sample
exchangeable with the papers the thresholds are applied to.

Coders: each sampled paper gets one primary coder, dealt in rotation within strata
(the abstract-stage call: every criterion true, or some unclear) so that the three
coders see the same mix; DOUBLE papers, an equal number per coder pair and spread over
the strata, get a second coder who labels independently. With N = 150 and DOUBLE = 30,
each coder labels 50 papers as primary and 10 as second coder.

Writes search/fulltext/calibration_T1.csv and three download lists (via export_bibtex), in
search/screening/zotero/: T1_calibration_sample_missing_pdf.bib (download first),
T1_calibration_reserve_missing_pdf.bib, and T1_t1_kept_missing_pdf.bib (every other kept T1
record without a PDF). --status refreshes all three after new PDFs arrive.
"""

import argparse
import csv
import json
import os
import random
import subprocess
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import SCREEN  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "search" / "fulltext" / "calibration_T1.csv"
PDF = ROOT / "search" / "fulltext" / "pdf"
SEED = 20261019
N, RESERVE, DOUBLE = 150, 30, 30
CODERS = ["coder1", "coder2", "coder3"]
PAIRS = [("coder1", "coder2"), ("coder2", "coder3"), ("coder1", "coder3")]
COLS = ["order", "record_id", "role", "stratum", "primary", "second", "pdf", "title", "doi", "link",
        "predatory_list", "replaces"]


def population():
    pool = {json.loads(l)["record_id"]: json.loads(l) for l in (SCREEN / "T1_pool.jsonl").open()}
    dec = [json.loads(l) for l in (SCREEN / "decisions.jsonl").open()]
    out = []
    for d in dec:
        if d["record_id"] in pool and d["status"] == "kept":
            e = pool[d["record_id"]]
            out.append({"record_id": d["record_id"], "title": e.get("title") or "", "doi": e.get("doi") or "",
                        "link": f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or ""),
                        "predatory_list": e.get("predatory_list") or "",
                        "stratum": "all_true" if "T1" in (d.get("included_tiers") or "") else "unclear"})
    return sorted(out, key=lambda r: r["record_id"])


def draw():
    pop = population()
    rng = random.Random(SEED)
    rng.shuffle(pop)
    rows = []
    for i, r in enumerate(pop[:N + RESERVE], 1):
        rows.append({**r, "order": i, "role": "sample" if i <= N else "reserve"})
    # primary coder: rotation within strata, in draw order (reserve papers inherit the coder of
    # the paper they replace when used; until then they carry the next coder in their stratum)
    for s in ("all_true", "unclear"):
        k = 0
        for r in rows:
            if r["stratum"] == s:
                r["primary"] = CODERS[k % 3]
                k += 1
    # double-coded: DOUBLE sample papers, DOUBLE/3 per pair, alternating strata
    # each pair takes half its papers from each member's primaries, so every coder is second
    # coder on DOUBLE/3 papers; within that, the strata in proportion to the sample
    half = DOUBLE // len(PAIRS) // 2
    share_unclear = sum(1 for r in rows if r["role"] == "sample" and r["stratum"] == "unclear") / N
    for a, b in PAIRS:
        for prim, sec in ((a, b), (b, a)):
            cands = [r for r in rows if r["role"] == "sample" and r["primary"] == prim and "second" not in r]
            n_unclear = round(half * share_unclear)
            chosen = ([r for r in cands if r["stratum"] == "unclear"][:n_unclear]
                      + [r for r in cands if r["stratum"] == "all_true"][:half - n_unclear])
            for r in chosen:
                r["second"] = sec
    for r in rows:
        r.setdefault("second", "")
        r["pdf"] = int((PDF / f"{r['record_id']}.pdf").exists())
    return rows


def _bib(ids, stem):
    path = ROOT / "search" / "screening" / "zotero" / f"{stem}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(ids) + "\n")
    subprocess.run([sys.executable, "-m", "scripts.screening.export_bibtex", "--ids", str(path)], cwd=ROOT,
                   check=True, stdout=subprocess.DEVNULL)
    return f"search/screening/zotero/T1_{stem}.bib"


def write_missing_bib(rows):
    """Three download lists: the calibration sample first, its reserve, then every other kept
    T1 record still without a PDF (the general list, without the calibration papers)."""
    sample = [r["record_id"] for r in rows if r["role"] == "sample" and not r["pdf"]]
    reserve = [r["record_id"] for r in rows if r["role"] == "reserve" and not r["pdf"]]
    cal = {r["record_id"] for r in rows if r["role"] in ("sample", "unobtainable")}   # tried already
    miss_csv = ROOT / "search" / "fulltext" / "missing_pdf.csv"
    rest = [r["rid"] for r in csv.DictReader(miss_csv.open()) if r["rid"] not in cal] if miss_csv.exists() else []
    old = ROOT / "search" / "screening" / "zotero" / "T1_calibration_T1_missing_pdf.bib"
    old.unlink(missing_ok=True)
    (ROOT / "search" / "screening" / "zotero" / "calibration_T1_missing_pdf.txt").unlink(missing_ok=True)
    return {"calibration sample": (len(sample), _bib(sample, "calibration_sample_missing_pdf")),
            "calibration reserve": (len(reserve), _bib(reserve, "calibration_reserve_missing_pdf")),
            "all other kept T1 records": (len(rest), _bib(rest, "t1_kept_missing_pdf"))}



WORKLIST = ROOT / "search" / "screening" / "zotero" / "calibration_pdf_worklist.html"
GENERAL_WORKLIST = ROOT / "search" / "screening" / "zotero" / "kept_pdf_worklist.html"


def page_link(r):
    d = (r.get("doi") or "").lower()
    if d.startswith("10.2139/ssrn."):
        return f"https://papers.ssrn.com/sol3/papers.cfm?abstract_id={d.split('ssrn.')[1]}"
    if d.startswith("10.48550/arxiv."):
        return f"https://arxiv.org/abs/{d.split('arxiv.')[1]}"
    return r.get("link") or ""


def write_general_worklist(ids):
    """The same click-through page for every other kept T1 record still without a PDF,
    grouped by publisher (DOI prefix) so one site's papers come one after another."""
    pool = {json.loads(l)["record_id"]: json.loads(l) for l in (SCREEN / "T1_pool.jsonl").open()}
    rows = []
    for rid in ids:
        e = pool.get(rid) or {}
        rows.append({"record_id": rid, "order": "", "primary": "", "second": "", "role": "sample", "pdf": 0,
                     "doi": e.get("doi") or "", "title": e.get("title") or "",
                     "link": f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")})
    rows.sort(key=lambda r: ((r["doi"] or "~").split("/")[0], r["title"]))
    return write_worklist(rows, out=GENERAL_WORKLIST, title="Kept papers still without a PDF",
                          key="kept_pdfs", coders=False)


def write_worklist(rows, out=None, title=None, key="calibration_pdfs", coders=True):
    """Click-through page for the calibration papers still without a PDF: sample first, then
    the reserve (only needed when a sample paper cannot be obtained)."""
    import html
    def tr(r):
        who = (r["primary"] + (f" + {r['second']}" if r.get("second") else "")) if coders else ""
        pre = (r.get("doi") or "").split("/")[0] or "no DOI"
        return (f'<tr data-rid="{r["record_id"]}"><td><input type="checkbox" class="done" title="saved"></td>'
                f'<td><input type="checkbox" class="gone" title="cannot be obtained anywhere"></td>'
                f'<td>{r["order"]}</td><td>{html.escape(who)}</td><td>{html.escape(pre)}</td>'
                f'<td><a href="{html.escape(page_link(r))}" target="_blank" rel="noopener">{html.escape(r["title"][:120])}</a></td>'
                f'<td class="rid"><button class="cp" title="copy record id">{r["record_id"]}</button></td></tr>')
    sample = [r for r in rows if r["role"] == "sample" and not int(r["pdf"])]
    reserve = [r for r in rows if r["role"] == "reserve" and not int(r["pdf"])]
    head = ("<tr><th>saved</th><th>unobtainable</th><th>order</th><th>coders</th><th>DOI prefix</th>"
            "<th>paper</th><th>record</th></tr>")
    page = f"""<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(title or "Calibration PDFs")}</title>
<style>body{{font:14px/1.4 system-ui,sans-serif;margin:24px;max-width:1150px}} table{{border-collapse:collapse;width:100%;margin-bottom:18px}}
td,th{{padding:4px 8px;border-bottom:1px solid #ddd;text-align:left;vertical-align:top}} tr.ok{{opacity:.4}} tr.no{{background:#fde8e8}}
.rid button{{font:12px ui-monospace,Menlo,monospace;color:#555;background:#f3f3f3;border:1px solid #ddd;border-radius:4px;cursor:pointer}}
.bar{{position:sticky;top:0;background:#fff;padding:8px 0;border-bottom:2px solid #333;margin-bottom:12px;z-index:2}} button{{margin-right:8px}}
h2{{font-size:16px;margin:18px 0 6px}} .note{{color:#444;margin:6px 0 0}}</style></head><body>
<div class="bar"><b>{html.escape(title or "Calibration sample")}: {len(sample)} papers without a PDF</b> &middot; <span id="count"></span>
<button id="next">Open next 5 unticked</button> <label><input type="checkbox" id="hide"> hide ticked</label>
<button id="exp">Export unobtainable list</button>
<p class="note">For each paper: open it, save it with the Zotero Connector (<kbd>Cmd/Ctrl+Shift+S</kbd>) and check that
Zotero stored the PDF, not only a snapshot (otherwise download the PDF and drag it onto the item); then tick <i>saved</i>.
Tick <i>unobtainable</i> only if no copy exists anywhere you can reach: the next reserve paper then takes its place.
Ticks stay in this browser. When done, run <code>python3 -m scripts.screening.zotero_library</code> and
<code>python3 -m scripts.screening.calibration_sample --status</code>: papers with a PDF drop off this page.</p></div>
<h2>{"Sample (" + str(len(sample)) + "), in labelling order" if coders else "By publisher (DOI prefix)"}</h2>
<table><thead>{head}</thead><tbody>{"".join(tr(r) for r in sample)}</tbody></table>
{(f"<h2>Reserve ({len(reserve)}): only when a sample paper is unobtainable, in this order</h2>"
   f"<table><thead>{head}</thead><tbody>{''.join(tr(r) for r in reserve)}</tbody></table>") if coders else ""}
<script>
const K='{key}_done', G='{key}_gone';
let done=new Set(JSON.parse(localStorage.getItem(K)||'[]')), gone=new Set(JSON.parse(localStorage.getItem(G)||'[]'));
const trs=[...document.querySelectorAll('tbody tr')];
function save(){{ localStorage.setItem(K,JSON.stringify([...done])); localStorage.setItem(G,JSON.stringify([...gone])); }}
function paint(){{ for(const tr of trs){{ const id=tr.dataset.rid, ok=done.has(id), no=gone.has(id);
  tr.classList.toggle('ok',ok); tr.classList.toggle('no',no); tr.querySelector('.done').checked=ok; tr.querySelector('.gone').checked=no;
  tr.style.display=((ok||no)&&document.getElementById('hide').checked)?'none':''; }}
  const s=trs.slice(0,{len(sample)}); document.getElementById('count').textContent=
  s.filter(t=>done.has(t.dataset.rid)).length+' saved, '+s.filter(t=>gone.has(t.dataset.rid)).length+' unobtainable, '+
  s.filter(t=>!done.has(t.dataset.rid)&&!gone.has(t.dataset.rid)).length+' to go'; }}
for(const tr of trs){{ const id=tr.dataset.rid;
  tr.querySelector('.done').addEventListener('change',e=>{{ e.target.checked?done.add(id):done.delete(id); save(); paint(); }});
  tr.querySelector('.gone').addEventListener('change',e=>{{ e.target.checked?gone.add(id):gone.delete(id); save(); paint(); }});
  tr.querySelector('.cp').addEventListener('click',()=>navigator.clipboard&&navigator.clipboard.writeText(id)); }}
document.getElementById('hide').addEventListener('change',paint);
document.getElementById('next').addEventListener('click',()=>{{ let n=0; for(const tr of trs){{ if(n>=5) break;
  const id=tr.dataset.rid; if(!done.has(id)&&!gone.has(id)&&tr.style.display!=='none'){{ window.open(tr.querySelector('a').href,'_blank'); n++; }} }} }});
document.getElementById('exp').addEventListener('click',()=>{{ const b=new Blob([[...gone].join('\\n')+'\\n'],{{type:'text/plain'}});
  const a=document.createElement('a'); a.href=URL.createObjectURL(b); a.download='{key}_unobtainable.txt'; a.click(); }});
paint();
</script></body></html>"""
    (out or WORKLIST).write_text(page, encoding="utf-8")
    return len(sample), len(reserve)


def replace_unobtainable(rows, pending):
    """Sample papers without a PDF (other than `pending`, still being sought) become
    'unobtainable'; each is replaced, in draw order, by the first unused reserve paper that has
    a PDF, which takes over its coders. Reserve papers passed over for want of a PDF become
    'unobtainable' too (they were on the download list). When the reserve runs out it is
    extended from the kept records not yet drawn, in a second seeded random order; those
    extension papers have not been tried yet, so the first one without a PDF stops the
    replacement and is reported for download."""
    for r in rows:
        r["pdf"] = int((PDF / f"{r['record_id']}.pdf").exists())
        r.setdefault("replaces", "")
    gaps = [r for r in rows if r["role"] == "sample" and not r["pdf"] and r["record_id"] not in pending]
    for r in gaps:
        r["role"] = "unobtainable"
    reserve = sorted([r for r in rows if r["role"] == "reserve"], key=lambda r: int(r["order"]))
    drawn = {r["record_id"] for r in rows}
    ext = [x for x in population() if x["record_id"] not in drawn]
    random.Random(SEED + 1).shuffle(ext)
    nxt = max(int(r["order"]) for r in rows)
    filled, stopped = 0, None
    for gap in gaps:
        while True:
            if not reserve:
                if not ext:
                    break
                x = ext.pop(0); nxt += 1
                new = {**x, "order": nxt, "role": "reserve", "primary": "", "second": "", "replaces": "",
                       "pdf": int((PDF / f"{x['record_id']}.pdf").exists()), "extension": True}
                rows.append(new); reserve.append(new)
            cand = reserve[0]
            if cand["pdf"]:
                reserve.pop(0)
                cand.update(role="sample", primary=gap["primary"], second=gap["second"], replaces=gap["record_id"])
                filled += 1
                break
            if cand.get("extension"):
                stopped = cand
                break
            reserve.pop(0)
            cand["role"] = "unobtainable"
        if stopped or (not reserve and not ext):
            break
    for r in rows:
        r.pop("extension", None)
    return len(gaps), filled, stopped


def status(rows):
    for r in rows:
        r["pdf"] = int((PDF / f"{r['record_id']}.pdf").exists())
    s = [r for r in rows if r["role"] == "sample"]
    res = [r for r in rows if r["role"] == "reserve"]
    print(f"sample {len(s)}: PDF present {sum(r['pdf'] for r in s)}, missing {sum(1 - r['pdf'] for r in s)}; "
          f"reserve {len(res)}: PDF present {sum(r['pdf'] for r in res)}; "
          f"unobtainable {sum(1 for r in rows if r['role'] == 'unobtainable')}")
    for c in CODERS:
        prim = [r for r in s if r["primary"] == c]
        sec = [r for r in s if r["second"] == c]
        print(f"   {c}: primary {len(prim)} (all true {sum(r['stratum'] == 'all_true' for r in prim)}), "
              f"second {len(sec)}; PDFs ready {sum(r['pdf'] for r in prim + sec)} of {len(prim) + len(sec)}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--replace-unobtainable", action="store_true",
                    help="replace sample papers without a PDF by reserve papers (see --pending)")
    ap.add_argument("--pending", default="", help="comma-separated record ids still being sought")
    a = ap.parse_args()
    if a.status or OUT.exists():
        if not OUT.exists():
            raise SystemExit("no sample drawn yet")
        rows = [dict(r, order=int(r["order"])) for r in csv.DictReader(OUT.open())]
        if a.replace_unobtainable:
            pending = {x.strip() for x in a.pending.split(",") if x.strip()}
            n, filled, stopped = replace_unobtainable(rows, pending)
            print(f"{n} sample papers without a PDF marked unobtainable ({len(pending)} pending kept open); "
                  f"{filled} replaced from the reserve"
                  + (f"; the next reserve paper (order {stopped['order']}, {stopped['record_id']}) has no PDF yet: "
                     "download it, then run this again" if stopped else ""))
        if not a.status:
            print(f"{OUT.relative_to(ROOT)} exists: the sample is drawn once and never redrawn")
        status(rows)
        with OUT.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLS)
            w.writeheader()
            w.writerows(rows)
        for what, (n, path) in write_missing_bib(rows).items():
            print(f"to download, {what}: {n} -> {path}")
        ns, nr = write_worklist(rows)
        print(f"click-through page ({ns} sample, {nr} reserve): {WORKLIST.relative_to(ROOT)}")
        rest = [x for x in (ROOT / "search" / "screening" / "zotero" / "t1_kept_missing_pdf.txt").read_text().split() if x]
        ng, _ = write_general_worklist(rest)
        print(f"click-through page for all other kept papers ({ng}): {GENERAL_WORKLIST.relative_to(ROOT)}")
        return 0
    rows = draw()
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)
    print(f"drew {N} + {RESERVE} reserve from {len(population())} kept T1 records (seed {SEED}) -> "
          f"{OUT.relative_to(ROOT)}")
    status(rows)
    for what, (n, path) in write_missing_bib(rows).items():
        print(f"to download, {what}: {n} -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
