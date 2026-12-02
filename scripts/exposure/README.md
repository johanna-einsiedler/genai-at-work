# Occupational Exposure Crosswalk Pipeline (`scripts/exposure`)

Pure-Python (zero external dependencies) pipeline that ingests occupational AI & automation exposure measures, projects them transparently across **SOC 2018** (detailed 6-digit, broad `XX-XXX0`, major `XX-0000`) and **ISCO-08** (4-digit unit, 2-digit sub-major, 1-digit major), and exports both research CSVs and a compact dashboard JSON.

## Architecture

- **`readers.py`** — Pure-stdlib readers for CSV/TSV, XLSX, and Stata `.dta` (release 114, 117, 118).
- **`crosswalks.py`** — Canonical civilian `TaxonomySpine` (848 SOC 2018 codes; 433 ISCO-08 unit groups; Armed Forces excluded), pluggable `WeightRegistry` (official US BLS OEWS May 2021 pre-GenAI baseline, auto-upgrading to May 2022 if `t2_adoption_exposure/weights/national_M2022_dl.{xlsx,csv}` is present), and directed `CrosswalkEngine`.
- **`sources.py`** — Declarative registry of all 18 exposure measures, tagged by `era` (`pre_genai` vs `post_genai`), `category`, `paper`, `year`, `native_taxonomies`, and `scale`.
- **`build.py`** — CLI entry point that runs all projections, computes midrank-percentile era composites and pairwise correlations (exposure × exposure and exposure × observed adoption), and writes outputs.

## Methodology & Data Hygiene

1. **No inner-join shrinkage:** Every output panel preserves the full civilian SOC 2018 (848 detailed / 456 broad / 22 major) or ISCO-08 (433 / 40 / 9) spine; missing cells remain `null`/empty rather than dropping occupations.
2. **Native-first projection:** Measures that already ship native ISCO-08 scores (`gmyrek_ilo`, `daioe_*`) are used directly at ISCO-08 without round-tripping through SOC.
3. **Split-weighted many-to-many crosswalks:** When source code $a$ maps to $k_a$ target codes, its weight is divided as $w_{a \to b} = \text{Emp}(a) / k_a$, preventing high-multiplicity codes from dominating target averages.
4. **Full-universe rollups:** Broad SOC and Major Group scores are employment-weighted averages over **all** constituent 6-digit SOCs in the dataset, never a plotted subset.
5. **No coarse-to-fine broadcasting:** Measures are never broadcast from coarse groups onto finer child codes.
6. **Composite coverage:** Era composites require at least `MIN_COMPOSITE_INDICES = 2` constituent indices; otherwise `null`.

## SOC code rule: placeholders, hierarchy, and aggregate codes

- **`X` in documentation is a placeholder digit, not data.** `XX-XXXX` = detailed occupation, `XX-XXX0` = broad group, `XX-0000` = major group. `55-*` (military) is excluded.
- **Never derive a parent from the code string.** The broad parent of a detailed code comes from the official BLS hierarchy (`TaxonomySpine.soc2018_to_broad`, read from the OEWS file's `O_GROUP` structure), never from `code[:6] + "0"`. The one place these differ in SOC 2018 is Physicians: BLS ran out of digits, so `29-1211`–`29-1218` **and** `29-1221`–`29-1229` all belong to broad group `29-1210`; `29-1220` does not exist. String rules silently created a phantom `29-1220` and split Physicians in two (fixed Dec 2026 across OpenAI, Anthropic and the exposure panel).
- **Aggregate codes in source data.** Some sources mix detailed rows with an aggregate row (a broad code such as Felten's `19-1020`, or Census/ACS-style codes with literal `X`, e.g. `15-11XX`, meaning "several detailed occupations combined"):
  - If the source also reports the detailed children, the aggregate row is **dropped** (using it would double-count).
  - If the children are missing, the aggregate value may be used **at the broad level only**. It is never copied onto the children; for shares, a split across the official children must be weighted by employment, never repeated.
  - `build.py` runs `audit_aggregate_codes()` on every build and prints each aggregate code it finds and whether its children are present. Currently the only case is Felten `19-1020`, whose children `19-1021/22/23/29` are all present, so it is dropped.

## Pipeline order (adoption data)

1. `python3 -m scripts.dashboard.adoption_fixes --aei <aei_claude_ai_*.csv>` (Anthropic 6-digit pooling, ATLAS privacy zeros; one-time cleanup, safe to re-run)
2. `python3 -m scripts.dashboard.update_adoption_data --aei <aei_claude_ai_*.csv>` (OpenAI crosswalk, Anthropic broad re-aggregation, trends, geography)
3. `python3 -m scripts.exposure.build` (exposure panel; reads the adoption files for exposure-vs-usage correlations, so it runs last)

## Usage

Run from `genai-at-work/`:

```bash
# Default: US BLS OEWS May 2021 employment weights (auto-upgrades to May 2022 if the file is present)
python3 -m scripts.exposure.build

# Sensitivity check: unweighted crosswalks & rollups
python3 -m scripts.exposure.build --weights unweighted

# Regional ISCO-08 weighting (e.g., ILOSTAT exports for LatAm, Africa, MENA, Asia)
python3 -m scripts.exposure.build \
  --regional-isco-weights path/to/ilostat_regional_isco08.csv \
  --isco-weights latam
```

Regional ISCO CSV format:
```csv
region,isco08,employment
LatAm,1111,12500
Africa,1111,8300
```

## Outputs

- **Research CSVs:** `t2_adoption_exposure/outputs/`
  - `panel_soc2018_detailed.csv`, `panel_soc2018_broad.csv`, `panel_soc2018_major.csv`
  - `panel_isco08_4digit.csv`, `panel_isco08_2digit.csv`, `panel_isco08_major.csv`
  - `crosswalk_audit.json` (per-measure path, weighting method, coverage %, unmatched samples)
- **Dashboard JSON:** `dashboard/data/adoption/exposure_panel.json`

## Extending for the Future

- **Add a new exposure paper:** Append one `MeasureSpec` to `MEASURES` in `sources.py`.
- **Add SOC 2028 (or ISCO-202x):** Add one edge table `(soc2018 -> soc2028)` in `CrosswalkEngine._load_edges` in `crosswalks.py` and re-run.
- **Add regional labor-market weights:** Pass `--regional-isco-weights <csv>` to `build.py`.
