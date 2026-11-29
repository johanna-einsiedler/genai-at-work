"""Registry of occupational AI & automation exposure measures, classified by era.

Each measure declares:
- `id`: stable machine key
- `label` / `short_label`: display names
- `era`: `'pre_genai'` (pre-2023 automation, ML, patent & classical AI indices)
         or `'post_genai'` (2023+ LLM, GenAI, RL, robotics & observed-exposure indices)
- `category`: finer methodological grouping (e.g. 'automation', 'patent', 'ability', 'task_llm', 'observed', 'rl', 'robotics')
- `paper` & `year`: citation metadata
- `native_taxonomies`: one or more taxonomies the dataset natively ships in
- `scale`: human-readable unit/scale
- `loader(onet_dir, exp_dir)`: returns `{taxonomy: {normalized_code: float}}`

Adding a new exposure measure in the future only requires adding a single
`MeasureSpec` entry here — the crosswalk engine and build script pick it up
automatically.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from .crosswalks import normalize_isco4, normalize_onet, normalize_soc6
from .readers import read_csv_rows, read_dta_rows, to_float

ScoreMap = Dict[str, Dict[str, float]]  # {taxonomy: {code: value}}


@dataclass(frozen=True)
class MeasureSpec:
    id: str
    label: str
    short_label: str
    era: str  # "pre_genai" | "post_genai"
    category: str
    paper: str
    year: int
    native_taxonomies: Tuple[str, ...]
    scale: str
    description: str
    loader: Callable[[Path, Path], ScoreMap]


# ── Cached multi-column file loaders ─────────────────────────────────────────

def _load_autoscores(onet_dir: Path, col: str) -> ScoreMap:
    path = onet_dir / "GPTs-are-GPTs-main" / "data" / "autoScores.csv"
    out: Dict[str, float] = {}
    for row in read_csv_rows(path):
        if str(row.get("year", "")).strip() != "2019":
            continue
        code = normalize_soc6(row.get("simpleOcc", ""))
        val = to_float(row.get(col))
        if code and val is not None:
            out[code] = val
    return {"soc2010": out}


def _load_sml(onet_dir: Path, _exp_dir: Path) -> ScoreMap:
    path = onet_dir / "occupation_mSML.csv"
    out: Dict[str, float] = {}
    for row in read_csv_rows(path):
        code = normalize_onet(row.get("O*NET-SOC Code", ""))
        val = to_float(row.get("mSML"))
        if code and val is not None:
            out[code] = val
    return {"onetsoc2010": out}


def _load_felten(onet_dir: Path, filename: str, col: str) -> ScoreMap:
    path = onet_dir / "AIOE-main" / filename
    out: Dict[str, float] = {}
    for row in read_csv_rows(path):
        code = normalize_soc6(row.get("SOC Code", ""))
        val = to_float(row.get(col))
        if code and val is not None:
            out[code] = val
    return {"soc2010": out}


def _load_septiandri(onet_dir: Path, _exp_dir: Path) -> ScoreMap:
    path = onet_dir / "aii_septiandri" / "datasets" / "2022" / "aii.csv"
    out: Dict[str, float] = {}
    for row in read_csv_rows(path):
        code = normalize_soc6(row.get("SOC Code", ""))
        val = to_float(row.get("aii"))
        if code and val is not None:
            out[code] = val
    return {"soc2018": out}


def _load_eloundou(onet_dir: Path, col: str) -> ScoreMap:
    path = onet_dir / "GPTs-are-GPTs-main" / "data" / "occupation_level_scores_maria.csv"
    out: Dict[str, float] = {}
    for row in read_csv_rows(path):
        code = normalize_onet(row.get("O*NET-SOC Code", ""))
        val = to_float(row.get(col))
        if code and val is not None:
            out[code] = val
    return {"onetsoc2019": out}


def _load_gmyrek_ilo_2023(onet_dir: Path, _exp_dir: Path) -> ScoreMap:
    path = onet_dir / "gmyrek" / "GBB-scores-2025-05-19.csv"
    buckets: Dict[str, List[float]] = {}
    for row in read_csv_rows(path):
        isco = normalize_isco4(row.get("ISCO_08", ""))
        val = to_float(row.get("mean_score"))
        if isco and val is not None:
            buckets.setdefault(isco, []).append(val)
    return {"isco08": {k: sum(v) / len(v) for k, v in buckets.items()}}


def _load_gmyrek_ilo(onet_dir: Path, _exp_dir: Path) -> ScoreMap:
    old_path = onet_dir / "gmyrek" / "GBB-scores-2025-05-19.csv"
    new_path = onet_dir / "gmyrek" / "gbb-scores-2025-05-21.csv"
    title_to_isco: Dict[str, str] = {}
    for row in read_csv_rows(old_path):
        t = (row.get("Title") or "").strip()
        c = normalize_isco4(row.get("ISCO_08", ""))
        if t and c:
            title_to_isco[t] = c

    # Average if duplicate ISCO rows exist
    buckets: Dict[str, List[float]] = {}
    for row in read_csv_rows(new_path):
        t = (row.get("Job title") or "").strip()
        isco = title_to_isco.get(t)
        val = to_float(row.get("Average score"))
        if isco and val is not None:
            buckets.setdefault(isco, []).append(val)
    return {"isco08": {k: sum(v) / len(v) for k, v in buckets.items()}}


_DAIOE_CACHE: Dict[str, List[Dict[str, object]]] = {}


def _load_daioe(exp_dir: Path, soc_col: str, isco_col: str, year: int = 2025) -> ScoreMap:
    soc_path = exp_dir / "DAIO_2025" / "vintage-2025" / "soc2018" / "daioe_panel_soc2018.dta"
    isco_path = exp_dir / "DAIO_2025" / "vintage-2025" / "daioe_isco08.dta"

    if "soc2018" not in _DAIOE_CACHE:
        _DAIOE_CACHE["soc2018"] = read_dta_rows(
            soc_path,
            columns=["SOC2018code", "year", "exp_cumul", "exp_cumul_genai", "exp_cumul_agentic"],
        )
    if "isco08" not in _DAIOE_CACHE:
        _DAIOE_CACHE["isco08"] = read_dta_rows(
            isco_path,
            columns=["occ_code_isco08", "year", "daioe_allapps", "daioe_genai", "daioe_agentic"],
        )

    soc_out: Dict[str, float] = {}
    for r in _DAIOE_CACHE["soc2018"]:
        if r.get("year") == year:
            code = normalize_soc6(str(r.get("SOC2018code") or ""))
            val = to_float(r.get(soc_col))
            if code and val is not None:
                soc_out[code] = val

    isco_out: Dict[str, float] = {}
    for r in _DAIOE_CACHE["isco08"]:
        if r.get("year") == year:
            code = normalize_isco4(str(r.get("occ_code_isco08") or ""))
            val = to_float(r.get(isco_col))
            if code and val is not None:
                isco_out[code] = val

    return {"soc2018": soc_out, "isco08": isco_out}


def _load_anthropic_observed(_onet_dir: Path, exp_dir: Path) -> ScoreMap:
    path = exp_dir / "Anthropic_ai_exposure" / "job_exposure.csv"
    out: Dict[str, float] = {}
    for row in read_csv_rows(path):
        code = normalize_soc6(row.get("occ_code", ""))
        val = to_float(row.get("observed_exposure"))
        if code and val is not None:
            out[code] = val
    return {"soc2018": out}


def _load_anthropic_robot(_onet_dir: Path, exp_dir: Path) -> ScoreMap:
    path = exp_dir / "Anthropic_robot_exposure" / "robot_exposure_occupations.csv"
    out: Dict[str, float] = {}
    for row in read_csv_rows(path):
        code = normalize_onet(row.get("onetsoc_code", ""))
        val = to_float(row.get("robot_exposure_index"))
        if code and val is not None:
            out[code] = val
    return {"onetsoc2019": out}


def _load_teeselink_rl(_onet_dir: Path, exp_dir: Path) -> ScoreMap:
    path = exp_dir / "Teeselink_exposure" / "RL_index_occupation.csv"
    out: Dict[str, float] = {}
    for row in read_csv_rows(path):
        code = normalize_onet(row.get("onet_code", ""))
        val = to_float(row.get("rl_mean"))
        if code and val is not None:
            out[code] = val
    return {"onetsoc2019": out}


# ── Master Exposure Measure Registry ─────────────────────────────────────────

MEASURES: List[MeasureSpec] = [
    # ─── PRE-GENAI (Classic Automation, Machine Learning & Patent Measures) ───
    MeasureSpec(
        id="frey_osborne",
        label="Frey & Osborne (2017) Computerisation",
        short_label="Frey & Osborne",
        era="pre_genai",
        category="automation",
        paper="Frey & Osborne (2017)",
        year=2017,
        native_taxonomies=("soc2010",),
        scale="0–1 probability",
        description="Estimated probability of occupation computerisation based on bottleneck engineering tasks.",
        loader=lambda o, e: _load_autoscores(o, "freyOsborne"),
    ),
    MeasureSpec(
        id="brynjolfsson_sml",
        label="Brynjolfsson et al. (2018) SML",
        short_label="Brynjolfsson SML",
        era="pre_genai",
        category="ml_rubric",
        paper="Brynjolfsson, Mitchell & Rock (2018)",
        year=2018,
        native_taxonomies=("onetsoc2010",),
        scale="1–5 rubric mean",
        description="Suitability for Machine Learning (mSML) across O*NET detailed work activities.",
        loader=_load_sml,
    ),
    MeasureSpec(
        id="webb_ai",
        label="Webb (2020) AI Patents",
        short_label="Webb AI",
        era="pre_genai",
        category="patent",
        paper="Webb (2020)",
        year=2020,
        native_taxonomies=("soc2010",),
        scale="0–100 percentile",
        description="Overlap between AI patent verb-noun pairs and O*NET occupational task descriptions.",
        loader=lambda o, e: _load_autoscores(o, "pct_ai"),
    ),
    MeasureSpec(
        id="webb_software",
        label="Webb (2020) Software Patents",
        short_label="Webb Software",
        era="pre_genai",
        category="patent",
        paper="Webb (2020)",
        year=2020,
        native_taxonomies=("soc2010",),
        scale="0–100 percentile",
        description="Overlap between software patent text and O*NET task descriptions.",
        loader=lambda o, e: _load_autoscores(o, "pct_software"),
    ),
    MeasureSpec(
        id="webb_robot",
        label="Webb (2020) Robot Patents",
        short_label="Webb Robot",
        era="robotics",
        category="robotics",
        paper="Webb (2020)",
        year=2020,
        native_taxonomies=("soc2010",),
        scale="0–100 percentile",
        description="Overlap between industrial robot patent text and O*NET task descriptions.",
        loader=lambda o, e: _load_autoscores(o, "pct_robot"),
    ),
    MeasureSpec(
        id="felten_aioe",
        label="Felten et al. (2021) AIOE",
        short_label="Felten AIOE",
        era="pre_genai",
        category="ability",
        paper="Felten, Raj & Seamans (2021)",
        year=2021,
        native_taxonomies=("soc2010",),
        scale="z-score",
        description="AI Occupational Exposure linking 10 EFF AI applications to 52 O*NET human abilities.",
        loader=lambda o, e: _load_felten(o, "AIOE.csv", "AIOE"),
    ),
    MeasureSpec(
        id="septiandri_aii",
        label="Septiandri et al. (2023) AII",
        short_label="Septiandri AII",
        era="pre_genai",
        category="patent",
        paper="Septiandri et al. (2023)",
        year=2023,
        native_taxonomies=("soc2018",),
        scale="continuous index",
        description="AI Impact index matching 2022 AI patents to O*NET occupational tasks.",
        loader=_load_septiandri,
    ),

    # ─── POST-GENAI (LLM, GenAI, Dynamic Benchmark, RL, Robotics & Observed) ──
    MeasureSpec(
        id="felten_llm",
        label="Felten et al. (2023) Language Modeling AIOE",
        short_label="Felten LLM",
        era="post_genai",
        category="ability",
        paper="Felten, Raj & Seamans (2023)",
        year=2023,
        native_taxonomies=("soc2010",),
        scale="z-score",
        description="Ability-based occupational exposure specifically to language modeling.",
        loader=lambda o, e: _load_felten(o, "LLM_AIOE.csv", "Language Modeling AIOE"),
    ),
    MeasureSpec(
        id="felten_ig",
        label="Felten et al. (2023) Image Generation AIOE",
        short_label="Felten Image Gen",
        era="post_genai",
        category="ability",
        paper="Felten, Raj & Seamans (2023)",
        year=2023,
        native_taxonomies=("soc2010",),
        scale="z-score",
        description="Ability-based occupational exposure specifically to image generation.",
        loader=lambda o, e: _load_felten(o, "IG_AIOE.csv", "Image Generation AIOE"),
    ),
    MeasureSpec(
        id="eloundou_human",
        label="Eloundou et al. (2024) GPT Exposure (Human β)",
        short_label="Eloundou (Human)",
        era="post_genai",
        category="task_llm",
        paper="Eloundou et al. (2024, Science)",
        year=2024,
        native_taxonomies=("onetsoc2019",),
        scale="0–1 task share",
        description="Share of tasks exposed to LLMs & LLM-powered tools (E1 + 0.5·E2), human-annotated.",
        loader=lambda o, e: _load_eloundou(o, "human_beta"),
    ),
    MeasureSpec(
        id="eloundou_gpt4",
        label="Eloundou et al. (2024) GPT Exposure (GPT-4 β)",
        short_label="Eloundou (GPT-4)",
        era="post_genai",
        category="task_llm",
        paper="Eloundou et al. (2024, Science)",
        year=2024,
        native_taxonomies=("onetsoc2019",),
        scale="0–1 task share",
        description="Share of tasks exposed to LLMs & LLM-powered tools (E1 + 0.5·E2), GPT-4 annotated.",
        loader=lambda o, e: _load_eloundou(o, "gpt4_beta"),
    ),
    MeasureSpec(
        id="gmyrek_ilo_2023",
        label="Gmyrek et al. (2023, ILO) GenAI Exposure",
        short_label="Gmyrek ILO (2023)",
        era="post_genai",
        category="task_llm",
        paper="Gmyrek, Berg & Bescond (2023, ILO)",
        year=2023,
        native_taxonomies=("isco08",),
        scale="0–1 task score",
        description="Original 2023 ILO task-level generative AI exposure index (GPT-4) built natively on ISCO-08.",
        loader=_load_gmyrek_ilo_2023,
    ),
    MeasureSpec(
        id="gmyrek_ilo",
        label="Gmyrek et al. (2025, ILO) GenAI Exposure",
        short_label="Gmyrek ILO (2025)",
        era="post_genai",
        category="task_llm",
        paper="Gmyrek, Berg & Bescond (2025, ILO)",
        year=2025,
        native_taxonomies=("isco08",),
        scale="0–1 task score",
        description="Refined 2025 ILO task-level generative AI exposure index (gradients 1–4) built natively on ISCO-08.",
        loader=_load_gmyrek_ilo,
    ),
    MeasureSpec(
        id="daioe_all",
        label="DAIOE (2025) Cumulative AI Exposure",
        short_label="DAIOE All (2025)",
        era="post_genai",
        category="benchmark",
        paper="Engberg et al. / DAIOE v1.1 (2025)",
        year=2025,
        native_taxonomies=("soc2018", "isco08"),
        scale="cumulative index",
        description="Dynamic AI Occupational Exposure aggregating measured 2010–2025 AI benchmark gains.",
        loader=lambda o, e: _load_daioe(e, "exp_cumul", "daioe_allapps", 2025),
    ),
    MeasureSpec(
        id="daioe_genai",
        label="DAIOE (2025) Generative AI",
        short_label="DAIOE GenAI",
        era="post_genai",
        category="benchmark",
        paper="Engberg et al. / DAIOE v1.1 (2025)",
        year=2025,
        native_taxonomies=("soc2018", "isco08"),
        scale="cumulative index",
        description="DAIOE generative-AI subdomain composite (2025 vintage).",
        loader=lambda o, e: _load_daioe(e, "exp_cumul_genai", "daioe_genai", 2025),
    ),
    MeasureSpec(
        id="daioe_agentic",
        label="DAIOE (2025) Agentic AI",
        short_label="DAIOE Agentic",
        era="post_genai",
        category="benchmark",
        paper="Engberg et al. / DAIOE v1.1 (2025)",
        year=2025,
        native_taxonomies=("soc2018", "isco08"),
        scale="cumulative index",
        description="DAIOE agentic task-execution benchmark exposure (2025 vintage).",
        loader=lambda o, e: _load_daioe(e, "exp_cumul_agentic", "daioe_agentic", 2025),
    ),
    MeasureSpec(
        id="anthropic_observed",
        label="Anthropic (2026) Observed AI Exposure",
        short_label="Anthropic Observed",
        era="post_genai",
        category="observed",
        paper="Anthropic (2026)",
        year=2026,
        native_taxonomies=("soc2018",),
        scale="0–1 share",
        description="Observed occupational AI exposure combining theoretical capability with real Claude usage.",
        loader=_load_anthropic_observed,
    ),
    MeasureSpec(
        id="anthropic_robot",
        label="Anthropic (2026) Robot Exposure",
        short_label="Anthropic Robot",
        era="robotics",
        category="robotics",
        paper="Anthropic (2026)",
        year=2026,
        native_taxonomies=("onetsoc2019",),
        scale="0–3 tier index",
        description="Time-weighted physical task exposure to deployed & commercial robotics (E0–E3).",
        loader=_load_anthropic_robot,
    ),
    MeasureSpec(
        id="teeselink_rl",
        label="Tomei & Klein Teeselink (2026) RL Feasibility",
        short_label="Teeselink RL",
        era="post_genai",
        category="rl",
        paper="Tomei & Klein Teeselink (2026)",
        year=2026,
        native_taxonomies=("onetsoc2019",),
        scale="0–100 index",
        description="Task-level feasibility of reinforcement-learning environments (Gemini 3.8 Flash).",
        loader=_load_teeselink_rl,
    ),
]
