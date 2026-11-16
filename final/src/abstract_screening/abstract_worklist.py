#!/usr/bin/env python3
"""Write the browser worklist of pool records that still have no abstract.

    python3 -m scripts.screening.abstract_worklist

The Zotero desktop app cannot fetch SSRN (and some publisher) pages — they
answer its plain requests with 403 — but the Zotero Connector in the browser
can, because it rides the browser's own session. The worklist drives the
Connector: it lists every record without an abstract (T1 first, SSRN pages
first), opens the next five in tabs, and remembers which rows were ticked.
Regenerate it after each pool rebuild; ticked rows whose record has an
abstract by then simply disappear.

Writes data/abstracts/zotero/abstract_worklist.html.
"""

import argparse
import collections
import html
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACTS  # noqa: E402
from .common import SCREEN, load_pool  # noqa: E402

ORDER = {"T1": 0, "T2": 1, "T3": 2}


def page_url(e):
    d = e.get("doi") or ""
    if d.startswith("10.2139/ssrn."):
        return f"https://papers.ssrn.com/sol3/papers.cfm?abstract_id={d.split('ssrn.')[1]}"
    return f"https://doi.org/{d}" if d else (e.get("url") or "")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ABSTRACTS / "zotero" / "abstract_worklist.html"))
    ap.add_argument("--tier", help="only records retrieved by this tier, e.g. T1")
    ap.add_argument("--new", help="file of record ids to mark as new (listed first)")
    a = ap.parse_args()
    new = set(Path(a.new).read_text().split()) if a.new else set()
    miss = [e for e in load_pool().values() if not e.get("abstract") and page_url(e)]
    na = ABSTRACTS / "pool_no_abstract.jsonl"           # set aside as not retrievable: still listed,
    if na.exists():                                   # so a second pass can recover them
        import json
        miss += [e for e in (json.loads(l) for l in na.open()) if page_url(e)]
    if a.tier:
        miss = [e for e in miss if a.tier in e["retrieved_by"]]
    miss.sort(key=lambda e: (e["record_id"] not in new, min(ORDER[t] for t in e["retrieved_by"]),
                             0 if (e.get("doi") or "").startswith("10.2139") else 1, e["title"] or ""))
    rows = []
    for e in miss:
        u = page_url(e)
        isnew = e["record_id"] in new
        rows.append(f'<tr data-rid="{e["record_id"]}" data-new="{int(isnew)}"><td><input type="checkbox" class="done"></td>'
                    f'<td>{"<b class=new>new</b>" if isnew else ""}</td>'
                    f'<td>{"|".join(e["retrieved_by"])}</td><td>{"SSRN" if "ssrn.com" in u else "DOI"}</td>'
                    f'<td><a href="{html.escape(u)}" target="_blank" rel="noopener">'
                    f'{html.escape((e["title"] or "")[:110])}</a></td>'
                    f'<td class="rid">{e["record_id"]}</td></tr>')
    page = f"""<!doctype html><html><head><meta charset="utf-8"><title>Abstract worklist for Zotero</title>
<style>body{{font:14px/1.4 system-ui,sans-serif;margin:24px;max-width:1100px}} table{{border-collapse:collapse;width:100%}}
td,th{{padding:4px 8px;border-bottom:1px solid #ddd;text-align:left;vertical-align:top}} tr.ok{{opacity:.45}}
.rid{{color:#888;font-family:monospace;font-size:12px}} .new{{background:#ffe08a;padding:0 5px;border-radius:3px;font-size:12px}}
.bar{{position:sticky;top:0;background:#fff;padding:8px 0;border-bottom:2px solid #333;margin-bottom:12px}} button{{margin-right:8px}}</style></head><body>
<div class="bar"><b>{len(rows)} records without an abstract{f" ({len([e for e in miss if e['record_id'] in new])} new)" if new else ""}</b> &middot; <span id="count"></span>
<button id="next">Open next 5 unticked</button> <label><input type="checkbox" id="hide"> hide ticked</label>
{'<label><input type="checkbox" id="onlynew"> only new</label>' if new else ''}
<p style="margin:6px 0 0;color:#444">For each page: wait for it to load, press the Zotero Connector shortcut
(<kbd>Ctrl/Cmd+Shift+S</kbd>) or click the Connector icon, then tick the row. Ticks are remembered in this browser.
When done: export the Zotero collection (CSV or RIS) and run
<code>python3 -m scripts.screening.zotero_import --csv &lt;file&gt; --abstracts</code>, then rebuild the pool.</p></div>
<table><thead><tr><th>done</th><th></th><th>tier</th><th>page</th><th>title</th><th>record</th></tr></thead><tbody>
{chr(10).join(rows)}
</tbody></table>
<script>
const N=location.pathname.split('/').pop(); const K=(N==='abstract_worklist.html')?'ssrn_worklist_done':'worklist_done:'+N; let done=new Set(JSON.parse(localStorage.getItem(K)||'[]'));
const trs=[...document.querySelectorAll('tbody tr')];
function paint(){{ for(const tr of trs){{ const ok=done.has(tr.dataset.rid); tr.classList.toggle('ok',ok);
 tr.querySelector('.done').checked=ok; const on=document.getElementById('onlynew');
 tr.style.display=((ok&&document.getElementById('hide').checked)||(on&&on.checked&&tr.dataset.new!=='1'))?'none':''; }}
 document.getElementById('count').textContent=done.size+' ticked, '+(trs.length-done.size)+' to go'; }}
for(const tr of trs) tr.querySelector('.done').addEventListener('change',e=>{{ if(e.target.checked) done.add(tr.dataset.rid);
 else done.delete(tr.dataset.rid); localStorage.setItem(K,JSON.stringify([...done])); paint(); }});
document.getElementById('hide').addEventListener('change',paint);
if(document.getElementById('onlynew')) document.getElementById('onlynew').addEventListener('change',paint);
document.getElementById('next').addEventListener('click',()=>{{ let n=0; for(const tr of trs){{ if(n>=5) break;
 if(!done.has(tr.dataset.rid) && tr.style.display!=='none'){{ window.open(tr.querySelector('a').href,'_blank'); n++; }} }} }});
paint();
</script></body></html>"""
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    kinds = collections.Counter("SSRN" if "ssrn.com" in page_url(e) else "other" for e in miss)
    tiers = collections.Counter(min(e["retrieved_by"], key=lambda t: ORDER[t]) for e in miss)
    print(f"{len(rows)} records -> {out}  ({dict(kinds)}; by first tier {dict(tiers)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
