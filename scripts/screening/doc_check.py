#!/usr/bin/env python3
"""The document check: a stage before the sample-size gate (the user, 3 Dec 2026).

    python3 -m scripts.screening.doc_check --set pool --batch --yes      # the pool's papers with a text
    python3 -m scripts.screening.doc_check --set wide --batch --yes      # the widened search's
    python3 -m scripts.screening.doc_check --set pool --status           # the decisions again from the stored answers, no model call

Until this stage nothing asked what kind of document a file is. Three questions, before anything is counted:

    language   is the main language of the document English?
    results    does it report the results of a study that was carried out, or is it a preregistration, a protocol, a
               pre-analysis plan or a proposal?
    kind       is it a paper (a journal article, a conference paper, a working paper or preprint, a report of a study),
               or an abstract alone, a poster or slides, a thesis, a whole volume (proceedings, an issue, a book of
               several contributions), or some other document (front matter, a policy, a paper other than the record's)?

One call a paper sees the record's title, the page count, and the start and the end of the text (HEAD and TAIL
characters, with the page marks); it is run twice (r1, r2). The rule: a paper is excluded only when both runs give
the same excluding answer (not in English; no results; an abstract, a poster or slides; a thesis; a record that is
itself no paper, such as a news section). A whole volume or another document is not an exclusion of the record: the
file is wrong and the record goes back to the papers without a PDF. A paper whose title differs from the record's in
both runs goes on, listed for a person to look at: it is often the same study under another title. When the runs differ the paper goes on to the sample-size gate, and the difference is listed. A record without
a PDF for which no paper exists (a trial registration, a data or code deposit, an abstract or a talk: the download
round of 1 and 2 Dec, fulltext/T1/pdf_access_*.csv) is excluded at this stage as well, on that round's word.

The stage was added after both full-text passes had run, so it is applied to every paper with a text, those already
excluded included: --status says how many of each later verdict it would have taken out first. The files of the pool
are under screening/fulltext/T1/document/, the widened search's under screening/scopes/no_design/fulltext/document/:
prompts/, llm/ (the answers), document_check.csv (one row a paper: both runs and the decision).
"""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

ROOT = Path(__file__).resolve().parents[2]
TXT = ROOT / "data" / "pdfs" / "txt"
MODEL = "gemini-3.8-flash"
HEAD, TAIL = 26_000, 8_000
RUNS = ("r1", "r2")
KINDS = ["paper", "abstract_only", "poster_or_slides", "thesis", "whole_volume", "registration_or_protocol", "other_document"]
SETS = {"pool": ROOT / "screening" / "fulltext" / "T1" / "document", "wide": ROOT / "screening" / "scopes" / "no_design" / "fulltext" / "document"}

SYSTEM = """# What kind of document is this file?

You are given the title of a record in a literature review, the number of pages of the PDF found for it, and the
start and the end of the PDF's text (each page starts with a line `=== PAGE n ===`; the middle is left out). The
review keeps full papers that report the results of a study, in English. Say what the file is. Do not judge the
study's quality or its topic.

- **language**: the main language of the document's body, as an English word ("English", "Chinese", "Russian"). A
  paper in another language with an English abstract is in that other language.
- **kind**:
  - `paper`: a journal article, a conference paper, a working paper or preprint, or a report that presents a study
    in full (methods and findings), whatever its length;
  - `abstract_only`: an abstract, an extended abstract or a meeting abstract standing alone, usually one or two
    pages, without the study's methods and results in full;
  - `poster_or_slides`: a poster or a slide deck;
  - `thesis`: a bachelor's, master's or doctoral thesis or dissertation;
  - `whole_volume`: a proceedings volume, a journal issue, a book or a report with several separate contributions
    of different authors, of which the record's paper is at most one part;
  - `registration_or_protocol`: a preregistration, a trial registration, a registered report before its results, a
    study protocol, a pre-analysis plan or a research proposal;
  - `other_document`: anything else: front matter, a table of contents, a policy, a data description, an editorial,
    or clearly a different paper from the one the title names.
- **reports_results**: `yes` when the document reports findings from data of a study that was carried out
  (experiments run, data analysed, results stated); `no` when it only plans or proposes a study, or presents no
  findings from data (a registration, a protocol, a conceptual essay, a call); `unclear` when the given text does
  not let you tell.
- **is_the_titled_paper**: `yes` when the file is the work the title names (another version of it counts, and so does
  a translation of the title); `no` when it is clearly another work; `unclear` otherwise.
- **reason**: one sentence naming what you saw (the thesis statement on the title page, "Study protocol", the list
  of contributions, the missing results section).
"""

SCHEMA = {"type": "object", "properties": {
    "language": {"type": "string"}, "kind": {"type": "string", "enum": KINDS}, "reports_results": {"type": "string", "enum": ["yes", "no", "unclear"]},
    "is_the_titled_paper": {"type": "string", "enum": ["yes", "no", "unclear"]}, "reason": {"type": "string"}},
    "required": ["language", "kind", "reports_results", "is_the_titled_paper", "reason"]}

PHASH = hashlib.sha256((SYSTEM + json.dumps(SCHEMA, sort_keys=True) + f"{HEAD}:{TAIL}").encode()).hexdigest()[:10]
COLS = ["record_id", "pages", "decision", "reason", "later_verdict", "language_r1", "language_r2", "kind_r1", "kind_r2", "results_r1", "results_r2", "titled_r1", "titled_r2", "why_r1", "why_r2", "title"]


def papers(which):
    """[(record id, title, pages, the verdict the later stages gave)] for the papers of a set that have a readable text."""
    out = []
    if which == "pool":
        from ..search import paper_tables as P
        inc = P.flow_counts(document=False)["included_ids"]       # what the later stages said, this check left aside
        titles = {}
        for l in (ROOT / "screening" / "abstract" / "decisions.jsonl").open():
            r = json.loads(l); titles[r["record_id"]] = r.get("title") or ""
        st = {r["rid"]: r for r in csv.DictReader((ROOT / "data" / "pdfs" / "status.csv").open())}
        gate = {r["record_id"]: r for r in csv.DictReader((ROOT / "screening" / "fulltext" / "T1" / "sample_size" / "n_first_routing_v2.csv").open())}
        for rid, g in sorted(gate.items()):
            if not (TXT / f"{rid}.txt").exists():
                continue
            later = "included" if rid in inc else ("excluded: the sample size" if g["verdict_v2"] == "exclude" else "excluded: the criteria or a reader")
            out.append((rid, titles.get(rid, ""), (st.get(rid) or {}).get("pages", ""), later))
    else:
        d = ROOT / "screening" / "scopes" / "no_design" / "fulltext"
        dec = {r["record_id"]: r for r in csv.DictReader((d / "fulltext_decisions.csv").open(encoding="utf-8"))}
        for r in csv.DictReader((d / "text_status.csv").open()):
            rid = r["record_id"]
            if str(r["text_ok"]) == "1" and (TXT / f"{rid}.txt").exists() and rid in dec:
                x = dec[rid]["decision"]
                out.append((rid, dec[rid]["title"], r["pages"], "excluded: the sample size" if "sample size" in x and x.startswith("excluded") else
                            "excluded: the criteria" if x.startswith("excluded") else "included" if x.startswith("included") else x))
    return out


def excerpt(rid):
    t = (TXT / f"{rid}.txt").read_text(encoding="utf-8", errors="ignore")
    if len(t) <= HEAD + TAIL + 2000:
        return t
    return t[:HEAD] + f"\n\n[… the middle of the text, {len(t) - HEAD - TAIL:,} characters, is left out …]\n\n" + t[-TAIL:]


def ask(client, store, rid, title, pages, run):
    from ..extraction.llm import Cache, cached_call
    cache = Cache(store / f"{rid}.jsonl")
    return cached_call(cache, client, f"document:{PHASH}:{run}", SYSTEM, f"Title of the record: {title}\nPages of the PDF: {pages}\n\nThe text:\n\n{excerpt(rid)}",
                       SCHEMA, model=MODEL, max_tokens=8000)


def decide(a, b):
    """(decision, reason) from the two runs: an exclusion needs both."""
    if not a or not b:
        return "not checked", ""
    eng = lambda x: (x.get("language") or "").strip().lower().startswith("english")
    if not eng(a) and not eng(b):
        return "excluded: not in English", f"{a.get('language')}"
    for kinds, label in ((("registration_or_protocol",), "excluded: no results (a registration, a protocol or a proposal)"), (("abstract_only", "poster_or_slides"), "excluded: an abstract, a poster or slides"),
                         (("thesis",), "excluded: a thesis")):
        if a["kind"] in kinds and b["kind"] in kinds:
            return label, a.get("reason", "")
    if a["kind"] == "other_document" and b["kind"] == "other_document" and a["is_the_titled_paper"] == "yes" and b["is_the_titled_paper"] == "yes":
        return "excluded: not a paper (news, an editorial, front matter or the like)", a.get("reason", "")       # the record itself is no paper
    if a["kind"] in ("whole_volume", "other_document") and b["kind"] in ("whole_volume", "other_document"):
        return "wrong file: a whole volume or another document", a.get("reason", "")
    if a["kind"] == "paper" and b["kind"] == "paper" and a["reports_results"] == "no" and b["reports_results"] == "no":
        return "excluded: no results (a registration, a protocol or a proposal)", a.get("reason", "")
    if a["is_the_titled_paper"] == "no" and b["is_the_titled_paper"] == "no":
        # a paper under another title is often the same study (a working paper retitled: af044e33a478 in the first run), so the
        # paper goes on and the difference is listed for a person to look at
        return "passes: the file's title differs from the record's (to check)", a.get("reason", "")
    same = a["kind"] == b["kind"] and eng(a) == eng(b) and a["reports_results"] == b["reports_results"]
    return ("passes" if same and a["kind"] == "paper" else "passes: the runs differ or are unsure"), ("" if same else f"{a['kind']}/{b['kind']}, results {a['reports_results']}/{b['reports_results']}, {a.get('language')}/{b.get('language')}")


def run(a):
    from ..extraction.llm import client as make_client, spent
    out = SETS[a.set]; store = out / "llm" / f"document_{PHASH}_{MODEL}"
    store.mkdir(parents=True, exist_ok=True); (out / "prompts").mkdir(parents=True, exist_ok=True)
    (out / "prompts" / "document_v1.md").write_text(f"<!-- the document check, v1; hash {PHASH}; {MODEL}; the first {HEAD:,} and the last {TAIL:,} characters of the text -->\n\n" + SYSTEM, encoding="utf-8")
    ps = papers(a.set)
    if a.limit:
        ps = ps[:a.limit]
    chars = sum(min(HEAD + TAIL + 2000, (TXT / f"{p[0]}.txt").stat().st_size) for p in ps)
    print(f"{len(ps)} papers x {len(RUNS)} runs (prompt {PHASH}, {MODEL}); about {len(RUNS) * chars / 4e6:.1f}M tokens of text", flush=True)
    if a.yes:
        if a.batch:
            from .fulltext_batch import rounds

            def build(col):
                for rid, title, pages, _ in ps:
                    for r in RUNS:
                        ask(col, store, rid, title, pages, r)
            rounds(build, f"doc{a.set}", MODEL)
        client = make_client()                                        # what a batch left open, and a run without --batch

        def one(job):
            (rid, title, pages, _), r = job
            try:
                ask(client, store, rid, title, pages, r)
            except Exception as e:  # noqa: BLE001
                return f"{rid} {r}: {str(e)[:100]}"
        with ThreadPoolExecutor(max_workers=6) as ex:
            errs = [e for e in ex.map(one, [(p, r) for p in ps for r in RUNS]) if e]
        for e in errs[:10]:
            print("  ", e)
        print(f"${spent(store, MODEL):.2f} for the answers in this store (thinking included, batch answers at half price)")
    return status(a)


def no_paper():
    """The records without a PDF for which no paper exists, from the download round's status file."""
    out = {}
    for f in sorted((ROOT / "screening" / "fulltext" / "T1").glob("pdf_access_*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8-sig")):
            if r["status"].startswith("no paper to retrieve"):
                out[r["record_id"]] = r
    return out


def status(a):
    from ..extraction.llm import Cache
    out = SETS[a.set]; store = out / "llm" / f"document_{PHASH}_{MODEL}"
    rows = []
    for rid, title, pages, later in papers(a.set):
        c = Cache(store / f"{rid}.jsonl") if (store / f"{rid}.jsonl").exists() else None
        A, B = [((c.get(f"document:{PHASH}:{r}") or {}).get("answer") if c else None) for r in RUNS]
        dec, why = decide(A, B)
        rows.append({"record_id": rid, "pages": pages, "decision": dec, "reason": why, "later_verdict": later,
                     **{f"{k}_{r}": (x or {}).get(src, "") for r, x in zip(RUNS, (A, B)) for k, src in (("language", "language"), ("kind", "kind"), ("results", "reports_results"), ("titled", "is_the_titled_paper"), ("why", "reason"))},
                     "title": title})
    search = "original" if a.set == "pool" else "widened"
    for rid, r in sorted(no_paper().items()):
        if r["search"] == search:
            rows.append({"record_id": rid, "pages": "", "decision": "excluded: " + r["status"], "reason": r["note"], "later_verdict": "no PDF", "title": r["title"]})
    out.mkdir(parents=True, exist_ok=True)
    with (out / "document_check.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, restval=""); w.writeheader(); w.writerows(rows)
    checked = [r for r in rows if r["later_verdict"] != "no PDF" and r["decision"] != "not checked"]
    summary = {"set": a.set, "papers_with_a_text": sum(1 for r in rows if r["later_verdict"] != "no PDF"), "checked": len(checked),
               "decision": dict(Counter(r["decision"] for r in checked).most_common()),
               "excluded_or_wrong_file_by_the_later_verdict": {v: dict(Counter(r["decision"] for r in checked if r["later_verdict"] == v and not r["decision"].startswith("passes")).most_common())
                                                               for v in sorted({r["later_verdict"] for r in checked})},
               "records_without_a_pdf_for_which_no_paper_exists": dict(Counter(r["decision"][10:] for r in rows if r["later_verdict"] == "no PDF").most_common())}
    (out / "document_summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--set", choices=list(SETS), required=True); ap.add_argument("--batch", action="store_true"); ap.add_argument("--yes", action="store_true")
    ap.add_argument("--status", action="store_true"); ap.add_argument("--limit", type=int)
    a = ap.parse_args()
    return status(a) if a.status else run(a)


if __name__ == "__main__":
    sys.exit(main())
