#!/usr/bin/env python3
"""Deterministic checks for the design stage, listed as evidence beside the model's quotes so
that the coder sees every candidate sentence, whatever the model picked:

- the sentences of the paper's body that state a year other than a citation year (a year
  followed by ")" or ";", as in "(Noy and Zhang, 2023)" or "Smith et al. (2020)", is a citation);
- the sentences that mention preregistration (a registry, an analysis plan, AsPredicted, OSF …).

The body runs from the first recognised heading (the title block and the abstract before it
left out) to the references, which are left out; an appendix after them is kept
(scripts.extraction.sections.body_lines). Each sentence is returned once, with its page.

    python3 -m scripts.extraction.sentences RID        # print the detector hits for one paper (counts per detector)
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


SAMPLE = re.compile(r"\b[Nn]\s*=\s*\d|\d[\d,]*\s+(?:participants|subjects|workers|employees|students|respondents|consultants|developers|programmers|"
                    r"physicians|clinicians|nurses|teachers|agents|freelancers|teams|firms|companies|individuals|people|users)\b|\b(?:recruited|enrolled|sample of|final sample|analytic sample)\b", re.I)
DESIGN = re.compile(r"random(?:ly|ized|ised|i[sz]ation)\s+(?:assign|allocat)|\b(?:treatment|control)\s+(?:group|condition|arm)s?\b|difference[- ]in[- ]differences|\bstaggered\b|"
                    r"regression\s+discontinuity|instrument(?:al)?\s+variable|\b(?:within|between)[- ]subjects?\b|\bnatural experiment\b|\bquasi[- ]experiment", re.I)
INCENTIVE = re.compile(r"\b(?:bonus(?:es)?|paid|payment|incentiv\w*|compensat\w*|reward\w*|prize|performance pay|piece[- ]rate|course credit|graded)\b", re.I)
AI_TOOL = re.compile(r"ChatGPT|GPT-?[345](?:\.5|o|-turbo)?|Copilot|\bClaude\b|\bGemini\b|\bBard\b|\bLlama\b|\bCodex\b|Bing Chat|Midjourney|DALL[·-]?E|Stable Diffusion|"
                     r"large language model|\bLLMs?\b|\bcoding assistant\b|\bAI assistant\b", re.I)
NO_AI = re.compile(r"\bcontrol\s+(?:group|condition|arm)s?\b|without\s+(?:access to\s+)?(?:the\s+|an?\s+)?(?:AI|ChatGPT|tool|assistant|LLM)|\bno[- ]AI\b|\bplacebo\b|"
                   r"\bbaseline condition\b|business as usual|\bstatus quo\b", re.I)
VENDOR = re.compile(r"\bOpenAI\b|\bMicrosoft\b|\bGoogle\b|\bDeepMind\b|\bAnthropic\b|\bMeta\b|\bGitHub\b", re.I)
VENDOR_CONTEXT = re.compile(r"fund\w*|grant|acknowledg\w*|affiliat\w*|employ\w*|support\w* by|conflict", re.I)
MAX_PER_CHECK = 15                          # sentences per detector, in page order; the overflow count goes in the last item's note

# the detectors: (name, regex, fields the sentence bears on, note). The note names the KIND of sentence,
# never a reading of it, so nothing of the model and no value reaches a blind coder.
CHECKS = [("preregistration", PREREG, ["preregistered"], "mentions preregistration"),
          ("sample size", SAMPLE, ["sample_size", "screen_work_outcome"], "states a sample size"),
          ("design", DESIGN, ["research_design", "identification_strategy", "experimental_design", "screen_design"], "names the design"),
          ("incentives", INCENTIVE, ["incentivized"], "mentions pay or incentives"),
          ("AI tool", AI_TOOL, ["ai_model", "arm_description", "screen_ai_treatment"], "names an AI tool"),
          ("no-AI arm", NO_AI, ["is_baseline", "control_type"], "describes a condition without the AI"),
          ("vendor", VENDOR, ["vendor_affiliated"], "names an AI provider in a funding or affiliation line")]


def checks(rid, fields=None):
    """[(page, sentence, note, fields)]: the body sentences a detector hits, each once, bearing on the
    fields of the detector — years (the period fields) and the detectors in CHECKS. `fields` keeps only
    the detectors bearing on a shown field. At most MAX_PER_CHECK sentences per detector, in page order."""
    raw, _ = raw_pages(rid)
    if raw is None:
        return []
    pages = {}
    for page, line in body_lines(raw):
        pages.setdefault(page, []).append(line)
    pages = without_running_lines(pages)
    first = min(pages) if pages else None
    want = set(fields) if fields is not None else None
    on = lambda fs: want is None or bool(set(fs) & want)
    out, seen, count = [], set(), {}
    for page in sorted(pages):
        for s in split_sentences(page_text(pages[page])):
            if not MIN_LEN <= len(s) <= MAX_LEN:
                continue
            key = re.sub(r"\W+", "", s.lower())[:120]
            if key in seen:
                continue
            fs, notes = [], []
            years = years_in(s)
            if years and on(YEAR_FIELDS):
                fs += YEAR_FIELDS
                notes.append("states a year: " + ", ".join(years))
            for name, rx, cfs, note in CHECKS:
                if not on(cfs) or not rx.search(s):
                    continue
                if name == "vendor" and not (page == first or VENDOR_CONTEXT.search(s)):
                    continue
                count[name] = count.get(name, 0) + 1
                if count[name] > MAX_PER_CHECK:
                    continue
                fs += cfs
                notes.append(note)
            if fs:
                seen.add(key)
                out.append((page, s, "check: " + "; ".join(notes), sorted(set(fs))))
    over = {k: v - MAX_PER_CHECK for k, v in count.items() if v > MAX_PER_CHECK}
    if over and out:
        page, s, note, fs = out[-1]
        out[-1] = (page, s, note + "; " + ", ".join(f"{v} more sentences {k}" for k, v in sorted(over.items())), fs)
    return out


def design_checks(rid):
    """The design stage's detectors alone (years, preregistration), as before."""
    return checks(rid, YEAR_FIELDS + ["preregistered"])


def main() -> int:
    rid = sys.argv[1] if len(sys.argv) > 1 else None
    if not rid:
        print(__doc__)
        return 2
    rows = checks(rid)
    from collections import Counter
    c = Counter(n.strip().split(":")[0] if not n.startswith("states a year") else "states a year" for _, _, note, _ in rows for n in note[len("check: "):].split(";"))
    for page, s_, note, fields in rows:
        print(f"p. {page} [{note}] {s_[:160]}")
    print(f"{len(rows)} sentences; per detector: {dict(c)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
