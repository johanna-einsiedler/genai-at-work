#!/usr/bin/env python3
"""Deterministic checks for the design stage, listed as evidence beside the model's quotes so
that the coder sees every candidate sentence, whatever the model picked:

- the sentences of the paper's body that state a year other than a citation year (a year
  followed by ")" or ";", as in "(Noy and Zhang, 2023)" or "Smith et al. (2020)", is a citation);
- the sentences that mention preregistration (a registry, an analysis plan, AsPredicted, OSF …).

The body runs from the first recognised heading (the title block and the abstract before it
left out) to the references, which are left out; an appendix after them is kept
(scripts.extraction.sections.body_lines). Each sentence is returned once, with its page.

    python3 -m scripts.extraction.sentences RID        # print both lists for one paper
"""

import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.fulltext_judge import raw_pages  # noqa: E402
from .sections import body_lines  # noqa: E402

YEAR = re.compile(r"(?<![\d.,])\b(19[5-9]\d|20[0-4]\d)\b(?![.,]?\d)")
CITATION_TAIL = re.compile(r"[a-z]?[\"”’]?\s*[);]")                     # what follows a citation year
PREREG = re.compile(r"pre-?\s?regist\w*|\bprereg\w*|pre-?\s?analysis\s+plan|\bAsPredicted\b|\bOSF\b|Open\s+Science\s+Framework"
                    r"|AEA\s+RCT|RCT\s+registry|registered\s+report|ClinicalTrials\.gov|\bEGAP\b|trial\s+registr\w*", re.I)
ABBREV = re.compile(r"(?:\b(?:e\.g|i\.e|et al|Fig|Figs|No|Nos|vs|cf|approx|Dr|Prof|Mr|Ms|Mrs|St|ca|resp|Ref|Refs|Sec|Ch|Vol|pp|p|Eq|Eqs"
                    r"|Tab|Col|Inc|Ltd|Jr|U\.S|U\.K)|\b[A-Z])\.$")
SENTENCE = re.compile(r"\S.*?[.!?]+[\"”’)\]]*(?=\s+[\"“(\[]?[A-Z0-9]|\s*$)", re.S)
MIN_LEN, MAX_LEN = 25, 600                  # characters: a fragment or a table block is no sentence
YEAR_FIELDS = ["period_start_year", "period_end_year"]
RUNNING_PAGES = 3                           # a line found on this many pages is a running header or footer
STAMP = re.compile(r"Downloaded from\b|This content downloaded|Terms (and Conditions|of Use)|\bJSTOR\b|Electronic copy available", re.I)


def without_running_lines(pages):
    """The pages' lines with the running headers and footers dropped: a line (normalised) that
    recurs on RUNNING_PAGES pages or more, and the download stamps of a publisher's PDF."""
    key = lambda l: re.sub(r"\d+", "#", re.sub(r"\s+", " ", l.strip().lower()))     # page numbers vary: 1 of 6, 2 of 6
    on = {}
    for page, lines in pages.items():
        for k in {key(l) for l in lines if len(l.strip()) >= 12}:
            on.setdefault(k, set()).add(page)
    running = {k for k, ps in on.items() if len(ps) >= RUNNING_PAGES}
    return {page: [l for l in lines if key(l) not in running and not STAMP.search(l)] for page, lines in pages.items()}


def split_sentences(text):
    """The sentences of a run of text: one ends at . ! or ? followed by a capital or a digit;
    an abbreviation (e.g., et al., Fig., an initial) ends none."""
    text = " ".join(text.split())
    out, buf, pos = [], "", 0
    for m in SENTENCE.finditer(text):
        buf = f"{buf} {m.group(0)}".strip()
        pos = m.end()
        if ABBREV.search(buf):
            continue
        out.append(buf)
        buf = ""
    tail = f"{buf} {text[pos:]}".strip()
    if tail:
        out.append(tail)
    return out


def page_text(lines):
    """A page's lines as one run of text, a word hyphenated at a line end joined."""
    text = "\n".join(lines)
    text = re.sub(r"-\n(?=[a-z])", "", text)
    return text.replace("\n", " ")


def years_in(s):
    """The years the sentence states, citation years left out."""
    return sorted({m.group(1) for m in YEAR.finditer(s) if not CITATION_TAIL.match(s, m.end())})


def design_checks(rid):
    """[(page, sentence, note, fields)] for the design stage: the sentences stating a year
    (bearing on the period fields) and the sentences mentioning preregistration."""
    raw, _ = raw_pages(rid)
    if raw is None:
        return []
    pages = {}
    for page, line in body_lines(raw):
        pages.setdefault(page, []).append(line)
    pages = without_running_lines(pages)
    out, seen = [], set()
    for page in sorted(pages):
        for s in split_sentences(page_text(pages[page])):
            if not MIN_LEN <= len(s) <= MAX_LEN:
                continue
            key = re.sub(r"\W+", "", s.lower())[:120]
            if key in seen:
                continue
            fields, notes = [], []
            years = years_in(s)
            if years:
                fields += YEAR_FIELDS
                notes.append("states a year: " + ", ".join(years))
            if PREREG.search(s):
                fields.append("preregistered")
                notes.append("mentions preregistration")
            if fields:
                seen.add(key)
                out.append((page, s, "check: " + "; ".join(notes), fields))
    return out


def main() -> int:
    rid = sys.argv[1] if len(sys.argv) > 1 else None
    if not rid:
        print(__doc__)
        return 2
    rows = design_checks(rid)
    for page, s, note, fields in rows:
        print(f"p. {page} [{note}] {s}")
    print(f"{len(rows)} sentences")
    return 0


if __name__ == "__main__":
    sys.exit(main())
