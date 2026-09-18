# Extraction brief — Otis et al. (2023), The Uneven Impact of Generative AI on Entrepreneurial Performance

Workspace: `otis_entrepreneurial_performance_2023`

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
{
  "slug": "otis_entrepreneurial_performance_2023",
  "paper": {
    "short": "Otis et al. (2023), The Uneven Impact of Generative AI on Entrepreneurial Performance",
    "authors": "...",
    "year": 2024,
    "venue_or_series": "...",
    "study_type": "RCT | field experiment | lab experiment | observational | review | other",
    "n_participants": null
  },
  "na_reason": null,
  "tasks": [
    {
      "task_id": "otis_entrepreneurial_performance_2023__short_slug",
      "task_name": "short human name",
      "task_literal": {
        "verbatim_instructions": [
          {"quote": "exact text given to participants", "page": 17}
        ],
        "description": "plain prose: what a participant actually did, start to finish",
        "who": "who performed it — occupation, seniority, recruitment channel",
        "n": null,
        "time_allotted": "as stated, or null",
        "deliverable": "what they had to hand in",
        "graded_how": "who/what evaluated it and against what standard",
        "setting": "lab | online panel | on the job | classroom | other"
      },
      "results": [
        {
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
        }
      ],
      "evidence_fields": {
        "knowledge_education": "...",
        "goal_path_specification": "...",
        "interdependence": "...",
        "resources_context": "..."
      },
      "extraction_confidence": "high | medium | low",
      "extraction_notes": "anything ambiguous, missing, or inferred"
    }
  ]
}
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
