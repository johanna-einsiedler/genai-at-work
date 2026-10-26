#!/usr/bin/env python3
"""Create one extraction workspace per paper under workspaces/<slug>/.

Each workspace holds:
    paper.pdf       symlink into initial_set/ (PDFs are not copied)
    paper.txt       pypdf text, one "=== PAGE n ===" marker per page
    rubric.md       symlink to Classification_Rubric.md
    EXTRACT.md      brief for the extraction agent (sees the paper, not the rubric)
    CLASSIFY.md     brief for the classification agent (sees extraction.md + rubric only)

Page numbers in paper.txt are PDF-sequential so they match the Read tool's
`pages` argument and can be checked against the source.

Idempotent: a workspace whose paper.txt already exists is skipped unless --force.
"""

import argparse
import os
import sys
from pathlib import Path

from pypdf import PdfReader

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.paths import INITIAL_SET, LABELING_ARCHIVE, ROOT  # noqa: E402
PDF_DIR = INITIAL_SET
WS_DIR = LABELING_ARCHIVE / "workspaces"
RUBRIC = LABELING_ARCHIVE / "Classification_Rubric.md"

# slug -> (pdf stem, short human title)
PAPERS = {
    "boussioux_crowdless_future_2024": (
        "Boussioux_crowdless_future_creative_problem_solving_2024",
        "Boussioux et al. (2024), The Crowdless Future?",
    ),
    "brynjolfsson_genai_at_work_2025": (
        "Brynjolfsson_genAI_at_work_2025",
        "Brynjolfsson, Li & Raymond, Generative AI at Work",
    ),
    "caplin_who_benefits_2024": (
        "Caplin_who_benefits_from_AI_2024",
        "Caplin et al. (2024), The ABC's of Who Benefits from Working with AI",
    ),
    "chen_llm_creative_work_2024": (
        "Chen_LLM_creative_work_2024",
        "Chen & Chan (2024), Large Language Model in Creative Work",
    ),
    "choi_legal_analysis_2023": (
        "Choi_ai_assistance_legal_analysis_2023",
        "Choi & Schwarcz (2023), AI Assistance in Legal Analysis",
    ),
    "choi_lawyering_ai_2024": (
        "Choi_lawyering_AI_2024",
        "Choi, Monahan & Schwarcz (2024), Lawyering in the Age of AI",
    ),
    "cui_software_developers_2025": (
        "Cui_software_developers_2025",
        "Cui et al. (2025), Generative AI and High-Skilled Work: Software Developers",
    ),
    "cui_collective_intelligence_2024": (
        "Cui_AI_enhanced_collective_intelligence_2024",
        "Cui & Yasseri (2024), AI-enhanced Collective Intelligence",
    ),
    "daniotti_who_uses_ai_to_code_2025": (
        "Daniotti_who_is_using_ai_to_code_2025",
        "Daniotti et al. (2025), Who is using AI to code?",
    ),
    "dellacqua_jagged_frontier_2023": (
        "DellAcqua_jagged_frontier_2023",
        "Dell'Acqua et al. (2023), Navigating the Jagged Technological Frontier",
    ),
    "dellacqua_cybernetic_teammate_2025": (
        "DellAcqua_cybernetic_teammate_2025",
        "Dell'Acqua et al. (2025), The Cybernetic Teammate",
    ),
    "dillon_shifting_work_patterns_2025": (
        "Dillon_shifting_work_patterns_2025",
        "Dillon et al. (2025), Shifting Work Patterns with Generative AI",
    ),
    "dillon_early_impacts_m365_2025": (
        "Dillon_early_impacts_m365_copilot_2025",
        "Dillon et al. (2025), Early Impacts of M365 Copilot",
    ),
    "noy_writing_productivity_2023": (
        "Noy_writing_productivity_2023",
        "Noy & Zhang (2023), Experimental Evidence on the Productivity Effects of Generative AI",
    ),
    "otis_entrepreneurial_performance_2023": (
        "Otis_entrepreneurial_performance_2023",
        "Otis et al. (2023), The Uneven Impact of Generative AI on Entrepreneurial Performance",
    ),
    "roldanmones_genai_inequality_2024": (
        "RoldanMones_genAI_inequality_2024",
        "Roldán-Monés (2024), When GenAI Increases Inequality",
    ),
    "schwarcz_ai_powered_lawyering_2025": (
        "Schwarcz_AI_powered_lawyering_2025",
        "Schwarcz et al. (2025), AI-Powered Lawyering",
    ),
}


EXTRACT_TMPL = """# Extraction brief — {title}

Workspace: `{ws}`

You are extracting, from one research paper, a structured record of **the task
participants actually performed**, and **the results measured on it**. Someone else will
later score complexity from what you write. Write evidence, not judgement.

## Files

- `paper.txt` — full text, with `=== PAGE n ===` markers. Page numbers are
  **PDF-sequential** (page 1 = first page of the file), which is what the Read tool's
  `pages` argument uses. Never cite the printed journal page number.
- `paper.pdf` — the source. Use `Read` with `pages` when the text version fails you:
  regression tables, figures, and appendix instruments often extract as column soup.

Work from `paper.txt` first (grep it — do not read a 60-page paper linearly). The literal
task wording usually lives in an **appendix or an online supplement**, not the body; grep
for `Appendix`, `Instructions`, `Task`, `participants were asked`, `prompt`, `you will`.

## What counts as a task

One record per **distinct task** the study assigned. A paper may yield several: different
tasks in kind (a creative-ideation task and a business-analysis task), or separate
experiments/arms with materially different work. Do **not** split one task into records
per treatment arm, per occupation, or per outcome measure — those are results, not tasks.

If the paper assigns **no task to participants** — it is a review, a survey, or
observational/telemetry work on naturally occurring activity — emit `"tasks": []` and fill
`na_reason`. That is a correct answer. Do not invent a task to fill the schema.

## Quoting rule

Every `quote` field is **verbatim** text copied from the paper, with the PDF-sequential
`page` it appears on. If you cannot find verbatim text for a slot, write `null` for both.
Never paraphrase into a quote slot. Never guess a page.

## Output

Write two files in this workspace.

### `extraction.json`

```json
{{
  "slug": "{ws}",
  "paper": {{
    "short": "{title}",
    "authors": "...",
    "year": 2024,
    "venue_or_series": "...",
    "study_type": "RCT | field experiment | lab experiment | observational | review | other",
    "n_participants": null
  }},
  "na_reason": null,
  "tasks": [
    {{
      "task_id": "{ws}__short_slug",
      "task_name": "short human name",
      "task_literal": {{
        "verbatim_instructions": [
          {{"quote": "exact text given to participants", "page": 17}}
        ],
        "description": "plain prose: what a participant actually did, start to finish",
        "who": "who performed it — occupation, seniority, recruitment channel",
        "n": null,
        "time_allotted": "as stated, or null",
        "deliverable": "what they had to hand in",
        "graded_how": "who/what evaluated it and against what standard",
        "setting": "lab | online panel | on the job | classroom | other"
      }},
      "results": [
        {{
          "outcome": "what was measured",
          "metric": "units / scale",
          "comparison": "treatment vs control, or subgroup contrast",
          "effect": "the number as reported",
          "se_or_ci": null,
          "p_value": null,
          "n": null,
          "is_headline": true,
          "quote": "verbatim sentence or table cell reporting it",
          "page": 5
        }}
      ],
      "evidence_fields": {{
        "knowledge_education": "...",
        "goal_path_specification": "...",
        "interdependence": "...",
        "resources_context": "..."
      }},
      "extraction_confidence": "high | medium | low",
      "extraction_notes": "anything ambiguous, missing, or inferred"
    }}
  ]
}}
```

**`results`**: capture every reported effect for that task. Headline effects at minimum,
and heterogeneity splits where reported (by baseline skill, ability, tenure, subgroup) —
those splits are the substantive point of most of these papers, so do not drop them. Set
`is_headline` accordingly.

**`evidence_fields`**: four short paragraphs, each describing what the task *demanded*.
These are the only input to the later scoring step, so they must stand alone — assume the
reader has never seen the paper.

- `knowledge_education` — what a person had to already know to do this at all. Name the
  domain and the level concretely. Record any scaffolding provided (worked examples,
  cheat-sheets, templates, reference materials) and state what a participant still had to
  bring after that scaffolding.
- `goal_path_specification` — how a solver would work out **how to proceed**. Was the route
  obvious or spelled out, or did they have to discover it? Was there one right answer or
  many valid approaches? Could someone commit to a wrong route and fail? Describe the
  stated objective and the done-state.
- `interdependence` — the internal structure of the work. Were there parts of genuinely
  different kinds, or one repeated homogeneous unit (chat after chat, paragraph after
  paragraph)? What feedback did a participant get *while working* — a counterpart who
  corrects them, a test they can rerun, visible intermediate output — and how fast? Would
  an early mistake surface during the work or only at the end?
- `resources_context` — what a participant had to have or find beyond the instructions in
  front of them: documents to search, a codebase, data sources, specialist tools, the
  internet, firm-specific or study-specific knowledge they brought with them. State what
  was handed to them versus what they had to supply. Do **not** count the AI tool being
  studied — that is the treatment, not a resource.

Write these **descriptively**. Do not score anything. Do not use the words simple,
complex, easy, hard, difficult, sophisticated, or trivial. Do not repeat the authors'
characterisation of how demanding the task was — describe what the work required, from the
methods and the instrument, and let the evidence speak.

### `extraction.md`

The same content rendered for a human: paper header, then per task a section with the
verbatim instructions (quoted, page-cited), the description block, a results table, and
the four evidence fields as prose under their own headings. This file is what the
classification agent reads, so it must be complete on its own — every fact needed to score
the four dimensions has to be in it, not only in the JSON.

Validate `extraction.json` parses (`python3 -m json.tool extraction.json`) before finishing.
"""


CLASSIFY_TMPL = """# Classification brief — {title}

Workspace: `{ws}`

Score each task in this workspace against the rubric.

## Files you may read

- `extraction.md` — the task extraction.
- `rubric.md` — the classification rubric.

**Do not open `paper.pdf`, `paper.txt`, or `extraction.json`.** This is not a convenience
restriction. The rubric requires that dimensions be scored *"from the evidence in the task
extraction — never from the paper's own framing of the task"*, and the separation is
enforced by keeping the paper out of your context. If `extraction.md` is missing something
you need, say so in `scoring_notes` and score `low` confidence — do not go and look it up.

## Procedure

Read `rubric.md` in full first. For each task in `extraction.md`, score all four dimensions
Yes or No, then apply the aggregation: **Complex if Yes on at least three of four,
otherwise Simple**.

Each dimension is scored from its named evidence field. Justify each score in a short
paragraph that quotes or points to the specific evidence in `extraction.md` you scored
from. If the evidence is genuinely insufficient for a dimension, pick the better-supported
side, say why it was close, and lower `confidence`.

Four traps the rubric calls out explicitly. Read them again before you score:

- **D2** — a clean outcome metric does not make a task closed. What matters is whether the
  route is easy to infer, not whether the result is measurable. Subjective or holistic
  grading is evidence of openness but is not sufficient on its own.
- **D3** — trivial decomposition is not interdependence. "A before B" holds almost
  everywhere. Score Yes only when the parts are of genuinely different kinds *and* an early
  error is hard to spot and costly to undo.
- **D3** — easy, timely correction defeats coupling. Fast reliable feedback (a counterpart
  who redirects you, a rerunnable test, visible intermediate results) scores No. Slow,
  noisy, confounded feedback does not count as correction.
- **D3** — do not score from the grading structure. A conjunctive grade or a single holistic
  score is a measurement property, not task structure.

And for D4: the AI tool under study is the treatment, never a resource.

## Output — `tasks.json`

Copy each task record from `extraction.md` forward and add the scoring. One array,
one element per task:

```json
[
  {{
    "task_id": "...",
    "task_name": "...",
    "slug": "{ws}",
    "paper_short": "{title}",
    "task_summary": "one or two sentences",
    "dimensions": {{
      "knowledge_education":      {{"score": "Yes", "reasoning": "...", "confidence": "high"}},
      "goal_path_specification":  {{"score": "No",  "reasoning": "...", "confidence": "high"}},
      "interdependence":          {{"score": "No",  "reasoning": "...", "confidence": "medium"}},
      "resources_context":        {{"score": "Yes", "reasoning": "...", "confidence": "high"}}
    }},
    "classification": {{"yes_count": 2, "label": "Simple"}},
    "scoring_notes": "close calls, and anything extraction.md left unresolved"
  }}
]
```

`yes_count` must equal the number of `"Yes"` scores, and `label` must be `Complex` iff
`yes_count >= 3`. Check both before writing.

If `extraction.md` reports no tasks (a review, or observational work with no assigned
task), write `[]` and state the reason in a one-line `NOTES.md`.

Validate `tasks.json` parses (`python3 -m json.tool tasks.json`) before finishing.
"""


def page_text(reader: PdfReader) -> str:
    out = []
    for i, page in enumerate(reader.pages, start=1):
        out.append(f"\n=== PAGE {i} ===\n")
        out.append(page.extract_text() or "")
    return "".join(out)


def relink(link: Path, target: Path) -> None:
    if link.is_symlink() or link.exists():
        link.unlink()
    link.symlink_to(target)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="rebuild workspaces that already have paper.txt")
    ap.add_argument("--only", nargs="*", help="restrict to these slugs")
    args = ap.parse_args()

    slugs = args.only or list(PAPERS)
    unknown = [s for s in slugs if s not in PAPERS]
    if unknown:
        print(f"unknown slugs: {unknown}", file=sys.stderr)
        return 1

    WS_DIR.mkdir(exist_ok=True)
    built = skipped = 0

    for slug in slugs:
        stem, title = PAPERS[slug]
        pdf = PDF_DIR / f"{stem}.pdf"
        if not pdf.exists():
            print(f"MISSING PDF  {pdf}", file=sys.stderr)
            return 1

        ws = WS_DIR / slug
        ws.mkdir(exist_ok=True)

        relink(ws / "paper.pdf", Path(os.path.relpath(INITIAL_SET / pdf.name, ws)))
        relink(ws / "rubric.md", Path("../..") / RUBRIC.name)

        txt = ws / "paper.txt"
        if txt.exists() and not args.force:
            skipped += 1
            status = "skip"
        else:
            reader = PdfReader(pdf)
            txt.write_text(page_text(reader), encoding="utf-8")
            built += 1
            status = f"{len(reader.pages)}p"

        (ws / "EXTRACT.md").write_text(EXTRACT_TMPL.format(ws=slug, title=title), encoding="utf-8")
        (ws / "CLASSIFY.md").write_text(CLASSIFY_TMPL.format(ws=slug, title=title), encoding="utf-8")

        print(f"{status:>6}  {slug}")

    print(f"\n{built} built, {skipped} skipped, {len(slugs)} workspaces under {WS_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
