# Task extraction & complexity classification

Per-paper workspaces that turn an AI-productivity study into task-level records:
the literal task participants performed, the measured results, and a
[`Classification_Rubric.md`](Classification_Rubric.md) score.

Current run: **17 papers → 24 tasks** (10 Complex, 14 Simple) + 4 papers with no
assigned task. See [`results/summary.md`](results/summary.md).

## Layout

```
initial_set/            the PDF corpus (single copy; workspaces symlink into it)
scripts/
  build_workspaces.py   create/refresh the workspaces
  aggregate.py          workspaces/*/tasks.json -> results/
  audit.py              consistency + quote-page verification
workspaces/<slug>/
  paper.pdf             symlink into initial_set/
  paper.txt             pypdf text, "=== PAGE n ===" markers (PDF-sequential)
  rubric.md             symlink to Classification_Rubric.md
  EXTRACT.md            brief for the extraction agent
  CLASSIFY.md           brief for the classification agent
  extraction.json/.md   task + results + four descriptive evidence fields
  tasks.json            the above plus dimension scores and Simple/Complex
  NOTES.md              only when the paper assigns no task
results/
  tasks.json            all 24 task records, flat
  summary.md            one row per task: 4 scores, yes_count, label
```

## The two-agent split

Scoring is deliberately blinded. The **extraction** agent reads the paper but not
the rubric, so it cannot shape evidence fields to flatter a score. The
**classification** agent reads only `extraction.md` and `rubric.md`, never the
paper. This implements the rubric's own requirement that dimensions be scored
"from the evidence in the task extraction — never from the paper's own framing."

Evidence fields are written descriptively: no Yes/No, and no complexity
vocabulary (simple, complex, hard, trivial). The classifier supplies all judgment.

## Running it

```sh
python3 scripts/build_workspaces.py            # all 17; --force to rebuild, --only <slug>
# then: one agent per workspace on EXTRACT.md, then one per workspace on CLASSIFY.md
python3 scripts/aggregate.py                   # re-run after any single re-extraction
python3 scripts/audit.py                       # verify before trusting results/
```

`audit.py` checks that every record's `yes_count` matches its Yes scores and that
`label` is Complex iff `yes_count >= 3`, then confirms each page-cited quote
appears on the page it cites. It normalizes the usual PDF text-layer damage
(ligatures encoded as `/C0`-style glyphs or dropped outright, sentences spanning
a page break). Expect ~97% automatic; the residue is table rows reconstructed
from column-interleaved text and one recruitment email that exists only as a
scanned image. Investigate any new miss before assuming it is an artifact.

## Known limitations

- **Instruments missing from sources.** Noy, Caplin, Dell'Acqua 2023
  (outside-frontier), Choi 2023 and Schwarcz keep their participant-facing task
  text in an online appendix not present in the PDF; Choi 2024's complaint prompt
  was withheld by the authors. Those tasks are scored from authors' descriptions
  rather than the instrument, and carry `medium` extraction confidence. Fetching
  the supplements is the highest-value improvement available.
- **Boundary cases.** Brynjolfsson, Cui (developers) and Otis observe work that
  was not assigned as a task; each was kept as a task record with the reasoning in
  `extraction_notes`, and each is cheap to flip to no-task if the opposite reading
  is wanted. Both Dillon papers, Daniotti and Cui & Yasseri were judged no-task.
- **Errors found in the papers themselves** are recorded in `extraction_notes`,
  not silently reconciled — e.g. Roldán-Monés states preparation time three
  incompatible ways, Dell'Acqua 2025's Table 1 sums to 791 against 776
  randomized, Chen & Chan report a coefficient as 4.14 in text and 3.916 in table.
- The rubric's header references a `scripts/task_classification.py` and a
  `/task-classification` skill. Neither exists; this workspace pipeline is the
  implementation.
