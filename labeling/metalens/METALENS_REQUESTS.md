# Metalens changes the validation presets need (18 Nov 2026)

§1–§4 were implemented in PR #64 (stage-sections-stacked) and §5 in PR #65 (`row-click-opens-passage`), both merged 18 Nov 2026; §7 and §8 are implemented in PR #66 (`stacked-inline-headings`, opened 18 Nov 2026, not yet merged — after the merge the judgment preset gets the `inline` groups of §7); §6 is open (the user's second look, 18 Nov 2026). The three presets are becoming a Metalens workflow (one workflow dataset per study, coders added by email instead of one dataset per coder): PR #67 brings coders, PR #68 (stacked on it) bundles the presets, declares the `genai-work` workflow and adds a seeder mode (19 Nov 2026, both open). Later on 19 Nov 2026 (Plan R, PRs #70–#77 merged or open, #78 `retire-presets`): the three presets became review TEMPLATES over the one extraction record (`paperlens/templates/genai-work-{judgment,check,routed}.json`; per-unit questions answered into the coder's coding), `genai-work` v4 runs them as three review tasks of one PROJECT, and the three validation presets are retired from the bundle (#78). The seeder seeds the project from `papers: {extraction: …}` and sets a task's coders from `tasks` (the manifest here: `review_judgment` → 1 coder for the solo pilot). v4 went live on metalens.tech on 19 Nov 2026 (PR #79). §9–§11: PR #80 `pilot-fixes` (opened 19 Nov evening, Metalens session) — in local mode the local owner is every project's one person (a task's gate assigns to them; their verdicts and answers are a coding; an owner who is one of the people gets their own share of a task's queue), the seeder takes `--local`/`local: true`, starts no run when every paper is already there and waits 90 s for an upload the proxy gave up on; the judgment outcomes are headed `{outcome_id} · {outcome_name}` and a template title may not name a blind field. The live statement timeout is the database's, not the app's: the error's context (an index tuple of `paper`, whose doi is unique) says the insert waited on another transaction holding the same DOI — most likely the earlier attempt still importing after the proxy returned 502; check `pg_stat_activity` and `SHOW statement_timeout` on the live database.

Rendering changes in the stages layout (`42_labelling_software`, branch `stages-split` or its successor). Each is a new,
optional preset key; a preset without it renders as today. Line numbers refer to `paperlens/preset_spec.py` and
`paperlens/static/workspace.js` at `3c7069d`. The three presets that will use them: `labeling/metalens_preset/
genai-work-{judgment,extraction-check,routed}.json` in `49_AI_review` (`scripts/extraction/validation_presets.py`).

## 1. A stage without the evidence pane — `evidence: "none"` on a stage

Requested earlier; the user's wording today: "remove the panel on top with evidence for A study design only".

- Spec: a stage key `evidence` with the values `"items"` (default) and `"none"`; add it to the stage keys in
  `_ALLOWED_KEYS` (preset_spec.py:82) and accept it in `_validate_stages_review` (:1973–2163).
- UI: in `renderStagesPanel` (workspace.js:2591–2653), when the current stage has `evidence: "none"`: do not render the
  EVIDENCE heading, the item list, the "No item bears on this stage's fields" line (:2626) nor the "other evidence" fold
  (:2627–2632); paint no `.ctx` highlights (pdfview.js:92–97). Keep "Your marks" (the coder's own highlights) and the
  marks tool, and keep the page tags of paper-table rows.
- Preset use: the judgment preset's stage `design` gets `"evidence": "none"`.

## 2. Sub-panels inside a stage — `sections` on a stage

The user: "make the design panel a bit more visually nicer separated, i.e. vertically stacked subpanels".

- Spec: a stage key `sections: [{"label": str, "help"?: str, "fields": [names]}]`; every name must be a paper field or
  entry field the stage lists; a field listed in no section renders after the sections as today. Validate the names as
  the stage's fields are validated (:2030–2067).
- UI: `stageCellsBlock` (:2371–2410) renders one bordered block per section, stacked vertically, with the label as a
  small heading, the optional help as a muted line, then the section's fields in the usual label-plus-control layout
  (the `inline` pairs still apply inside a section). Suggested styling: the same border and radius as the stage help
  box, 12px padding, 10px gap between blocks.
- Preset use (judgment, stage `design`): sections "Screening" (`screen_ai_treatment`, `screen_work_outcome`,
  `screen_design`), "Design" (`scale`, `research_design`, `identification_strategy`, `experimental_design`,
  `unit_of_analysis`, `data_source`), "Period and sample" (`period_start_year`, `period_start_month`, `period_end_year`,
  `period_end_month`, `sample_size`), "Setting" (`preregistered`, `incentivized`, `vendor_affiliated`), "Topic"
  (`focus_topic`, `focus_topic_secondary`, `focus_dimension`), "Notes" (`notes`).

## 3. A paper table rendered as stacked blocks — `display: "stacked"` on a table field

The user: "for units don't render as table: have p1 Taskname, below the task's one sentence, below then the fields to
select; and the same for the others".

- Spec: on a `table` field, an optional `display` key with the values `"table"` (default) and `"stacked"`, and an
  optional `lead` key naming the column shown as the block's head (default: the first column). Column keys at
  preset_spec.py:75 stay as they are.
- UI: in the paper-table renderer (grammar.js:283–313, wired at workspace.js:766–781 and :2140–2144), a stacked table
  renders one block per row: line 1 the row's page tag (the existing `paper_metadata.<table>[k]` evidence lookup,
  workspace.js:2492–2498) followed by the first line of the lead column; then the rest of the lead column's text as a
  paragraph (a `text` column keeps its line breaks); then the other columns as label-plus-control pairs on their own
  lines (enum columns as the usual select, booleans as the usual checkbox, strings and texts as editable spans). "＋ row"
  stays under the list and adds an empty block; "✕" sits at the block's top right. Edits write the same cells as the
  table does, so exports do not change.
- Preset use (judgment, stage `units`): `j_tasks` (lead `task`), `j_arms` (lead `arm`), `j_outcomes` (lead `outcome`),
  `j_subgroups`, `j_horizons`, and on stage `headline` `j_headlines` (lead `sentence`), all `display: "stacked"`. The
  check and routed presets keep their tables.

## 4. PDF text search (requested earlier)

A search box in the PDF pane (`pdfview.js`, toolbar near zoom at ~:99–125) on the existing `/text` (app.py:664–681) or
`/locate` (app.py:533–576) endpoints: matches as a page list, a click scrolls to the page and paints a temporary
highlight from the located box, Enter / Shift+Enter cycle the matches.

## Acceptance, from the `49_AI_review` side

`python3 -m scripts.extraction.validation_presets --preset` validates the presets with the new keys (0 errors); on the
local engine the judgment preset shows: stage A without the evidence pane and with the six sub-panels; stage B with
every unit as a block (page tag and name, the sentence, the controls); stage C with each sentence as a block. The
presets omit the new keys until the validator accepts them (an unknown key is an error, preset_spec.py:392–395).

## 5. The unit's text opens its passage — a click on a stacked block's head, not only on its page tag

The user: "if I click on a subgroup, task or so we show highlights in the paper". Checked on the local engine (18 Nov,
Noy & Zhang, stage B): every one of the 26 page tags (`.rv-rowcite > *`) lights its rectangles on click (2–5 each); a
click on the block's head line (`.rv-stacklead`) or on its text does nothing. The tag is a 28-px badge; the coder clicks
the name.

- UI (grammar.js `renderStackedTable`, ~:328–360, and the row-citation wiring in workspace.js ~:2492–2498): a click on
  `.rv-stacklead` outside an editable control behaves as a click on the row's citation slot — scroll the PDF pane to the
  page and flash the row's rectangles (`flashRects`). The same for a typed table's row text (the `tr`), so the check and
  routed presets get it too. Keep the tag as it is; give it `cursor: pointer` and a `title` ("open the passage, p. N").
- Nothing changes in the import files: the rows already carry their evidence (`paper_metadata.<table>[k]` rows with
  snippet and page; 97% of the judgment rows over the 23 round-1 papers).
- Not a Metalens matter: a PDF without a text layer never highlights (two of the 116 papers, 499475fb7ae5 among the
  three trial papers). See §6.

## 6. Optional — OCR at ingest when a page has no text layer

`/api/ingest-pdf` could run OCR (tesseract via ocrmypdf or PyMuPDF's OCR) on pages whose text layer is empty, so
`/locate` finds quotes in scanned PDFs; the located quotes then highlight as on any other paper. Low priority: two
papers of 116, neither in round 1. Related: `/api/ingest-pdf` of 499475fb7ae5 (19 page images, no text layer) took the live
server about 27 minutes per dataset on 18 Nov 2026 (20:26→20:53→21:19 for three accounts), against 2–3 minutes for a
text-layer PDF of 41 pages; the ingest timed out at the client's 600 s and had to be re-run with a longer timeout.

## 7. A stacked block's short controls side by side — `inline` on a table field

The user (third look, 18 Nov 2026): "what do I need to do to have category, verdict and note horizontally next to each
other?" Nothing in a preset can do it today: a stacked block draws every non-lead column as its own label-and-control
line (grammar.js `renderStackedTable` ~:333–357 hands the other columns to `renderFields`, and grammar.css:446 forces
`.rv-stackrest .rv-obj` to one column). The stage-level `inline` key (preset_spec.py:2308, workspace.js `inlineRows`
~:3794) groups paper or entry fields, not a table's columns.

- Spec: on a `table` field with `display: "stacked"`, an optional `inline: [[column names…], …]` — groups of two or
  more of the table's columns drawn on one line inside every block, validated like the stage key (each name a column of
  the table; preset_spec.py:574–584 beside `display` and `lead`; add `inline` to the field keys at :78).
- UI: after the block's `renderFields`, apply `inlineRows` to the block with the table's groups (the same `.rv-inline`
  flex wrapper, grammar.css:30–31; the rows keep their paths, so edits and exports do not change). The note column
  should take the remaining width (`flex: 2 1 0` for a `text` or `string` column, or let the last member grow).
- Preset use (judgment): `j_tasks`, `j_arms`, `j_outcomes` with `inline: [["category", "verdict", "note"]]`;
  `j_subgroups`, `j_horizons` with `[["verdict", "note"]]`; `j_headlines` (v4: sentence, then task, arms, outcome,
  sample, horizon, verdict, note) with `[["task", "arms", "outcome"], ["subgroup", "horizon"], ["verdict", "note"]]`.
  The presets omit the key until the validator accepts it (an unknown key is an error).
- A one-line alternative without a preset key: grammar.css:446 → `grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr))`
  so short controls flow side by side at the pane's width and wrap when it is narrow; the `text` columns would need
  `grid-column: 1 / -1` to keep their own line.

## 8. Bigger headings for the paper tables on a stage ("Tasks", "Arms", "Subgroups" …)

The user (18 Nov 2026, evening): "can we make the headlines e.g. subgroups bigger?" A Metalens matter: the heading of a
paper table in the stage pane is the field's label row, `.rv-row.rv-row-block > .rv-key` (grammar.css:9–11 and :24), drawn
like every other field key — 600 weight in the muted colour at the pane's base size; the group line above it ("STUDY",
`.evi-sub`, :404) and a section's heading (`.stg-section-h`, :431) are smaller still (10.5px uppercase). Nothing in a preset
changes a label's size, so wrapping each table in a `section` would not help.

- CSS, no preset key needed: in the stage pane, a table field's label row reads as a heading —
  `.stg-cells .rv-row-block > .rv-key { font-size: 15px; font-weight: 700; color: var(--text); margin-top: 14px; }`
  (the first one without the top margin: `.stg-cells .rv-obj > .rv-row-block:first-child > .rv-key { margin-top: 0 }`);
  keep the ⓘ at its 10px (`.rv-help`, :13). A stacked table (`display: "stacked"`) and a typed table get the same.
- If a key is wanted instead: `heading: true` on a table field (preset_spec.py:78 beside `display` and `lead`), the renderer
  adding a class `rv-key-heading` to that label row; the presets would set it on `j_tasks`, `j_arms`, `j_outcomes`,
  `j_subgroups`, `j_horizons`, `j_headlines`, `x_cells` and `r_flags`.

## 9. The pilot on genai-work v4 (19 Nov 2026): what the local engine cannot do

The review project's side is done: `metalens.py --import --assisted-split` writes the extraction record with the contract's review
fields (`validation_imports.pilot_fields`: task_description, treatment, composite_of, claims, exhibits, exhibit_cells, flags,
routed, route_reasons, triage_score), the project's preset copy is Metalens's bundled v20 (`metalens.py --preset` copies it from
`METALENS_SRC`), and `labeling/metalens/seed/seed_workflow.json` holds the pilot (0d428ee367ef, 0e925a5517f8 and the routed
2859377fc5f7). On a local engine from the stack's tip (38f702c) the three papers went in, the record checks ran (99 findings), the
judgment task counts 3 papers, the check task 3 drawn exhibits, the routed task 1 paper, and the three templates render from the
record. Two things stood in the way of running the loop as written:

- `scripts/seed_accounts.py` in project mode registers the owner and adds people by email; a local engine has no accounts
  (`/api/auth/register` → 404 "Accounts do not exist in local mode"), so the pilot was seeded by hand with the `X-Session-Id`
  header (`POST /api/projects`, `…/group/link`, `PATCH …/tasks/review_judgment`, the run, `/api/ingest-pdf` with run and step,
  `…/complete`). A `--local` path in the seeder (no register, no people, the local user as the owner) would let the loop run locally.
- A review task with `coders: N` waits for people even when the owner is the only person; in local mode nobody can be added, so
  every gate reads "waits for 1 coders" and no task can be coded locally. Letting the owner count as a coder (`coders: ["owner"]`,
  or the local user automatically in the pool) would make a local pilot codeable end to end.
- metalens.tech and beta run genai-work v3 without `/api/projects` (19 Nov 2026): the live pilot waits for the deploy of PRs #74–#78.

## 10. A block head that prints a blinded field — the judgment template's outcomes (the user's first look at v4, 19 Nov 2026)

In the judgment template's Units stage every outcome block is headed "O3 · Output quality": the block has no `title` of its own, so
it inherits the preset child's `"{outcome_id} · {outcome_finding}"` (genai-work-extraction.json, entries.children[outcomes].title)
— and `outcome_finding` is the model's category, which the template lists under `blind.fields` and asks the coder to give. The
tasks ("{task_id} · {task_name}") and arms ("{arm_id} · {arm_label}") heads are names, not categories, and are fine.

- Template: `"title": "{outcome_id} · {outcome_name}"` on the outcomes block of `paperlens/templates/genai-work-judgment.json`.
- Engine (so it cannot recur): `templates.py` should refuse, or render blank, a title placeholder that names a field in `blind.fields`
  — whether the title is the block's own or inherited from the preset.
- Nothing changes in the import files; the record keeps `outcome_finding` (the dashboard's release and the agreement report read it).

The import now carries only the abstract sentences an estimate was assigned to (the user, 19 Nov 2026): the Headline stage of the
three pilot papers shows 4, 5 and 2 sentences instead of 12, 11 and 8.

## 11. A live ingest that dies on the database's statement timeout (19 Nov 2026, the pilot on v4)

The pilot's third paper, 0e925a5517f8 (13 pages, a 210 KB import file with 383 evidence rows, 80 result rows and 33 exhibit cells),
failed three times on metalens.tech with `502 {"detail": "Import failed: canceling statement due to statement timeout\nCONTEXT:
while inserting index tuple (56,10) in relation \"paper\""}`, while the 44- and 48-page papers of the same size class went in
(415 and 248 quotes located). The import file validates (two pre-existing uncited study values) and ingests on a local engine in
seconds. So the live database's statement timeout cuts an insert into `paper` — an index on that table that has grown, or a lock
held by another statement — not the file. The pilot runs with two papers (the user's call); the seeder's manifest keeps the id in
`only_full`. Worth a look at the `paper` table's indexes and the statement timeout on the live server. A related nuisance: a
seeder re-run after a failed upload starts a NEW run when the previous one is done, and an empty run then becomes "the latest" on
the project page and in `/api/projects/{id}/tasks` — the earlier run's assignments disappear from the card until that run is
cancelled or a fresh run is started over what the dataset holds.

## 12. The chain inside Metalens — status (20 Nov 2026, the Metalens session)

Plan S is complete on the Metalens side: PRs #81–#93 against main (each branch carries the earlier ones; merge in any order).
The four passes, the matchers, the record assembly, the checks, the headline rule, the claims and headline-plan passes, the
routing and the bundled workflow `genai-work-chain` (version 1) run the project's prompts and code verbatim; on `0e925a5517f8`
the chain seeded from this project's files reproduces `labeling/metalens/import_pilot/0e925a5517f8.json` field for field through
the API (flags, routing and triage included). What the cut-over (P7) needs from here:

- Seeding: `scripts/seed_genai_chain.py --project <this repo> --rid … [--ids FILE] [--url …] [--stale-plans] [--dry]` in Metalens
  stages the PDF first (`labeling/metalens/import_pilot/<rid>.pdf`, the text of `data/pdfs/txt/`, the identity from the import
  file or the pool), then supplies r2/r3 and the six primaries; `scripts/compare_chain.py --project … --dataset ID` writes the parity report.
- Stale files on this side, found while testing: `0281d68636ec` — `design.json` says `soc_major_group = not_applicable`, its
  `record.json` (rescored 18 Nov 00:41) says `11` (the design file changed after the rescoring); the plan files
  `labeling/headline_plan/trial_<rid>.json` of papers re-extracted since 17 Nov carry another record's estimand ids (the seeder sends
  them only with `--stale-plans`); the plan cache `labeling/llm/trial_plan_*` predates the current `trial_plan.py` (its keys no
  longer match the requests the current code renders).
- A live run with real passes needs a Gemini key on the run (own-key runs) and about 15 calls per paper (2+2+2+3+2+4) before the
  estimands matcher's occasional pairing call.

## 12. Two codes the user added, and AI-alone arms out of the analysis (20 Nov 2026)

The review project amended its taxonomy (batch `user-2026-11-20` in `labeling/taxonomy/amendments.jsonl`, the free terms in
`labeling/taxonomy/mapping.csv`, taxonomy schema 9c7787dd92):

- `research_design` gains **`quasi_experiment`** ("Quasi-experiment": the researchers assign the AI condition without randomisation,
  to intact groups — classes, cohorts, teams, sites — or to periods, the same people first without and then with the AI in a fixed
  order; not an external event and not self-chosen use). Eight of the nine papers coded `other` fold into it.
- `sample_population_type` gains **`ai_alone`** ("AI alone, no human participants": no person did the work, the AI's own output was
  scored; every arm whose `control_type` is `ai_alone` takes it). The free terms "AI model", "AI models", "AI system", "LLM output",
  "AI personas", "Synthetic AI agents" and "no human subjects" fold into it.
- The user's rule: the analysis compares people working with the AI against people working without it, so **every contrast with
  an AI-alone arm on either side is left out** — of the headline rule (a unit with such an arm gets no headline and is listed
  under `ai_alone_units` in headlines.json), of the dashboard and of the pooled estimates. Over the 120 records: 22 units in 11 papers.

What the Metalens side needs, so the contract and the chain agree with the project:

- The bundled `genai-work-extraction.json`: the two options (before `other`) on `research_design` and on the arms'
  `sample_population_type` — a new contract version (v21). The judgment template takes `research_design` with `options_from`, so it
  follows by itself.
- The chain (`paperlens/chains/genai_work/`): its `taxonomy.json` with the two options, so the design and estimands prompts offer
  them (a new prompt hash for the next run); the term mapping applied where an `other` term is read; and in its `headlines.py` the
  same rule as `scripts/extraction/headlines.py` here — an arm is AI-alone when `control_type` is `ai_alone` or the participant type
  is `ai_alone` (the code or a mapped term), and a unit with such an arm on either side gets no headline.
- Until then the project's import files carry `quasi_experiment` and `ai_alone` as values of the open fields (allow_other accepts
  them), so nothing fails; the labels just read as codes.

## 13. Supplying a paper's outputs into a chain run hangs, and the run's view with it (21 Nov 2026, project b156e4cd)

The user uploaded the five coder papers with "Upload papers with results" (bundles from `seed_genai_chain.py --write-bundles`,
`labeling/metalens/import_chain/`) into project `b156e4cd-c3d6-48f5-979a-81c8ad0a1e0e`, run `b24efac5-b561-4566-874f-f38fad6bc3c2`
(started 20 Nov 04:52 UTC). All five PDFs are staged (`GET /api/workflow-runs/{run}/papers`: status `ready`). The first three in
the page's order (12a1cd676850, 2e9dc89ab492, 38096ac1ca7b) have all six pass outputs supplied; the page stopped at the fourth,
529b03f6941d, and nothing of it or of 86a666357ac1 was supplied. On 21 Nov the run sat at "waiting for uploads" (exhibits 3/5).
Resuming with the page's own requests from a script (`POST …/papers` with `dispatch=false`, then `POST …/passes/{step}/{sha}`,
runs first, then the primary outputs) hung on 529b03f6941d's supplies; since then `GET /api/workflow-runs/b24efac5…` times out
(> 45 s) while every other call answers (sign-in, the project, its tasks, the run list, the run's paper list, another run's view).

- 529b03f6941d is the only one of the five whose bundle carries a non-empty `headline_plan` (44 KB; the others' are empty
  because their plans were stale); its PDF is 3.1 MB for 10 pages. Its largest output is 44 KB, so size alone is unlikely.
- Asked: what holds the run (a lock from the hung supply request, as in §11?), and a way to resume a run that waits for uploads
  from the page — "Upload papers with results" always starts a new run, which would leave this one waiting.
- The project is read only from here until the run answers again; nothing was deleted or cancelled.

## 14. The task labels of 26 Nov 2026 and the task type — contract v21 (27 Nov 2026)

The team replaced the 18 task labels with 12 and put a task type before the label (`team_notes/task_labels.md`). The
extraction pipeline carries them (`scripts/extraction/taxonomy.py`: `TASK_LABELS`, `ENTRY_TYPES`); all 237 entries of the 122
extracted papers were relabelled on 27 Nov 2026 (gemini-4-neon) and the records annotated. The contract on the Metalens side
still has the old 18 labels and no type.

- **Contract v21:** `labeling/metalens_preset/genai-work-extraction.v21.proposed.json` is v20 with three task fields changed,
  validated by `paperlens.preset_spec` (0 errors; schema `genai-work-extraction@49370b9c`): `entry_type` (enum, nine codes:
  `single_task`, `bundle`, `general_work`, then six kinds of entry that are no task), `task_label` (the 12 codes, `other` through
  `allow_other`; a label only for a single task), `task_label_components` (multi, the labels of a bundle's or general work's
  parts, the largest first, at most three). Stages that listed `task_label` list the three together. Asked: bundle it as
  `paperlens/presets/genai-work-extraction.json` v21, so that `metalens.py --preset` copies it here.
- **The chain** (`paperlens/chains/genai_work/`): its `taxonomy.json` with the new options; the task-label step as
  `scripts/extraction/task_label.py` (prompt 943335941d: the type first, then one label or the parts; two runs, a third on
  disagreement). The old codes map to the new ones in `taxonomy.RETIRED` (the entries of a mixed-work label are decided again).
- **Datasets:** a coder dataset on v20 keeps the old labels; a new schema means new datasets for the next validation round.
- The project's own presets built from the taxonomy (the evidence, labels and values variants, and the judgment preset v5 with a
  task-type column) carry the new fields already.

## 15. A passage behind every "mapped to" in the check template (the user, 30 Nov 2026)

In the check template each cited cell is "mapped to" a task, a pair of arms, a timing, an outcome and a subgroup, shown as
chips over the table and under each column. The user wants every one of them to open its own passage: the sentence that
says the column is for users without an affiliation, not only the row the number was copied from.

What the pipeline holds today, per unit, from the estimand pass (`labeling/split/<rid>/estimands.json`):

| mapped to | its own sentence today | from prompt f4f0947559 on |
|---|---|---|
| task | yes (`tasks[].quote`: what the participants did) | unchanged |
| arm, reference arm | yes (`arms[].quote`: what the condition got) | unchanged |
| outcome | yes (`outcomes[].quote`: how it was measured) | unchanged |
| subgroup | no: only the estimand's one sentence, which names the subgroup in 40% of 2,860 subgroup estimands | `subgroups[]`: label, definition, quote, page |
| timing (horizon) | no: the estimand's sentence names it in 36% of 1,010 | `horizons[]`: label, definition, quote, page |
| the cell's place in the exhibit | no; the transcribed caption, headers and notes name the subgroup for 76% of the subgroup estimands | `estimates[].placement_quote`, `placement_page`: the panel title, column group, caption, note or sentence that says what the cell is for |

Asked of Metalens:

- **Contract:** `exhibit_cells` takes evidence per row with a `source` that names what the passage is for: `task`, `arm`,
  `reference arm`, `outcome`, `subgroup`, `horizon`, `placement`, beside today's `estimate`. Several evidence rows per
  cell row, one per source. (v20 says the drawn exhibit's cells need no evidence; this replaces that.)
- **Template:** a click on a chip opens the evidence row of its source for that cell (or, for the chips over the table,
  for the exhibit's first cell); a chip with no evidence row is not a link. The subgroup chip prefers `placement` when
  both exist, since it is the passage that ties this exhibit to the group.
- Nothing else changes: the cells, their values and the verdict columns stay as they are.

From this side, once the contract takes it, `pilot_fields` adds the rows from the files above; the task, arm and outcome
passages can be sent for the papers as they are, the other three need the estimand and estimates passes rerun under the
new prompt.

