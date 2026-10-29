#!/usr/bin/env python3
"""Cut a paper's text layer to what was done and found: methods and results (and the tables
of an appendix), with the abstract kept apart. Introduction, background, discussion,
conclusion and references are dropped so that the reading rests on what was implemented,
not on how the authors frame it.

    python3 -m scripts.extraction.sections --ids FILE        # report per paper what was kept
    python3 -m scripts.extraction.sections --show RID        # print the cut text

Headings are recognised on their own line (numbered or not, upper or title case); the page
markers `=== PAGE n ===` are kept so that quotes keep their page. When neither a methods nor
a results heading is found the whole text is kept and the report says so; when only one is
found, the text from that heading to the references is kept.
"""

import argparse
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.fulltext_judge import MAX_CHARS, TXT, raw_pages  # noqa: E402

# a heading is classified by the words it contains, the later entries winning over the earlier
KEYWORDS = [
    ("references", r"\breferences?\b|\bbibliography\b|works\s+cited|acknowledg|\bfunding\b|\bdeclarations?\b|conflicts?\s+of\s+interest|data\s+availability|author\s+contributions|\bethics\b|competing\s+interests|\bdisclosures?\b"),
    ("intro", r"\bintroduction\b|\bmotivation\b|\boverview\b|technical\s+primer"),
    ("literature", r"related\s+(work|literature|research)|prior\s+(work|literature|research)|previous\s+(work|literature|research)|\bliterature\b|theoretical\s+(background|framework)|\btheory\b|\bhypothes[ie]s\b|conceptual\s+(framework|background)"),
    ("discussion", r"\bdiscussion\b|\bimplications?\b|\blimitations?\b|\bconclusions?\b|concluding\s+remarks|future\s+(work|research|directions)|general\s+discussion"),
    ("methods", r"\bmethods?\b|\bmethodology\b|\bdata\b|study\s+design|experimental\s+(design|setup|set-up|procedure)|research\s+design|\bdesign\b|empirical\s+(strategy|approach|framework|design|setting|specification)|\bsetting\b|\bparticipants?\b|\bprocedure\b|\bsample\b|\bmeasures?\b|\bidentification\b|\bestimation\b|\bexperiments?\b|\bintervention\b|\btreatment\b|\bdeployment\b|summary\s+statistics|\bvariables?\b|\btasks?\b|\bmaterials\b|\brecruitment\b|\bsubjects\b|\binstitutional\s+(background|setting|context)\b|\bstudy\s+[1-9]\b"),
    ("results", r"\bresults?\b|\bfindings\b|\banalys[ie]s\b|\boutcomes?\b|\bevaluation\b|\bestimates\b|treatment\s+effects?|\bheterogeneity\b|\bmechanisms?\b|\badoption\b|\badherence\b|\blearning\b|\battrition\b|\bproductivity\b|\bperformance\b|\bquality\b|robustness"),
    ("appendix", r"\bappendix\b|\bappendices\b|\bsupplement(ary|al)?\b|online\s+appendix|additional\s+(tables|results|analyses|exhibits)"),
]
KEEP = {"methods", "results", "appendix"}
NUM = r"(?:(?:[1-9]\d?|[IVX]{1,4}|[A-H])(?:\.\d+)*\.?\s+)?"
HEADING = re.compile(r"^\s*" + NUM + r"(?P<name>[A-Za-z][A-Za-z0-9 ,&/:\-]{2,60})\s*$")
TABLE_LINE = re.compile(r"^\s*(Table|Figure|Panel|Exhibit)\s+[A-Z]?\d+", re.I)
ABSTRACT = re.compile(r"^\s*(abstract|summary)\b[:.]?\s*", re.I)
MIN_HEADING_GAP = 400          # a heading closer than this to the previous one is not a section start
TITLE_BLOCK = 1500             # characters at the top where author lines look like headings


def classify(name):
    """The kind a heading announces, from the words it contains; a discussion or conclusion
    word wins over methods or results words ('4.4 Discussion'), references over everything."""
    n = name.strip().lower().rstrip(":")
    hit = None
    for kind, pat in KEYWORDS:
        if re.search(pat, n):
            if kind == "references":
                return kind
            if kind == "discussion":
                return kind
            hit = hit or kind if kind not in ("intro", "literature") else (hit or kind)
            if kind in KEEP and hit in ("intro", "literature"):
                hit = kind
    return hit


def scan(raw):
    """(lines, headings): the text's lines and the section headings recognised in them as
    (line index, kind, text), a heading too close to the previous one dropped, tables and
    figures after the references counted as the appendix."""
    lines = raw.splitlines()
    marks, seen_chars = [], 0
    for i, line in enumerate(lines):
        seen_chars += len(line) + 1
        if line.startswith("=== PAGE "):
            continue
        s = line.strip()
        if not s or len(s) > 70 or not s[0].isalnum() or seen_chars < TITLE_BLOCK:
            continue
        if TABLE_LINE.match(s):
            marks.append((i, "table", s))           # a table or figure block: kept when it follows the references
            continue
        m = HEADING.match(s)
        if not m:
            continue
        # a heading is numbered, Title Case or ALL CAPS; ordinary short lines are not headings
        if not (re.match(r"^\s*(\d|[IVX]+\.|[A-H]\s)", s) or s.isupper() or s.istitle() or s[0].isupper() and len(s.split()) <= 4):
            continue
        kind = classify(m.group("name"))
        if kind:
            marks.append((i, kind, s))
    filtered, last_i = [], None
    after_refs = False
    for i, kind, s in marks:
        if kind == "table":
            if after_refs:                             # tables and figures after the references are the appendix
                filtered.append((i, "appendix", s)); last_i = i
            continue
        if last_i is None or sum(len(l) for l in lines[last_i:i]) >= MIN_HEADING_GAP or kind == "references":
            filtered.append((i, kind, s))
            last_i = i
            if kind == "references":
                after_refs = True
    return lines, filtered


def body_lines(raw):
    """[(page, line)] of the paper's body for the deterministic checks: from the first recognised
    heading (the title block and the abstract before it left out) to the references, the
    references left out and an appendix after them kept. When no heading is recognised, the
    first page is left out (the abstract sits there) and the rest kept."""
    lines, filtered = scan(raw)
    first = filtered[0][0] if filtered else None
    refs = next((i for i, k, _ in filtered if k == "references"), None)
    back = next((i for i, k, _ in filtered if k == "appendix" and refs is not None and i > refs), None)
    out, page = [], 0
    for i, line in enumerate(lines):
        if line.startswith("=== PAGE "):
            m = re.match(r"=== PAGE (\d+)", line)
            page = int(m.group(1)) if m else page
            continue
        if (i < first) if first is not None else (page <= 1):
            continue
        if refs is not None and i >= refs and (back is None or i < back):
            continue
        out.append((page, line))
    return out


def cut(raw):
    """(text to read, report, abstract). Keeps the page markers, the methods/results/appendix
    sections and returns the abstract apart; drops the rest when the split is recognised."""
    lines, filtered = scan(raw)
    kinds = {k for _, k, _ in filtered}
    abstract = ""
    first_heading = filtered[0][0] if filtered else len(lines)
    for i, line in enumerate(lines[:first_heading]):
        if ABSTRACT.match(line.strip()):
            abstract = " ".join(l.strip() for l in lines[i:first_heading] if not l.startswith("=== PAGE ")).strip()[:3000]
            abstract = ABSTRACT.sub("", abstract, count=1)
            break
    report = {"headings": [(k, s) for _, k, s in filtered], "found_methods": "methods" in kinds, "found_results": "results" in kinds,
              "mode": "full", "chars_total": len(raw), "chars_kept": len(raw), "abstract_found": bool(abstract)}
    report["front_matter"] = " ".join(l.strip() for l in lines[:40] if not l.startswith("=== PAGE "))[:TITLE_BLOCK]
    if "methods" not in kinds and "results" not in kinds:
        return raw[:MAX_CHARS], report, abstract
    report["mode"] = "methods+results+appendix" if ("methods" in kinds and "results" in kinds) else "from the first kept heading"
    starts = {i: k for i, k, _ in filtered}
    state, out = "drop", []
    for i, line in enumerate(lines):
        if i in starts:
            state = "keep" if starts[i] in KEEP else "drop"
        if state == "keep" or line.startswith("=== PAGE "):
            out.append(line)
    text = "\n".join(out)
    text = re.sub(r"(=== PAGE \d+ ===\n)+(?==== PAGE )", "", text)
    report["chars_kept"] = len(text)
    return text[:MAX_CHARS], report, abstract


def cut_paper(rid):
    raw, _ = raw_pages(rid)
    if raw is None:
        return None, None, None
    return cut(raw)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids")
    ap.add_argument("--show")
    a = ap.parse_args()
    if a.show:
        text, rep, abstract = cut_paper(a.show)
        print(f"# {rep}\n# abstract: {abstract[:300]}\n")
        print(text)
        return 0
    ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else [p.stem for p in sorted(TXT.glob("*.txt"))]
    modes = {}
    for rid in ids:
        text, rep, abstract = cut_paper(rid)
        if rep is None:
            print(f"{rid}: no text"); continue
        modes[rep["mode"]] = modes.get(rep["mode"], 0) + 1
        print(f"{rid}: {rep['mode']:<28} kept {rep['chars_kept'] / max(rep['chars_total'], 1):.0%} of {rep['chars_total']:,} chars; abstract {'yes' if abstract else 'no'}; "
              + "; ".join(f"{k}: {s[:28]}" for k, s in rep["headings"][:9]))
    print(modes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
