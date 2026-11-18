# Metalens changes the validation presets need (18 Nov 2026)

§1–§4 were implemented in PR #64 (stage-sections-stacked) and are live on beta; §5 is implemented in PR #65 (`row-click-opens-passage`, opened 18 Nov 2026, not yet merged); §6 is open (the user's second look, 18 Nov 2026).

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
