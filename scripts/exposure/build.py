#!/usr/bin/env python3
"""Build harmonized occupational exposure panels across SOC 2018 (detailed, broad, major)
and ISCO-08 (4-digit, 2-digit, 1-digit), with transparent crosswalk provenance and
pluggable regional employment weights.

Usage (from genai-at-work/):
    python3 -m scripts.exposure.build
    python3 -m scripts.exposure.build --weights unweighted
    python3 -m scripts.exposure.build --regional-isco-weights path/to/ilostat_regions.csv
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from dataclasses import asdict
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from .crosswalks import CrosswalkEngine, ProjectionAudit, TaxonomySpine, WeightRegistry
from .sources import MEASURES, MeasureSpec

ROOT = Path(__file__).resolve().parents[2]
T2_DIR = ROOT / "t2_adoption_exposure"
OUT_CSV_DIR = T2_DIR / "outputs"
DASH_ADOPTION_DIR = ROOT / "dashboard" / "data" / "adoption"


# ── Pure-stdlib statistics (tie-safe midrank percentiles, Pearson, Spearman) ──

_TIE_DECIMALS = 9  # prevents IEEE-754 floating-point noise from breaking exact ties


def midrank_percentiles(values: Mapping[str, float]) -> Dict[str, float]:
    """Tie-invariant within-panel midrank percentiles on [0, 100]."""
    items = [(k, round(v, _TIE_DECIMALS)) for k, v in values.items() if v is not None]
    n = len(items)
    if n == 0:
        return {}
    if n == 1:
        return {items[0][0]: 50.0}
    items.sort(key=lambda kv: kv[1])
    ranks: Dict[str, float] = {}
    i = 0
    while i < n:
        j = i
        while j + 1 < n and items[j + 1][1] == items[i][1]:
            j += 1
        avg_rank = 0.5 * (i + j)  # 0-based
        pct = 100.0 * avg_rank / (n - 1)
        for k_idx in range(i, j + 1):
            ranks[items[k_idx][0]] = pct
        i = j + 1
    return ranks


def pearson_r(xs: Sequence[float], ys: Sequence[float]) -> Optional[float]:
    n = len(xs)
    if n < 3:
        return None
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx <= 0 or syy <= 0:
        return None
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(sxx * syy)


def _avg_ranks(vals: Sequence[float]) -> List[float]:
    rvals = [round(v, _TIE_DECIMALS) for v in vals]
    order = sorted(range(len(rvals)), key=lambda i: rvals[i])
    out = [0.0] * len(rvals)
    i = 0
    n = len(rvals)
    while i < n:
        j = i
        while j + 1 < n and rvals[order[j + 1]] == rvals[order[i]]:
            j += 1
        r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            out[order[k]] = r
        i = j + 1
    return out


def spearman_r(xs: Sequence[float], ys: Sequence[float]) -> Optional[float]:
    if len(xs) < 3:
        return None
    return pearson_r(_avg_ranks(xs), _avg_ranks(ys))


def pairwise_corr(
    series_a: Mapping[str, float], series_b: Mapping[str, float]
) -> Dict[str, Optional[float]]:
    keys = [k for k in series_a.keys() if k in series_b and series_a[k] is not None and series_b[k] is not None]
    xs = [series_a[k] for k in keys]
    ys = [series_b[k] for k in keys]
    pr = pearson_r(xs, ys)
    sr = spearman_r(xs, ys)
    return {
        "n": len(keys),
        "pearson": round(pr, 4) if pr is not None else None,
        "spearman": round(sr, 4) if sr is not None else None,
    }


def _round_opt(v: Optional[float], nd: int = 4) -> Optional[float]:
    return round(v, nd) if v is not None else None


def audit_aggregate_codes(
    raw_by_measure: Mapping[str, Mapping[str, Mapping[str, float]]],
    spine: TaxonomySpine,
) -> List[Dict[str, object]]:
    """Find aggregate SOC codes in source data (broad 'XX-XXX0' rows that are not detailed codes,
    or ACS-style literal-X codes like '15-11XX') and report whether their detailed children are
    present in the same source. Aggregates WITH children are dropped (would double count);
    aggregates WITHOUT children lose information and are flagged as warnings."""
    valid6 = set(spine.soc2018_titles)
    out: List[Dict[str, object]] = []
    for mid, by_tax in raw_by_measure.items():
        for tax, scores in by_tax.items():
            if tax not in ("soc2010", "soc2018"):
                continue
            codes = [c for c, v in scores.items() if v is not None]
            for c in codes:
                is_x = "X" in c.upper()[3:]
                is_broad = len(c) == 7 and c[2] == "-" and c.endswith("0") and c not in valid6
                if not (is_x or is_broad):
                    continue
                stem = c.upper().split("X")[0] if is_x else c[:6]
                if c.startswith("29-121") and tax == "soc2018":
                    stem = "29-12"  # Physicians span 29-121x and 29-122x
                kids = sorted(k for k in codes if k != c and k.startswith(stem) and k not in (c,) and not k.endswith("0"))
                out.append({
                    "measure": mid, "taxonomy": tax, "code": c,
                    "children_present": kids, "action": "dropped (children present)" if kids else "WARNING: no children; value unused",
                })
    return out


# ── Panel assembly ───────────────────────────────────────────────────────────

MIN_COMPOSITE_INDICES = 2  # Require at least 2 constituent indices; fewer -> None (NA)


def add_era_composites(
    codes: Sequence[str],
    measure_scores: Mapping[str, Mapping[str, float]],
    specs: Sequence[MeasureSpec],
    min_indices: int = MIN_COMPOSITE_INDICES,
) -> Dict[str, Dict[str, Optional[float]]]:
    """Compute midrank-percentile composites for pre_genai, post_genai, and all.

    Occupations covered by fewer than `min_indices` (default 2) constituent indices
    receive `None` (displayed as NA) rather than a single-index score.
    """
    pctiles = {m.id: midrank_percentiles(measure_scores[m.id]) for m in specs}
    pre_ids = [m.id for m in specs if m.era == "pre_genai"]
    # Exclude hybrid observed-usage index (anthropic_observed) from the theoretical Post-GenAI composite
    post_ids = [m.id for m in specs if m.era == "post_genai" and m.category != "observed"]
    all_ids = [m.id for m in specs if m.category != "observed"]

    composites: Dict[str, Dict[str, Optional[float]]] = {
        "pre_genai_pctile": {},
        "post_genai_pctile": {},
        "all_exposure_pctile": {},
    }
    for code in codes:
        for key, id_list in (
            ("pre_genai_pctile", pre_ids),
            ("post_genai_pctile", post_ids),
            ("all_exposure_pctile", all_ids),
        ):
            vals = [pctiles[mid][code] for mid in id_list if code in pctiles[mid]]
            composites[key][code] = round(sum(vals) / len(vals), 2) if len(vals) >= min_indices else None
    return composites


def write_panel_csv(
    path: Path,
    codes: Sequence[str],
    meta_rows: Mapping[str, Dict[str, object]],
    measure_scores: Mapping[str, Mapping[str, float]],
    composites: Mapping[str, Mapping[str, Optional[float]]],
    specs: Sequence[MeasureSpec],
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    meta_cols = list(next(iter(meta_rows.values())).keys()) if meta_rows else []
    comp_cols = list(composites.keys())
    m_cols = [m.id for m in specs]
    fieldnames = meta_cols + comp_cols + m_cols

    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        for code in codes:
            row = dict(meta_rows[code])
            for cc in comp_cols:
                val = composites[cc].get(code)
                row[cc] = "" if val is None else val
            for mid in m_cols:
                val = measure_scores[mid].get(code)
                row[mid] = "" if val is None else round(val, 6)
            w.writerow(row)


def build_panels(
    weight_profile: Optional[str] = None,
    isco_weight_profile: Optional[str] = None,
    regional_isco_csv: Optional[Path] = None,
    out_csv_dir: Path = OUT_CSV_DIR,
    write_dashboard: bool = True,
) -> Dict[str, object]:
    spine = TaxonomySpine(T2_DIR)
    weights = WeightRegistry()
    weights.load_us_oews_defaults(T2_DIR, spine)
    weight_profile = weight_profile or weights.default_us_profile

    regional_profiles: List[str] = []
    if regional_isco_csv is not None:
        regional_profiles = weights.load_regional_isco_csv(regional_isco_csv)

    engine = CrosswalkEngine(spine, weights, T2_DIR)
    isco_w_profile = isco_weight_profile or weight_profile

    # 1. Load all raw source measures once
    raw_by_measure: Dict[str, Dict[str, Dict[str, float]]] = {}
    exp_dir = T2_DIR / "exposure"
    for spec in MEASURES:
        raw_by_measure[spec.id] = spec.loader(exp_dir)
    aggregate_audit = audit_aggregate_codes(raw_by_measure, spine)

    # 2. Project onto all 6 target granularities
    #    SOC 2018 hierarchy uses `weight_profile`; ISCO-08 hierarchy uses `isco_w_profile`.
    targets = [
        ("soc2018", weight_profile),
        ("broad_soc", weight_profile),
        ("major_soc", weight_profile),
        ("isco08", isco_w_profile),
        ("isco08_2d", isco_w_profile),
        ("isco08_1d", isco_w_profile),
    ]

    projected: Dict[str, Dict[str, Dict[str, float]]] = {t: {} for t, _ in targets}
    audits: List[ProjectionAudit] = []

    for spec in MEASURES:
        raw_map = raw_by_measure[spec.id]
        for tax, wprof in targets:
            scores, audit = engine.project(spec.id, raw_map, tax, weight_profile=wprof)
            projected[tax][spec.id] = scores
            audits.append(audit)

    # 3. Build canonical code lists & metadata rows for each granularity
    soc_emp_map = weights.get("soc2018", weight_profile)
    isco_emp_map = weights.get("isco08", isco_w_profile)

    soc6_codes = sorted(spine.soc2018_titles.keys())
    broad_codes = sorted(set(spine.soc2018_to_broad.values()))
    major_codes = sorted(set(spine.soc2018_to_major.values()))
    isco4_codes = sorted(spine.isco08_titles.keys())
    isco2_codes = sorted(spine.isco08_2d_titles.keys())
    isco1_codes = sorted(spine.isco08_1d_titles.keys())

    # Roll up employment for metadata display
    broad_emp: Dict[str, float] = {}
    major_emp: Dict[str, float] = {}
    for c in soc6_codes:
        e = soc_emp_map.get(c)
        if e:
            b = spine.soc2018_to_broad[c]
            m = spine.soc2018_to_major[c]
            broad_emp[b] = broad_emp.get(b, 0.0) + e
            major_emp[m] = major_emp.get(m, 0.0) + e

    isco2_emp: Dict[str, float] = {}
    isco1_emp: Dict[str, float] = {}
    for c in isco4_codes:
        e = isco_emp_map.get(c)
        if e:
            isco2_emp[c[:2]] = isco2_emp.get(c[:2], 0.0) + e
            isco1_emp[c[:1]] = isco1_emp.get(c[:1], 0.0) + e

    meta_soc6 = {
        c: {
            "soc2018": c,
            "title": spine.soc2018_titles[c],
            "broad_soc": spine.soc2018_to_broad[c],
            "major_soc": spine.soc2018_to_major[c],
            "emp": round(soc_emp_map[c]) if c in soc_emp_map else None,
        }
        for c in soc6_codes
    }
    meta_broad = {
        c: {
            "broad_soc": c,
            "title": spine.broad_soc_titles.get(c, c),
            "major_soc": c[:2] + "-0000",
            "emp": round(broad_emp[c]) if c in broad_emp else None,
        }
        for c in broad_codes
    }
    meta_major = {
        c: {
            "major_soc": c,
            "title": spine.major_soc_titles.get(c, c),
            "emp": round(major_emp[c]) if c in major_emp else None,
        }
        for c in major_codes
    }
    meta_isco4 = {
        c: {
            "isco08": c,
            "title": spine.isco08_titles[c],
            "isco08_2d": c[:2],
            "isco08_1d": c[:1],
            "emp": round(isco_emp_map[c]) if c in isco_emp_map else None,
        }
        for c in isco4_codes
    }
    meta_isco2 = {
        c: {
            "isco08_2d": c,
            "title": spine.isco08_2d_titles[c],
            "isco08_1d": c[:1],
            "emp": round(isco2_emp[c]) if c in isco2_emp else None,
        }
        for c in isco2_codes
    }
    meta_isco1 = {
        c: {
            "isco08_1d": c,
            "title": spine.isco08_1d_titles[c],
            "emp": round(isco1_emp[c]) if c in isco1_emp else None,
        }
        for c in isco1_codes
    }

    # 4. Era composites (pre-GenAI vs post-GenAI midrank percentiles)
    composites = {
        "soc2018": add_era_composites(soc6_codes, projected["soc2018"], MEASURES),
        "broad_soc": add_era_composites(broad_codes, projected["broad_soc"], MEASURES),
        "major_soc": add_era_composites(major_codes, projected["major_soc"], MEASURES),
        "isco08": add_era_composites(isco4_codes, projected["isco08"], MEASURES),
        "isco08_2d": add_era_composites(isco2_codes, projected["isco08_2d"], MEASURES),
        "isco08_1d": add_era_composites(isco1_codes, projected["isco08_1d"], MEASURES),
    }

    # 5. Export clean CSVs for research & inspection
    csv_specs = [
        ("panel_soc2018_detailed.csv", soc6_codes, meta_soc6, "soc2018"),
        ("panel_soc2018_broad.csv", broad_codes, meta_broad, "broad_soc"),
        ("panel_soc2018_major.csv", major_codes, meta_major, "major_soc"),
        ("panel_isco08_4digit.csv", isco4_codes, meta_isco4, "isco08"),
        ("panel_isco08_2digit.csv", isco2_codes, meta_isco2, "isco08_2d"),
        ("panel_isco08_major.csv", isco1_codes, meta_isco1, "isco08_1d"),
    ]
    for fname, codes, mrows, tax in csv_specs:
        write_panel_csv(out_csv_dir / fname, codes, mrows, projected[tax], composites[tax], MEASURES)

    # 6. Optional regional ISCO-08 1-digit comparison if regional CSV was supplied
    regional_isco_major: Dict[str, Dict[str, Dict[str, Optional[float]]]] = {}
    for rprof in regional_profiles:
        regional_isco_major[rprof] = {}
        for spec in MEASURES:
            r_scores, _ = engine.project(spec.id, raw_by_measure[spec.id], "isco08_1d", weight_profile=rprof)
            regional_isco_major[rprof][spec.id] = {c: _round_opt(r_scores.get(c)) for c in isco1_codes}

    # 7. Cross-measure & Exposure-vs-Adoption correlations
    measure_ids = [m.id for m in MEASURES]
    corr_exposure: Dict[str, Dict[str, Dict[str, Dict[str, Optional[float]]]]] = {}
    for tax in ("soc2018", "broad_soc", "isco08"):
        mat: Dict[str, Dict[str, Dict[str, Optional[float]]]] = {}
        for a in measure_ids:
            mat[a] = {}
            for b in measure_ids:
                mat[a][b] = pairwise_corr(projected[tax][a], projected[tax][b])
        corr_exposure[tax] = mat

    corr_vs_adoption = _compute_adoption_correlations(projected, composites, MEASURES)

    # 8. Write audit JSON
    audit_payload = {
        "weight_profile_soc": weight_profile,
        "weight_profile_isco": isco_w_profile,
        "weight_descriptions": {f"{t}:{p}": d for (t, p), d in weights.meta.items()},
        "aggregate_codes": aggregate_audit,
        "projections": [asdict(a) for a in audits],
    }
    out_csv_dir.mkdir(parents=True, exist_ok=True)
    (out_csv_dir / "crosswalk_audit.json").write_text(json.dumps(audit_payload, indent=2), encoding="utf-8")

    # 9. Build compact dashboard JSON
    def pack_rows(
        codes: Sequence[str],
        meta_rows: Mapping[str, Dict[str, object]],
        tax: str,
    ) -> List[Dict[str, object]]:
        out = []
        for c in codes:
            rec = dict(meta_rows[c])
            for ck, cmap in composites[tax].items():
                if cmap.get(c) is not None:
                    rec[ck] = cmap[c]
            scores_obj = {}
            for mid in measure_ids:
                v = projected[tax][mid].get(c)
                if v is not None:
                    scores_obj[mid] = round(v, 4)
            rec["scores"] = scores_obj
            out.append(rec)
        return out

    dashboard_payload: Dict[str, object] = {
        "meta": {
            "weight_profile_soc": weight_profile,
            "weight_profile_isco": isco_w_profile,
            "min_composite_indices": MIN_COMPOSITE_INDICES,
            "weight_note": (
                "SOC 2018 rollups (detailed -> broad -> major) and SOC-to-ISCO projections are weighted by "
                f"{weight_profile} (US BLS OEWS employment). Native ISCO-08 measures (Gmyrek ILO, DAIOE) are kept "
                f"un-roundtripped at ISCO-08. Era composites require at least {MIN_COMPOSITE_INDICES} constituent indices."
            ),
            "counts": {
                "soc2018_detailed": len(soc6_codes),
                "soc2018_broad": len(broad_codes),
                "soc2018_major": len(major_codes),
                "isco08_4digit": len(isco4_codes),
                "isco08_2digit": len(isco2_codes),
                "isco08_1digit": len(isco1_codes),
            },
            "measures": [
                {
                    "id": m.id,
                    "label": m.label,
                    "short_label": m.short_label,
                    "era": m.era,
                    "category": m.category,
                    "paper": m.paper,
                    "year": m.year,
                    "native_taxonomies": list(m.native_taxonomies),
                    "scale": m.scale,
                    "description": m.description,
                }
                for m in MEASURES
            ],
        },
        "major_soc": pack_rows(major_codes, meta_major, "major_soc"),
        "broad_soc": pack_rows(broad_codes, meta_broad, "broad_soc"),
        "detailed_soc": pack_rows(soc6_codes, meta_soc6, "soc2018"),
        "isco08_major": pack_rows(isco1_codes, meta_isco1, "isco08_1d"),
        "isco08_2digit": pack_rows(isco2_codes, meta_isco2, "isco08_2d"),
        "isco08": pack_rows(isco4_codes, meta_isco4, "isco08"),
        "correlations": {
            "exposure_matrix": corr_exposure,
            "exposure_vs_adoption": corr_vs_adoption,
        },
    }
    if regional_isco_major:
        dashboard_payload["regional_isco_major"] = regional_isco_major

    if write_dashboard:
        DASH_ADOPTION_DIR.mkdir(parents=True, exist_ok=True)
        out_json = DASH_ADOPTION_DIR / "exposure_panel.json"
        out_json.write_text(json.dumps(dashboard_payload, separators=(",", ":")), encoding="utf-8")

    return {"audits": audits, "corr_vs_adoption": corr_vs_adoption, "counts": dashboard_payload["meta"]["counts"],
            "aggregate_codes": aggregate_audit}


def _compute_adoption_correlations(
    projected: Mapping[str, Mapping[str, Mapping[str, float]]],
    composites: Mapping[str, Mapping[str, Mapping[str, Optional[float]]]],
    specs: Sequence[MeasureSpec],
) -> Dict[str, object]:
    """Compare exposure measures against real-world AI adoption/usage in adoption.json & networks.json."""
    out: Dict[str, object] = {}

    # Broad SOC adoption (Anthropic, OpenAI, Google ATLAS)
    ad_path = DASH_ADOPTION_DIR / "adoption.json"
    if ad_path.exists():
        ad = json.loads(ad_path.read_text(encoding="utf-8"))
        usage_broad: Dict[str, Dict[str, float]] = {
            "anth_global": {},
            "oai_global": {},
            "atlas_global": {},
            "adoption_mean_pctile": {},
        }
        for row in ad.get("occupations", []):
            code = row.get("broad_soc")
            if not code:
                continue
            for src_k, dst_k in (
                ("anth_global", "anth_global"),
                ("oai_global", "oai_global"),
                ("atlas_global", "atlas_global"),
                ("mean_pctile", "adoption_mean_pctile"),
            ):
                v = row.get(src_k)
                if v is not None:
                    usage_broad[dst_k][code] = float(v)

        broad_res: Dict[str, Dict[str, Dict[str, Optional[float]]]] = {}
        series_map: Dict[str, Mapping[str, float]] = {m.id: projected["broad_soc"][m.id] for m in specs}
        for ck in ("pre_genai_pctile", "post_genai_pctile", "all_exposure_pctile"):
            series_map[ck] = {k: v for k, v in composites["broad_soc"][ck].items() if v is not None}
        for exp_id, exp_s in series_map.items():
            broad_res[exp_id] = {u_id: pairwise_corr(exp_s, u_s) for u_id, u_s in usage_broad.items()}
        out["broad_soc"] = broad_res

    # Detailed 6-digit SOC adoption (Anthropic & OpenAI)
    net_path = DASH_ADOPTION_DIR / "networks.json"
    if net_path.exists():
        net = json.loads(net_path.read_text(encoding="utf-8"))
        usage_det: Dict[str, Dict[str, float]] = {"anth": {}, "oai": {}}
        for node in net.get("detailed", {}).get("nodes", []):
            code = node.get("id")
            if not code:
                continue
            for k in ("anth", "oai"):
                v = node.get(k)
                if v is not None:
                    usage_det[k][code] = float(v)
        det_res: Dict[str, Dict[str, Dict[str, Optional[float]]]] = {}
        series_map = {m.id: projected["soc2018"][m.id] for m in specs}
        for ck in ("pre_genai_pctile", "post_genai_pctile", "all_exposure_pctile"):
            series_map[ck] = {k: v for k, v in composites["soc2018"][ck].items() if v is not None}
        for exp_id, exp_s in series_map.items():
            det_res[exp_id] = {u_id: pairwise_corr(exp_s, u_s) for u_id, u_s in usage_det.items()}
        out["detailed_soc"] = det_res

    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Build harmonized SOC 2018 & ISCO-08 exposure panels.")
    ap.add_argument(
        "--weights",
        default=None,
        choices=["us_oews_2022", "us_oews_2021", "unweighted"],
        help="Employment weight profile (defaults to us_oews_2022 if present, else us_oews_2021).",
    )
    ap.add_argument(
        "--isco-weights",
        default=None,
        help="Optional weight profile for ISCO-08 rollups (defaults to --weights, or a region slug from --regional-isco-weights).",
    )
    ap.add_argument(
        "--regional-isco-weights",
        type=Path,
        default=None,
        help="Optional CSV with columns (region, isco08, employment) for regional ISCO-08 weighting.",
    )
    ap.add_argument("--no-dashboard", action="store_true", help="Skip writing dashboard/data/adoption/exposure_panel.json.")
    args = ap.parse_args()

    res = build_panels(
        weight_profile=args.weights,
        isco_weight_profile=args.isco_weights,
        regional_isco_csv=args.regional_isco_weights,
        write_dashboard=not args.no_dashboard,
    )

    print("Panel counts:", res["counts"])
    print("\n=== Aggregate SOC codes in source data (SOC code rule) ===")
    for a in res["aggregate_codes"] or [{"measure": "-", "taxonomy": "-", "code": "none found", "children_present": [], "action": ""}]:
        print(f"  {a['measure']:<16} {a['taxonomy']:<8} {a['code']:<9} {a['action']}  children={a['children_present']}")
    print("\n=== Crosswalk Coverage Summary (SOC 2018 detailed vs ISCO-08 4-digit) ===")
    by_pair = {(a.measure_id, a.target_taxonomy): a for a in res["audits"]}
    print(f"{'Measure':<20} {'Era':<11} {'SOC 2018':>14} {'Broad SOC':>14} {'ISCO-08':>14}  Path -> ISCO-08")
    for m in MEASURES:
        a_s = by_pair[(m.id, "soc2018")]
        a_b = by_pair[(m.id, "broad_soc")]
        a_i = by_pair[(m.id, "isco08")]
        print(
            f"{m.id:<20} {m.era:<11} "
            f"{a_s.n_target_populated:>4}/{a_s.n_target_universe:<4} ({a_s.coverage_pct:>4.1f}%) "
            f"{a_b.n_target_populated:>4}/{a_b.n_target_universe:<4} "
            f"{a_i.n_target_populated:>4}/{a_i.n_target_universe:<4} ({a_i.coverage_pct:>4.1f}%)  "
            f"{' -> '.join(a_i.path)}"
        )

    broad_ad = res["corr_vs_adoption"].get("broad_soc", {})
    if broad_ad:
        print("\n=== Spearman r vs Observed Usage (Broad SOC, n~300) ===")
        print(f"{'Measure':<22} {'Anthropic':>10} {'OpenAI':>10} {'ATLAS':>10} {'MeanAdopt':>10}")
        for key in [m.id for m in MEASURES] + ["pre_genai_pctile", "post_genai_pctile"]:
            row = broad_ad.get(key, {})
            vals = [row.get(u, {}).get("spearman") for u in ("anth_global", "oai_global", "atlas_global", "adoption_mean_pctile")]
            fmt = [f"{v:+.3f}" if v is not None else "   n/a" for v in vals]
            print(f"{key:<22} " + " ".join(f"{s:>10}" for s in fmt))


if __name__ == "__main__":
    main()
