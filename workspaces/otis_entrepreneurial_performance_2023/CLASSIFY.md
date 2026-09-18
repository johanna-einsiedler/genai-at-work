# Classification brief — Otis et al. (2023), The Uneven Impact of Generative AI on Entrepreneurial Performance

Workspace: `otis_entrepreneurial_performance_2023`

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
  {
    "task_id": "...",
    "task_name": "...",
    "slug": "otis_entrepreneurial_performance_2023",
    "paper_short": "Otis et al. (2023), The Uneven Impact of Generative AI on Entrepreneurial Performance",
    "task_summary": "one or two sentences",
    "dimensions": {
      "knowledge_education":      {"score": "Yes", "reasoning": "...", "confidence": "high"},
      "goal_path_specification":  {"score": "No",  "reasoning": "...", "confidence": "high"},
      "interdependence":          {"score": "No",  "reasoning": "...", "confidence": "medium"},
      "resources_context":        {"score": "Yes", "reasoning": "...", "confidence": "high"}
    },
    "classification": {"yes_count": 2, "label": "Simple"},
    "scoring_notes": "close calls, and anything extraction.md left unresolved"
  }
]
```

`yes_count` must equal the number of `"Yes"` scores, and `label` must be `Complex` iff
`yes_count >= 3`. Check both before writing.

If `extraction.md` reports no tasks (a review, or observational work with no assigned
task), write `[]` and state the reason in a one-line `NOTES.md`.

Validate `tasks.json` parses (`python3 -m json.tool tasks.json`) before finishing.
