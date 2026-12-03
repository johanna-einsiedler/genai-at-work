#!/usr/bin/env python3
"""The full-text stages for the records the widened search kept at the abstract (the user, 2 Dec 2026).

    python3 -I scripts/screening/no_design_fulltext.py --text [--ids FILE]   # the PDFs' text, page by page (PDFs are files from outside: -I)
    python3 -m scripts.screening.no_design_fulltext --gate [--ids FILE] --yes  # the sample-size gate, two runs a paper, the pool's rule
    python3 -m scripts.screening.no_design_fulltext --judge --yes              # the other criteria, on the papers the gate lets through
    python3 -m scripts.screening.no_design_fulltext --status
    python3 -m scripts.screening.no_design_fulltext --gate --batch --yes       # either pass through the Batch API (half price, in rounds:
    python3 -m scripts.screening.no_design_fulltext --judge --batch --yes      #   fulltext_batch.py); what a batch leaves open is called live

The two passes are the pool's own, with the same prompts, model and rules (scripts/screening/n_first.py; fulltext_judge.py
as its second pass, FULLTEXT_PASS=2): more than 200 people in one study at the work unit (both runs over 200 pass, both
at 200 or under or per-recipient statistics only exclude, anything else goes to a reader), then criteria 1, 2 and 4, a
paper being excluded when the judge's score is below 0.05. Only the folder differs: everything is written under
screening/scopes/no_design/fulltext/ (sample_size/, other_criteria/), nothing of the pool's files is read or changed, and
the records are not in the pool or its flow. The papers are the kept records (wider_kept.jsonl) whose PDF is on disk
(data/pdfs/pdf/no_design/); --ids narrows them. The text goes to data/pdfs/txt/<record id>.txt beside the pool's (the
ids, "nd…", cannot collide), with fulltext/text_status.csv saying how much text each PDF gave. A gate decision "route"
is a paper whose size the gate leaves open; the judge reads it all the same, since a paper that fails there needs no
answer. Since 2 Dec 2026 (the user) such a paper, when the judge keeps it, is not read by a person: it goes on to the
extraction, and its record settles the size or sends it to a coder (scripts/extraction/route.py). The runs' notes
below say "for a reader", as the rule stood when they were written.

First run (2 Dec 2026): the 207 kept records whose PDF the user downloaded by hand (45 with every criterion met at the
abstract, 162 kept for the full text to decide). One PDF has no text layer. Gate: 80 excluded (both runs at 200 or
under, or statistics per document only), 10 passed, 116 for a reader, 109 of them because a run found no count, mostly
papers in which the gate found no study of work with the AI against work without it. Judge on the 126: 75 excluded
(59 the AI is not the treatment, 10 no work outcome, 6 the design), 51 kept: 5 with the gate passed and no flag, 2 with
the gate passed and a flag, 44 whose sample size is for a reader (24 of them with a score under 0.5). In the pool 5 of
the 38 routed papers the judge kept survived the reader. $11.72 for the gate, $11.91 for the judge. Not read yet: the
463 PDFs fetched automatically; 594 kept records have no PDF. fulltext/fulltext_decisions.csv has one row per paper.

Second run (2 Dec 2026, evening): the 463 PDFs fetched automatically, all with a text layer. Gate: 192 excluded, 56
passed, 215 for a reader ($21.85). Judge on the 271: 132 excluded (96 the AI is not the treatment, 21 the design, 15 no
work outcome), 139 kept: 32 with the gate passed and no flag, 6 with the gate passed and a flag, 101 whose sample size
is for a reader. Over both runs, 669 papers read: 479 excluded, 190 kept (37 without a flag, 9 of them with a score
under 0.5; 8 flagged; 145 with the sample size for a reader). 16 judged papers have a title that does not match the
record's (title_match under 1 in fulltext_decisions.csv), 2 of them among the 37: the file may be another document.
The paper counted as a scan in the first run (nd2fc2f9fc73) was a failure of the text step (a lone surrogate in the
extracted text; the empty file it left made the step skip the paper afterwards): it is readable and not read yet.
Placed and not read: 172 (170 downloaded by hand on 2 Dec, one found in the drive's T3 folder, and that paper).

Third run (2 Dec 2026, night): those 172, both passes as batch jobs (--batch; the gate in one round of five jobs in four
minutes, the judge in seven rounds in 26 minutes). Gate: 69 excluded, 24 passed, 79 for a reader (63 no count, 10 runs
that disagree, 6 mixed units); $12.86. Judge on the 103: 45 excluded (32 the AI is not the treatment, 8 no work
outcome, 5 the design), 58 kept: 16 with the gate passed and no flag, 2 flagged, 40 whose sample size is for a reader;
$11.53. Over the three runs, 841 papers read (every kept record with a PDF): 592 excluded (341 the sample size, 187
the treatment, 32 the outcome, 32 the design), 249 kept: 53 without a flag (14 of them with a score under 0.5, 2 with
a title that does not match), 10 flagged, 186 with the sample size for a reader (116 of them with a score under 0.5).
The exclusion rule is the pool's since this run: the lowest criterion's mean over the five judgements under 0.05
(before, the judge's score, the mean of the five runs' lowest, was compared; one paper, nd3406572431, is kept for a
reader under the pool's rule and was excluded under the other).

The first two runs cost more than was written at the time: the gate's printed dollars left out the thinking tokens and
the judge printed none. From the stored usage: first run $18.55 for the gate and $25.05 for the judge, second run
$50.87 and $56.02.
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
SCOPE = ROOT / "screening" / "scopes" / "no_design"
FT = SCOPE / "fulltext"
PDF = ROOT / "data" / "pdfs" / "pdf" / "no_design"
TXT = ROOT / "data" / "pdfs" / "txt"
CUT = 0.05                                                         # a paper is excluded when its lowest criterion, averaged over the five judgements, is below this (the pool's rule)


def kept():
    return {json.loads(l)["record_id"]: json.loads(l) for l in (SCOPE / "wider_kept.jsonl").open(encoding="utf-8")}


def unreadable(body):
    """Why a text layer cannot be read although it has characters, or "": some PDFs give glyph codes ("/g76/g86…",
    "/i255/45…") or control characters for every letter (a font without a usable encoding). Three such papers were
    gated and judged as if readable until 3 Dec 2026; the judge gave them 0.5 on every criterion."""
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


def length_flag(pages):
    """Nothing in the screening asks what kind of document a file is; the page count is the one sign that costs nothing."""
    try:
        n = int(pages)
    except (TypeError, ValueError):
        return ""
    return "1 or 2 pages: an abstract or a poster?" if 0 < n <= 2 else "over 80 pages: a thesis, a book or a volume?" if n > 80 else ""


def on_drive():
    """{record id: row} for the PDFs read where they lie on the external drive (pdfs/on_drive_*.csv), not copied here."""
    out = {}
    for f in sorted((SCOPE / "pdfs").glob("on_drive_*.csv")):
        out.update({r["record_id"]: r for r in csv.DictReader(f.open(encoding="utf-8"))})
    return out


def wanted(a):
    """The kept records with a PDF: one placed in data/pdfs/pdf/no_design/, or one on the external drive that was read there."""
    d = on_drive()
    f = FT / "text_status.csv"                                         # a paper whose text is here is in hand wherever its PDF lies now (the excluded
    read = {r["record_id"] for r in csv.DictReader(f.open())} if f.exists() else set()   # papers' PDFs were moved off this disk on 3 Dec 2026: fulltext/T1/pdfs_moved_out_20261203.csv)
    ids = [x for x in Path(a.ids).read_text().split() if x.strip()] if a.ids else sorted({p.stem for p in PDF.glob("*.pdf")} | set(d) | read)
    k = kept()
    return [i for i in ids if i in k and ((PDF / f"{i}.pdf").exists() or i in d or i in read)], k


def text(a):
    try:
        from pypdf import PdfReader
    except ImportError:                                            # under -I the user's packages are not on the path: add that one folder
        import site
        sys.path.append(site.getusersitepackages())
        from pypdf import PdfReader
    ids, _ = wanted(a)
    drive = on_drive()
    FT.mkdir(parents=True, exist_ok=True); TXT.mkdir(parents=True, exist_ok=True)
    f = FT / "text_status.csv"
    rows = {r["record_id"]: r for r in csv.DictReader(f.open())} if f.exists() else {}
    for rid, r in rows.items():                                        # texts read before the check of 3 Dec 2026
        if str(r["text_ok"]) == "1" and (TXT / f"{rid}.txt").exists():
            why = unreadable((TXT / f"{rid}.txt").read_text(encoding="utf-8", errors="ignore"))
            if why:
                r["text_ok"], r["note"] = 0, why
    for n, rid in enumerate(ids, 1):
        if rid in rows and (TXT / f"{rid}.txt").exists():
            continue
        src = PDF / f"{rid}.pdf"
        if not src.exists():                                           # on the external drive: read where it lies (--drive-dir is the folder the list's paths start from)
            src = Path(a.drive_dir) / drive[rid]["file"]
            if not src.exists():
                print(f"   {rid}: {src} is not there (is the drive connected?)", flush=True)
                continue
        try:
            rd = PdfReader(str(src)); out = []
            for i, page in enumerate(rd.pages, start=1):
                out.append(f"\n=== PAGE {i} ===\n"); out.append(page.extract_text() or "")
            body = "".join(out); pages = len(rd.pages); chars = len(body)
            body = body.encode("utf-8", "replace").decode("utf-8")       # a lone surrogate in the extracted text must not turn a readable PDF into an "unreadable" one
            (TXT / f"{rid}.txt").write_text(body, encoding="utf-8")
            why = unreadable(body)
            rows[rid] = {"record_id": rid, "pages": pages, "chars": chars, "chars_per_page": round(chars / pages) if pages else 0, "text_ok": int(pages > 0 and chars / pages >= 200 and not why), "note": why}
        except Exception as e:  # noqa: BLE001
            rows[rid] = {"record_id": rid, "pages": 0, "chars": 0, "chars_per_page": 0, "text_ok": 0, "note": f"unreadable: {type(e).__name__}"}
        if n % 50 == 0:
            print(f"   {n}/{len(ids)}", flush=True)
    with f.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["record_id", "pages", "chars", "chars_per_page", "text_ok", "note"]); w.writeheader(); w.writerows(sorted(rows.values(), key=lambda r: r["record_id"]))
    ok = sum(1 for i in ids if str(rows[i]["text_ok"]) == "1")
    print(f"{len(ids)} PDFs: {ok} with a usable text layer, {len(ids) - ok} without (scanned or unreadable) -> {f.relative_to(ROOT)}")
    return 0


def readable(ids):
    f = FT / "text_status.csv"
    st = {r["record_id"]: r for r in csv.DictReader(f.open())} if f.exists() else {}
    return [i for i in ids if str((st.get(i) or {}).get("text_ok")) == "1" and (TXT / f"{i}.txt").exists()]


def gate(a):
    from . import n_first as N
    N.SS = FT / "sample_size"; N.T1 = FT                             # the scope's folder; the functions read these names when called
    N.SS.mkdir(parents=True, exist_ok=True)
    ids, k = wanted(a)
    ids = readable(ids)
    seen = {r["record_id"] for r in csv.DictReader((N.SS / "n_first.csv").open())} if (N.SS / "n_first.csv").exists() else set()
    todo = [i for i in ids if i not in seen]
    lst = N.SS / "to_gate.csv"
    with lst.open("w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["record_id", "title"]); w.writerows([i, k[i]["title"]] for i in todo)
    print(f"{len(ids)} papers with text, {len(ids) - len(todo)} already through the gate, {len(todo)} to run")
    if not todo:
        return N.write_routing_v2() if (N.SS / "n_first_routing.csv").exists() else 0
    if a.batch and a.yes:                                              # the same calls as a batch job; the run below then finds them answered
        from .fulltext_batch import rounds
        store = N.SS / "llm" / f"n_first_{N.MODEL}"; store.mkdir(parents=True, exist_ok=True)

        def build(col):
            for i in todo:
                for run in ("r1", "r2"):
                    N.one(i, k[i]["title"], run, col, N.MODEL, store)
        rounds(build, "ndgate", N.MODEL, empty_lists_ok=True)
    sys.argv = ["n_first", "--rids-from", str(lst)] + (["--yes"] if a.yes else [])
    rc = N.main()
    return N.write_routing_v2() if a.yes and not rc else rc


def survivors():
    f = FT / "sample_size" / "n_first_routing_v2.csv"
    return {r["record_id"]: r for r in csv.DictReader(f.open()) if r["verdict_v2"] in ("pass", "route")} if f.exists() else {}


def judge(a):
    os.environ["FULLTEXT_PASS"] = "2"; os.environ["FULLTEXT_DIR"] = str(FT / "other_criteria")
    from . import fulltext_judge as J
    from .fulltext_judge import Cache
    k = kept(); surv = survivors()
    store = J.STORE / f"{J.prompt_hash()}_{J.MODEL}"; store.mkdir(parents=True, exist_ok=True)
    print(f"prompt written: {J.write_prompt_file().relative_to(ROOT)} (hash {J.prompt_hash()})")
    old = {}
    if (J.FULLTEXT / "fulltext_scores.jsonl").exists():
        for l in (J.FULLTEXT / "fulltext_scores.jsonl").open():
            r = json.loads(l); old[r["record_id"]] = r
    todo = [i for i in sorted(surv) if old.get(i, {}).get("status") != "done" and (TXT / f"{i}.txt").exists()]
    print(f"{len(surv)} papers through the gate (passed or for a reader), {len(surv) - len(todo)} already judged, {len(todo)} to judge ({J.JUDGE_RUNS} judge runs each)")
    if not a.yes or not todo:
        return 0
    results = J.batch_papers([(i, k[i]["title"]) for i in todo], store, "ndjudge") if a.batch else []
    results += J.live_papers([(i, k[i]["title"]) for i in todo if i not in {r["record_id"] for r in results}], store, a.workers)
    old.update({r["record_id"]: r for r in results})
    J.write_summary(list(old.values()), store)
    from ..extraction.llm import spent
    print(f"${spent(store, J.MODEL):.2f} for every answer in this store so far (thinking included, batch answers at half price)")
    return status(a)


def status(a):
    k = kept()
    st = {r["record_id"]: r for r in csv.DictReader((FT / "text_status.csv").open())} if (FT / "text_status.csv").exists() else {}
    g = {r["record_id"]: r for r in csv.DictReader((FT / "sample_size" / "n_first_routing_v2.csv").open())} if (FT / "sample_size" / "n_first_routing_v2.csv").exists() else {}
    j = {}
    f = FT / "other_criteria" / "fulltext_scores.jsonl"
    if f.exists():
        for l in f.open():
            r = json.loads(l); j[r["record_id"]] = r
    rows = []
    for rid in sorted(st):
        t, gg, jj = st[rid], g.get(rid), j.get(rid)
        if str(t["text_ok"]) != "1":
            dec = "no usable text: for a reader"
        elif not gg:
            dec = "not through the gate yet"
        elif gg["verdict_v2"] == "exclude":
            dec = "excluded: the sample size"
        elif not jj or jj.get("status") != "done":
            dec = "through the gate, not judged yet"
        elif min(jj["judge"].values()) < CUT:                        # the pool's quantity (paper_tables.py): the lowest criterion's mean over the five judgements;
            dec = "excluded: " + min(jj["judge"], key=jj["judge"].get)   # until 2 Dec 2026 this compared the judge's `score` (the mean of the five runs' lowest), which differs for one paper
        else:
            # a routed paper the judge keeps goes on to the extraction, whose record settles the size (extraction/route.py; the user, 2 Dec 2026)
            dec = "included" + (", the sample size left to the extraction" if gg["verdict_v2"] == "route" else "") + (", flagged for a reader" if jj.get("human_review") and gg["verdict_v2"] != "route" else "")
        rows.append({"record_id": rid, "decision": dec, "abstract_verdict": k.get(rid, {}).get("verdict", ""), "gate": (gg or {}).get("verdict_v2", ""), "n_max_r1": (gg or {}).get("n_max_r1", ""), "n_max_r2": (gg or {}).get("n_max_r2", ""),
                     "score": "" if not jj or jj.get("status") != "done" else round(jj["score"], 3), "human_review_why": (jj or {}).get("human_review_why", ""), "title_match": (jj or {}).get("title_match", ""),
                     "pages": t.get("pages", ""), "length_flag": length_flag(t.get("pages")),
                     "doi": k.get(rid, {}).get("doi") or "", "title": k.get(rid, {}).get("title", "")})
    if not rows:
        print("nothing yet"); return 0
    with (FT / "fulltext_decisions.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    c = Counter(r["decision"].split(":")[0].split(",")[0] for r in rows)
    out = {"papers_with_a_pdf_read": len(rows), "by_decision": dict(c.most_common()), "excluded_for": dict(Counter(r["decision"] for r in rows if r["decision"].startswith("excluded")).most_common()),
           "included": sum(1 for r in rows if r["decision"].startswith("included")), "included_without_a_flag": sum(1 for r in rows if r["decision"] == "included"),
           "included_with_the_sample_size_left_to_the_extraction": sum(1 for r in rows if "left to the extraction" in r["decision"]),
           "included_flagged_by_the_judge": sum(1 for r in rows if r["decision"].endswith("flagged for a reader"))}
    from .excl_audit import reference_words                      # the judge's exclusions are read by no one: the first review's rate is their reference (the user, 2 Dec 2026)
    nj = sum(1 for r in rows if r["decision"].startswith("excluded: t1_"))
    out["judge_exclusions_not_read"] = nj
    out["their_reference"] = reference_words(nj)
    (FT / "fulltext_summary.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--text", action="store_true"); ap.add_argument("--gate", action="store_true"); ap.add_argument("--judge", action="store_true"); ap.add_argument("--status", action="store_true")
    ap.add_argument("--ids", help="a file of record ids (default: every kept record with a PDF)"); ap.add_argument("--yes", action="store_true"); ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--batch", action="store_true", help="with --gate or --judge: the calls as Gemini batch jobs, in rounds (half price)")
    ap.add_argument("--drive-dir", default="/Volumes/J/gen_ai_at_work_T1_pdfs", help="with --text: the folder on the external drive that pdfs/on_drive_*.csv lists files of")
    a = ap.parse_args()
    for flag, fn in (("text", text), ("gate", gate), ("judge", judge), ("status", status)):
        if getattr(a, flag):
            return fn(a)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
