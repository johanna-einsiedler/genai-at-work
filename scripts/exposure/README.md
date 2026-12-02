# Occupational Exposure Crosswalk Pipeline (`scripts/exposure`)

Pure-Python (zero external dependencies) pipeline that ingests occupational AI & automation exposure measures, projects them transparently across **SOC 2018** (detailed 6-digit, broad `XX-XXX0`, major `XX-0000`) and **ISCO-08** (4-digit unit, 2-digit sub-major, 1-digit major), and exports both research CSVs and a compact dashboard JSON.

## Architecture

- **`readers.py`** — Pure-stdlib readers for CSV/TSV, XLSX, and Stata `.dta` (release 114, 117, 118).
- **`crosswalks.py`** — Canonical civilian `TaxonomySpine` (848 SOC 2018 codes; 433 ISCO-08 unit groups; Armed Forces excluded), pluggable `WeightRegistry` (official US BLS OEWS May 2021 pre-GenAI baseline, auto-upgrading to May 2022 if `t2_adoption_exposure/weights/national_M2022_dl.{xlsx,csv}` is present), and directed `CrosswalkEngine`.
- **`sources.py`** — Declarative registry of all 18 exposure measures, tagged by `era` (`pre_genai` vs `post_genai`), `category`, `paper`, `year`, `native_taxonomies`, and `scale`.
- **`build.py`** — CLI entry point that runs all projections, computes midrank-percentile era composites and pairwise correlations (exposure × exposure and exposure × observed adoption), and writes outputs.

## Methodology & Data Hygiene

1. **No inner-join shrinkage:** Every output panel preserves the full official SOC 2018 (867) or ISCO-08 (436) spine; missing cells remain `null`/empty rather than dropping occupations.
2. **Native-first projection:** Measures that already ship native ISCO-08 scores (`gmyrek_ilo`, `daioe_*`) are used directly at ISCO-08 without round-tripping through SOC.
3. **Split-weighted many-to-many crosswalks:** When source code $a$ maps to $k_a$ target codes, its weight is divided as $w_{a \to b} = \text{Emp}(a) / k_a$, preventing high-multiplicity codes from dominating target averages.
4. **Full-universe rollups:** Broad SOC (`XX-XXX0`) and Major Group (`XX-0000`) scores are employment-weighted averages over **all** constituent 6-digit SOCs in the dataset, never a plotted subset.
5. **No coarse-to-fine broadcasting:** Measures are never broadcast from coarse groups onto finer child codes.

## Usage

Run from `genai-at-work/`:

```bash
# Default: US BLS OEWS 2023 employment weights (with May 2021 fallback)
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
