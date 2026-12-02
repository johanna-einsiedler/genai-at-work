"""Registry of occupational AI & automation exposure measures, classified by era.

Reads all raw inputs cleanly from `t2_adoption_exposure/exposure/`.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Tuple

from .crosswalks import normalize_isco4, normalize_onet, normalize_soc6
from .readers import read_csv_rows, read_dta_rows, to_float

ScoreMap = Dict[str, Dict[str, float]]  # {taxonomy: {code: value}}


@dataclass(frozen=True)
class MeasureSpec:
    id: str
    label: str
    short_label: str
    era: str  # "pre_genai" | "post_genai" | "robotics"
    category: str
    paper: str
    year: int
    native_taxonomies: Tuple[str, ...]
    scale: str
    description: str
    loader: Callable[[Path], ScoreMap]


def _load_autoscores(exp_dir: Path, col: str) -> ScoreMap:
    out: Dict[str, float] = {}
    for row in read_csv_rows(exp_dir / "autoScores.csv"):
        if str(row.get("year", "")).strip() != "2019":
            continue
        code = normalize_soc6(row.get("simpleOcc", ""))
        val = to_float(row.get(col))
        if code and val is not None:
            out[code] = val
    return {"soc2010": out}


def _load_sml(exp_dir: Path) -> ScoreMap:
    out: Dict[str, float] = {}
    for row in read_csv_rows(exp_dir / "occupation_mSML.csv"):
        code = normalize_onet(row.get("O*NET-SOC Code", ""))
        val = to_float(row.get("mSML"))
        if code and val is not None:
            out[code] = val
    return {"onetsoc2010": out}


def _load_felten(exp_dir: Path, filename: str, col: str) -> ScoreMap:
    out: Dict[str, float] = {}
    for row in read_csv_rows(exp_dir / filename):
        code = normalize_soc6(row.get("SOC Code", ""))
        val = to_float(row.get(col))
        if code and val is not None:
            out[code] = val
    return {"soc2010": out}


def _load_septiandri(exp_dir: Path) -> ScoreMap:
    out: Dict[str, float] = {}
    for row in read_csv_rows(exp_dir / "aii_2022.csv"):
        code = normalize_soc6(row.get("SOC Code", ""))
        val = to_float(row.get("aii"))
        if code and val is not None:
            out[code] = val
    return {"soc2018": out}


def _load_eloundou(exp_dir: Path, col: str) -> ScoreMap:
    out: Dict[str, float] = {}
    for row in read_csv_rows(exp_dir / "eloundou_occupation_scores.csv"):
        code = normalize_onet(row.get("O*NET-SOC Code", ""))
        val = to_float(row.get(col))
        if code and val is not None:
            out[code] = val
    return {"onetsoc2019": out}


def _load_gmyrek_ilo_2023(exp_dir: Path) -> ScoreMap:
    buckets: Dict[str, List[float]] = {}
    for row in read_csv_rows(exp_dir / "gmyrek_ilo_2023.csv"):
        isco = normalize_isco4(row.get("ISCO_08", ""))
        val = to_float(row.get("mean_score"))
        if isco and val is not None:
            buckets.setdefault(isco, []).append(val)
    return {"isco08": {k: sum(v) / len(v) for k, v in buckets.items()}}


def _load_gmyrek_ilo_2025(exp_dir: Path) -> ScoreMap:
    title_to_isco: Dict[str, str] = {}
    for row in read_csv_rows(exp_dir / "gmyrek_ilo_2023.csv"):
        t = (row.get("Title") or "").strip()
        c = normalize_isco4(row.get("ISCO_08", ""))
        if t and c:
            title_to_isco[t] = c

    buckets: Dict[str, List[float]] = {}
    for row in read_csv_rows(exp_dir / "gmyrek_ilo_2025.csv"):
        t = (row.get("Job title") or "").strip()
        isco = title_to_isco.get(t)
        val = to_float(row.get("Average score"))
        if isco and val is not None:
            buckets.setdefault(isco, []).append(val)
    return {"isco08": {k: sum(v) / len(v) for k, v in buckets.items()}}


_DAIOE_CACHE: Dict[str, List[Dict[str, object]]] = {}


def _load_daioe(exp_dir: Path, soc_col: str, isco_col: str, year: int = 2025) -> ScoreMap:
    if "soc2018" not in _DAIOE_CACHE:
        _DAIOE_CACHE["soc2018"] = read_dta_rows(
            exp_dir / "daioe_panel_soc2018.dta",
            columns=["SOC2018code", "year", "exp_cumul", "exp_cumul_genai", "exp_cumul_agentic"],
        )
    if "isco08" not in _DAIOE_CACHE:
        _DAIOE_CACHE["isco08"] = read_dta_rows(
            exp_dir / "daioe_isco08.dta",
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


def _load_anthropic_observed(exp_dir: Path) -> ScoreMap:
    out: Dict[str, float] = {}
    for row in read_csv_rows(exp_dir / "anthropic_observed_job_exposure.csv"):
        code = normalize_soc6(row.get("occ_code", ""))
        val = to_float(row.get("observed_exposure"))
        if code and val is not None:
            out[code] = val
    return {"soc2018": out}


def _load_anthropic_robot(exp_dir: Path) -> ScoreMap:
    out: Dict[str, float] = {}
    for row in read_csv_rows(exp_dir / "anthropic_robot_exposure_occupations.csv"):
        code = normalize_onet(row.get("onetsoc_code", ""))
        val = to_float(row.get("robot_exposure_index"))
        if code and val is not None:
            out[code] = val
    return {"onetsoc2019": out}


def _load_teeselink_rl(exp_dir: Path) -> ScoreMap:
    out: Dict[str, float] = {}
    for row in read_csv_rows(exp_dir / "teeselink_rl_index_occupation.csv"):
        code = normalize_onet(row.get("onet_code", ""))
        val = to_float(row.get("rl_mean"))
        if code and val is not None:
            out[code] = val
    return {"onetsoc2019": out}


MEASURES: List[MeasureSpec] = [
    # ─── PRE-GENAI (6) ───────────────────────────────────────────────────────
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
        loader=lambda e: _load_autoscores(e, "freyOsborne"),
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
        loader=lambda e: _load_autoscores(e, "pct_ai"),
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
        loader=lambda e: _load_autoscores(e, "pct_software"),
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
        loader=lambda e: _load_felten(e, "AIOE.csv", "AIOE"),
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
        description="AI Impact index matching 2015–2022 USPTO AI patents to O*NET occupational tasks.",
        loader=_load_septiandri,
    ),

    # ─── POST-GENAI (10 theoretical + 1 hybrid observed kept for archival export) ──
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
        loader=lambda e: _load_felten(e, "LLM_AIOE.csv", "Language Modeling AIOE"),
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
        loader=lambda e: _load_felten(e, "IG_AIOE.csv", "Image Generation AIOE"),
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
        loader=lambda e: _load_eloundou(e, "human_beta"),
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
        loader=lambda e: _load_eloundou(e, "gpt4_beta"),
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
        description="Original 2023 ILO task-level generative AI exposure index built natively on ISCO-08.",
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
        loader=_load_gmyrek_ilo_2025,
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
        loader=lambda e: _load_daioe(e, "exp_cumul", "daioe_allapps", 2025),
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
        loader=lambda e: _load_daioe(e, "exp_cumul_genai", "daioe_genai", 2025),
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
        loader=lambda e: _load_daioe(e, "exp_cumul_agentic", "daioe_agentic", 2025),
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
    MeasureSpec(
        id="anthropic_observed",
        label="Anthropic (2026) Observed AI Exposure",
        short_label="Anthropic Observed",
        era="post_genai",
        category="observed",
        paper="Massenkoff & McCrory (Anthropic, 2026)",
        year=2026,
        native_taxonomies=("soc2018",),
        scale="0–1 share",
        description="Hybrid observed exposure combining Eloundou theoretical capability with real Claude usage (excluded from theoretical composites).",
        loader=_load_anthropic_observed,
    ),

    # ─── ROBOTICS (2) ────────────────────────────────────────────────────────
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
        loader=lambda e: _load_autoscores(e, "pct_robot"),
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
]
