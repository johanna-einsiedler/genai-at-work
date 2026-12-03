#!/usr/bin/env python3
"""The full-text stage of the labour-market tier (T3), for the kept records whose PDF is in hand (the user, 2 Dec 2026).

    python3 -I scripts/screening/t3_fulltext.py --text [--pdf-dir DIR]     # the PDFs' text, page by page (PDFs are files from outside: -I)
    python3 -m scripts.screening.t3_fulltext --judge --batch --yes          # the four T3 criteria, as Gemini batch jobs (half price)
    python3 -m scripts.screening.t3_fulltext --judge --yes                  # the same with live calls (and whatever a batch left open)
    python3 -m scripts.screening.t3_fulltext --status

The records are the 1,688 the T3 abstract screening kept (screening/abstract/T3/queues/fulltext_queue.csv). Their PDFs
are not in the repository: the fetched ones (<record id>.pdf, screening/abstract/T3/pdfs/index.csv) and the ones
downloaded by hand (under the publishers' file names; matched to their records in pdfs/by_hand_*.csv by
match_pdfs.py) lie in one folder on the external drive, /Volumes/J/genai_at_work_T3_pdfs/pdf by default. --text reads
them where they are and writes the text to data/pdfs/txt/T3/<record id>.txt, a folder of its own: the pool's text
files (data/pdfs/txt/<record id>.txt) are not touched, and a record both screenings kept is read here from the T3
copy. fulltext/T3/text_status.csv says which file each record was read from, how the file was matched and how much
text it gave; nothing on the drive is copied, renamed or changed.

The pass is fulltext_judge.py's with FULLTEXT_TIER=T3, as it was run on the labelled T3 records (30 and 31 Oct 2026):
the four T3 criteria verbatim from the approved abstract prompt t3v1, a reading with quoted passages, the quote
check, the blind judge, a second and third reading where reader and judge differ, five judgements; the score is the
mean over the five of the lowest criterion's probability. T3 has no sample-size rule, so there is no gate before it.
Prompt, model, store (screening/fulltext/T3/llm/) and score files (fulltext/T3/fulltext_scores.*) are the judge's own.

The decision rule is the T1 pool's, adopted for T3 by the user on 2 Dec 2026: a paper is excluded when its lowest
criterion's mean over the five judgements is under 0.05 (CUT), and included otherwise. The exclusions are automatic
and read by no one. The cut was fixed on T1's calibration sample and its error rate measured on T1's exclusions; for
T3 neither has been checked against a human reading. --status writes the decision per record
(fulltext/T3/fulltext_decisions.csv) with the band of the same quantity (under 0.05, 0.05 to 0.5, 0.5 and over). A
paper is flagged as in T1: the record's title not found on the file's first pages, a quote not found in the text, or
reader and judge not converging; the flag changes no decision.

First run (2 Dec 2026, night): 873 of the 1,688 kept records have a PDF (603 fetched, 270 downloaded by hand); 869 have
a text layer, 4 are scans (44744419257a, 5473eb7e45b2, 737150e76657, f194f7bed185). The 869 as batch jobs in seven
rounds (35 minutes, $85.22; 17 first readings were in the store from October). Lowest criterion's mean: 0.5 and over
496 (390 without a flag), 0.05 to 0.5 141, under 0.05 232 (130 on quantitative evidence from data, 76 on the
labour-market outcome, 26 on AI as the treatment or exposure). Of the 470 with every criterion met at the abstract, 384
are at 0.5 and over and 40 under 0.05; of the 399 kept for the full text to decide, 112 and 192. Flagged 227: 188 did
not converge in three readings, 41 with a quote not found, 20 with the title not on the first pages (14 fetched files,
6 downloaded by hand). 815 kept records have no PDF.
"""
import argparse
import csv
import json
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT))
    __package__ = "scripts.screening"
LISTS = ROOT / "screening" / "abstract" / "T3" / "pdfs"
QUEUE = ROOT / "screening" / "abstract" / "T3" / "queues" / "fulltext_queue.csv"
FT = ROOT / "screening" / "fulltext" / "T3"
TXT = ROOT / "data" / "pdfs" / "txt" / "T3"
DRIVE = "/Volumes/J/genai_at_work_T3_pdfs/pdf"
CUT = 0.05                                                         # the T1 pool's cut, adopted for T3 (the user, 2 Dec 2026)
STATUS_COLS = ["record_id", "file", "source", "matched_by", "title_words", "pages", "chars", "chars_per_page", "text_ok", "note"]


def kept():
    return {r["record_id"]: r for r in csv.DictReader(QUEUE.open(encoding="utf-8"))}


def files(pdf_dir):
    """{record id: (file, source, how it was matched, share of the title's words on its first page)} for the kept records."""
    k, d, out = kept(), Path(pdf_dir), {}
    for f in sorted(LISTS.glob("by_hand_*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8")):
            where = Path(r["folder"]) if r.get("folder") else d      # a later list names the folder its files lie in (Downloads, before they go to the drive)
            if r["set"] == "T3" and r["record_id"] in k and (where / r["file"]).exists():
                out[r["record_id"]] = (str(where / r["file"]) if r.get("folder") else r["file"], "by hand", r["how"], r["title_words"])
    for r in csv.DictReader((LISTS / "index.csv").open(encoding="utf-8")):   # the fetched copy, named by the record, where there is one
        if r["record_id"] in k and (d / f"{r['record_id']}.pdf").exists():
            out[r["record_id"]] = (f"{r['record_id']}.pdf", "fetched", "", "")
    return out


def text(a):
    try:
        from pypdf import PdfReader
    except ImportError:                                            # under -I the user's packages are not on the path: add that one folder
        import site
        sys.path.append(site.getusersitepackages())
        from pypdf import PdfReader
    d = Path(a.pdf_dir)
    if not d.is_dir():
        print(f"{d} is not there (is the drive connected?)"); return 1
    fl = files(d)
    FT.mkdir(parents=True, exist_ok=True); TXT.mkdir(parents=True, exist_ok=True)
    f = FT / "text_status.csv"
    rows = {r["record_id"]: r for r in csv.DictReader(f.open(encoding="utf-8"))} if f.exists() else {}
    for n, (rid, (name, source, how, tw)) in enumerate(sorted(fl.items()), 1):
        if rid in rows and rows[rid]["file"] == name and (TXT / f"{rid}.txt").exists():
            continue
        base = {"record_id": rid, "file": name, "source": source, "matched_by": how, "title_words": tw}
        try:
            rd = PdfReader(str(d / name)); out = []                  # an absolute name (a file outside the drive's folder) stands as it is
            for i, page in enumerate(rd.pages, start=1):
                out.append(f"\n=== PAGE {i} ===\n"); out.append(page.extract_text() or "")
            body = "".join(out).encode("utf-8", "replace").decode("utf-8")   # a lone surrogate must not make a readable PDF unreadable
            pages = len(rd.pages); chars = len(body)
            (TXT / f"{rid}.txt").write_text(body, encoding="utf-8")
            why = unreadable(body)
            rows[rid] = {**base, "pages": pages, "chars": chars, "chars_per_page": round(chars / pages) if pages else 0, "text_ok": int(pages > 0 and chars / pages >= 200 and not why), "note": why}
        except Exception as e:  # noqa: BLE001
            rows[rid] = {**base, "pages": 0, "chars": 0, "chars_per_page": 0, "text_ok": 0, "note": f"unreadable: {type(e).__name__}"}
        if n % 50 == 0:
            print(f"   {n}/{len(fl)}", flush=True)
    with f.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=STATUS_COLS); w.writeheader(); w.writerows(sorted(rows.values(), key=lambda r: r["record_id"]))
    ok = sum(1 for i in fl if str(rows[i]["text_ok"]) == "1")
    print(f"{len(kept()):,} kept records, {len(fl)} with a PDF in {d}: {ok} with a usable text layer, {len(fl) - ok} without (scanned or unreadable) -> {f.relative_to(ROOT)}")
    return 0


def unreadable(body):
    """Why a text layer cannot be read although it has characters, or "" (glyph codes or control characters for every
    letter: no_design_fulltext.unreadable, repeated here because --text runs under -I and imports nothing of the repository)."""
    import re
    t = "".join(body.split())
    if len(t) < 500:
        return ""
    codes = sum(len(m) for m in re.findall(r"/[gi]?\d+", t)) / len(t)
    letters = sum(c.isalpha() for c in t) / len(t)
    if codes > 0.2:
        return f"the text layer is glyph codes ({codes:.0%} of it), not text: needs OCR"
    if letters < 0.35:
        return f"the text layer is not text (letters are {letters:.0%} of it): needs OCR"
    return ""


def status_rows():
    f = FT / "text_status.csv"
    return {r["record_id"]: r for r in csv.DictReader(f.open(encoding="utf-8"))} if f.exists() else {}


def judge_module():
    os.environ["FULLTEXT_TIER"] = "T3"
    from . import fulltext_judge as J
    J.TXT = TXT                                                     # the judge reads the text where --text wrote it
    return J


def scores():
    f, out = FT / "fulltext_scores.jsonl", {}
    if f.exists():
        for l in f.open(encoding="utf-8"):
            r = json.loads(l); out[r["record_id"]] = r
    return out


def judge(a):
    J = judge_module()
    k, st, old = kept(), status_rows(), scores()
    store = J.STORE / f"{J.prompt_hash()}_{J.MODEL}"; store.mkdir(parents=True, exist_ok=True)
    print(f"prompt written: {J.write_prompt_file().relative_to(ROOT)} (hash {J.prompt_hash()})")
    ids = [x for x in Path(a.ids).read_text().split() if x.strip()] if a.ids else sorted(st)
    have = [i for i in ids if i in k and str((st.get(i) or {}).get("text_ok")) == "1" and (TXT / f"{i}.txt").exists()]
    todo = [i for i in have if old.get(i, {}).get("status") != "done"]
    if a.limit:
        todo = todo[:a.limit]
    chars = sum(min(int(st[i]["chars"]), J.MAX_CHARS) for i in todo)
    print(f"{len(have)} kept records with usable text, {len(have) - len([i for i in have if old.get(i, {}).get('status') != 'done'])} already judged, {len(todo)} to judge "
          f"(one to three readings and six to eight judgements each; about {chars / 4e6:.1f}M tokens of text per reading)")
    if not a.yes or not todo:
        return 0
    papers = [(i, k[i]["title"]) for i in todo]
    results = J.batch_papers(papers, store, "t3judge") if a.batch else []
    got = {r["record_id"] for r in results}
    results += J.live_papers([p for p in papers if p[0] not in got], store, a.workers)
    old.update({r["record_id"]: r for r in results})
    J.write_summary(list(old.values()), store)
    from ..extraction.llm import spent
    print(f"${spent(store, J.MODEL):.2f} for every answer in this store so far (thinking included, batch answers at half price)")
    return status(a)


def band(s):
    return "under 0.05" if s < 0.05 else "0.05 to 0.5" if s < 0.5 else "0.5 and over"


def status(a):
    J = judge_module()
    k, st, sc = kept(), status_rows(), scores()
    rows = []
    for rid in sorted(st):
        t, j, q = st[rid], sc.get(rid), k.get(rid, {})
        done = bool(j) and j.get("status") == "done"
        if str(t["text_ok"]) != "1":
            state = "no usable text: for a reader"
        elif not done:
            state = "not judged yet" if not j else f"not judged: {j.get('status')}"
        else:
            state = "judged"
        low = min(j["judge"], key=j["judge"].get) if done else ""
        lowest = j["judge"][low] if done else None                 # the quantity the T1 pool cuts on (paper_tables.py): the lowest criterion's mean over the five judgements
        dec = "" if not done else ("excluded: " + J.LABEL.get(low, low) if lowest < CUT else "included" + (", flagged" if (j or {}).get("human_review") else ""))
        rows.append({"record_id": rid, "state": state, "decision": dec, "abstract_verdict": "every criterion met" if "T3" in (q.get("included_tiers") or "") else "full text to decide",
                     "lowest_mean": lowest if done else "", "band": band(lowest) if done else "", "lowest_criterion": J.LABEL.get(low, low), "score": round(j["score"], 3) if done else "",
                     **{c: (j["judge"][c] if done else "") for c in J.CRITS},
                     "flagged_for_a_reader": (j or {}).get("human_review_why", "") if done else "", "title_match": (j or {}).get("title_match", "") if done else "",
                     "pages": t.get("pages", ""), "length_flag": ("1 or 2 pages: an abstract or a poster?" if 0 < int(t.get("pages") or 0) <= 2 else
                                                                   "over 80 pages: a thesis, a book or a volume?" if int(t.get("pages") or 0) > 80 else ""),
                     "file": t["file"], "source": t["source"], "matched_by": t["matched_by"], "doi": q.get("doi") or "", "title": q.get("title", "")})
    if not rows:
        print("nothing yet"); return 0
    with (FT / "fulltext_decisions.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    jd = [r for r in rows if r["state"] == "judged"]
    out = {"kept_at_the_abstract": len(k), "with_a_pdf": len(rows), "by_state": dict(Counter(r["state"] for r in rows).most_common()),
           "decision_at_the_cut_of_0.05": {"included": sum(1 for r in jd if r["decision"].startswith("included")), "included_without_a_flag": sum(1 for r in jd if r["decision"] == "included"),
                                           "excluded": sum(1 for r in jd if r["decision"].startswith("excluded")),
                                           "excluded_for": dict(Counter(r["decision"][10:] for r in jd if r["decision"].startswith("excluded")).most_common())},
           "judged_by_band_of_the_lowest_criterion_mean": dict(Counter(r["band"] for r in jd).most_common()),
           "band_by_abstract_verdict": {v: dict(Counter(r["band"] for r in jd if r["abstract_verdict"] == v).most_common()) for v in ("every criterion met", "full text to decide")},
           "lowest_criterion_of_those_under_0.05": dict(Counter(r["lowest_criterion"] for r in jd if r["band"] == "under 0.05").most_common()),
           "flagged_for_a_reader": sum(1 for r in jd if r["flagged_for_a_reader"]),
           "flagged_among_0.05_and_over": sum(1 for r in jd if r["flagged_for_a_reader"] and r["band"] != "under 0.05")}
    (FT / "fulltext_summary.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--text", action="store_true"); ap.add_argument("--judge", action="store_true"); ap.add_argument("--status", action="store_true")
    ap.add_argument("--pdf-dir", default=DRIVE, help="the folder the T3 PDFs lie in"); ap.add_argument("--ids", help="a file of record ids (default: every kept record with text)")
    ap.add_argument("--limit", type=int); ap.add_argument("--yes", action="store_true"); ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--batch", action="store_true", help="with --judge: the calls as Gemini batch jobs, in rounds (half price)")
    a = ap.parse_args()
    for flag, fn in (("text", text), ("judge", judge), ("status", status)):
        if getattr(a, flag):
            return fn(a)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
