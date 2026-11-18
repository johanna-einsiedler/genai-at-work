# Metalens changes the validation presets need (18 Nov 2026)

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
