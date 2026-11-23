# Dashboard Notes & Observations

Shared notes from reviewing the Analysis dashboard (`dashboard/analysis.html`) against release `dashboard-pilot-51b31f24-v2` (20–21 Nov 2026).

## Data & Statistical Findings

1. **Label vs. sign mismatch (`Time taken` → `Time saved`)**
   - `derive.js` flips `direction === "down"` outcomes so positive (`> 0`) always means *AI did better*. Labeling `productivity_time` as *"Time taken"* reads backwards; it should be labeled **Time saved** wherever signed effects are displayed.

2. **Explicit count nomenclature (studies vs. tasks vs. estimates)**
   - Bare counts like `27·17` or `(41)` conflate rows with studies (e.g., `Performance dispersion (41)` was 41 estimate rows from only **3 studies**).
   - Rank categories first by **distinct studies** (tie-break by tasks/estimates) and label counts explicitly (`k studies · N estimates` or `(N studies)`).

3. **Likert/rating scales dropped from `%` charts**
   - `NOT_RATIO` in `derive.js` excludes rating, Likert, score, and grade scales from percent-change calculations, hiding **~60 of 78 Output quality studies (77%)** and **~36 of 65 Time studies (55%)** from `%`-only charts.
   - Defaulting to an **All studies (direction + significance at `p < 0.05`)** view with a **`Percent-change studies only`** filter keeps the full literature visible without silently dropping non-ratio scales.

4. **Pooling Output quality is feasible in Hedges' *g***
   - `scripts/analysis/meta.py` currently only pools on the log-response-ratio (`%`) scale, where `productivity_quality` has only 3 studies with variance (below the 5-study threshold).
   - On a **standardised (SD / Hedges' *g*) scale**, **18 distinct quality studies** already have either a reported `standardized_difference` (12) or both arms' `mean`, `SD`, and `n` (12), and 45 report an SE or CI — enough to add pooled Output quality estimates.

5. **Homogenizing *"Who benefits"* requires a fixed sign convention**
   - Skill/experience heterogeneity appears in three forms across **48 unique studies**: **15 paired low-vs-high subgroup studies**, **22 interaction/contrast studies** (e.g., *Noy & Zhang 2023*), and **18 `performance_dispersion` studies** (which also include diversity/bias metrics).
   - Merging paired subgroups and interactions requires one explicit convention — **`+` = equalizing (novices / lower-skilled gained more)**, **`−` = experts / higher-skilled gained more** — multiplying `High − Low` / `AI × Skill` interactions by **−1** while keeping `Low vs High` as-is, and logging the sign flip transparently in the table.
   - Data notes to check: some landmark papers (e.g., *Brynjolfsson et al. 2025*) currently have only one side of a skill split extracted (`skill quintile 1` without `quintile 5`), and *Daniotti* is not in the `dashboard-pilot-51b31f24-v2` release.
   - `Occupation / role` reflects *who did the task* (participant job role), not the task category. Unlinked subgroup strips and undirected Gini coefficients obscure who gained more.

## Visualization & UX Conventions

6. **Scannable defaults & grouping**
   - Default to **top 10 task types + `Other`** and **top 5 outcomes + `Other`** with click-to-expand toggles.
   - Group multi-outcome studies under a single study header so study names are not repeated row by row.

7. **Chart defaults, legends & access gate**
   - Default to **horizontal bar charts** over concentric/radial plots (keeping concentric as a toggle).
   - Place **color legends above** charts rather than below.
   - Preserve existing `style.css` tokens, palette, and typography, and include a concise preliminary-work non-sharing checkbox on the password gate (`dashboard/js/gate.js`).

8. **Human-readable tooltips & audit separation**
   - Hover and click should show the **same plain-English summary** (task description, sample, how measured, tasks included, and `%` min–max range / scale mix on aggregated bars), with raw PDF/table snippets tucked behind a collapsible **`Audit trail & source quotes`** toggle on click.
   - `task.description`, `task.sample`, and `outcome.how_measured` already exist in `labeling/split/*/estimands.json`; for now they are served via a lightweight `descriptions.json` sidecar, and should ideally be emitted by `scripts/dashboard/build.py` on future releases.

## Adoption (T3) Data Hygiene

9. **Cross-platform occupation & geography aggregation rules** (from PR #6 review)
   - **Sum O\*NET-SOC 8-digit sub-occupations (`XX-XXXX.XX`) into 6-digit SOCs (`XX-XXXX`)**: never overwrite a 6-digit key when multiple `.00`/`.01`/`.02` sub-occupations share it; sum `pct` and take share-weighted means for automation, augmentation, and autonomy.
   - **Aggregate Broad SOCs (`XX-XXX0`) from the full source CSV**, not from only the subset of 6-digit nodes plotted in the jobspace network, so network and explorer values agree (and explicitly note date-window differences, e.g., May-only vs. April–May mean).
   - **Never repeat coarse values onto finer child nodes**: broadcasting OpenAI broad-SOC shares onto 6-digit nodes inflates sums above 100% (142%); keep OpenAI at the broad level unless a 6-digit IWA crosswalk is run.
   - **Treat privacy-suppressed zeros as missing (`null`), not `0`**: Google ATLAS rows with `Q1` and `0.0%` work share reflect privacy suppression and should be dropped/`null`.

