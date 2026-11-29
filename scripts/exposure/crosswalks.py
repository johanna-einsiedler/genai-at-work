"""Transparent, employment-weighted, future-proof occupational crosswalk engine.

Design principles
-----------------
1. Canonical spines:
   - US spine: 6-digit SOC 2018 (`XX-XXXX`), rolling up to Broad SOC (`XX-XXX0`)
     and Major Group (`XX-0000`).
   - International spine: 4-digit ISCO-08 (`XXXX`), rolling up to 2-digit
     Sub-Major (`XX`) and 1-digit Major (`X`).
2. Native-first projection:
   - If a measure already ships native scores in the target taxonomy (e.g.
     Gmyrek ILO in ISCO-08, DAIOE in both SOC 2018 and ISCO-08), never
     round-trip it through another taxonomy.
3. Split-weighted many-to-many crosswalks:
   - When source code `a` maps to `k_a` target codes, its weight is split as
     `w_{a->b} = emp(a) / k_a` so high-multiplicity codes do not dominate
     target averages.
4. Pluggable regional employment weights:
   - US BLS OEWS weights (`us_oews_2023`, `us_oews_2021`) for SOC 2018, plus
     an `unweighted` option for sensitivity checks, and a clean CSV hook for
     regional ISCO-08 employment weights (e.g., ILOSTAT for LatAm, Africa,
     MENA, Asia, Europe, Global).
5. No coarse-to-fine broadcasting:
   - Crosswalk edges only move horizontally (between detailed classifications)
     or upward (detailed -> broad -> major).
"""
from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from .readers import read_csv_rows, read_xlsx_rows, to_float


def normalize_soc6(code: str) -> str:
    """Normalize a 6-digit SOC code to 'XX-XXXX'."""
    s = str(code or "").strip()
    if len(s) >= 7 and s[2] == "-":
        return s[:7]
    if len(s) == 6 and s.isdigit():
        return f"{s[:2]}-{s[2:]}"
    return s


def normalize_onet(code: str) -> str:
    """Normalize an O*NET-SOC 8-digit code to 'XX-XXXX.XX'."""
    s = str(code or "").strip()
    if len(s) == 7 and s[2] == "-":
        return f"{s}.00"
    return s


def normalize_isco4(code: str) -> str:
    """Normalize a 4-digit ISCO-08 unit code to zero-padded 'XXXX'."""
    s = str(code or "").strip()
    if not s:
        return ""
    if s.endswith(".0"):
        s = s[:-2]
    digits = "".join(ch for ch in s if ch.isdigit())
    if not digits:
        return s
    return digits.zfill(4)


@dataclass
class ProjectionAudit:
    measure_id: str
    source_taxonomy: str
    target_taxonomy: str
    path: List[str]
    weighting: str
    n_source_valid: int
    n_target_populated: int
    n_target_universe: int
    coverage_pct: float
    unmatched_source_count: int = 0
    unmatched_source_sample: List[str] = field(default_factory=list)


class TaxonomySpine:
    """Canonical codebooks and hierarchy tables for SOC 2018 and ISCO-08."""

    def __init__(self, onet_data_dir: Path) -> None:
        self.soc2018_titles: Dict[str, str] = {}
        self.broad_soc_titles: Dict[str, str] = {}
        self.major_soc_titles: Dict[str, str] = {}
        self.soc2018_to_broad: Dict[str, str] = {}
        self.soc2018_to_major: Dict[str, str] = {}

        self.isco08_titles: Dict[str, str] = {}
        self.isco08_2d_titles: Dict[str, str] = {}
        self.isco08_1d_titles: Dict[str, str] = {}

        self._load_soc2018(onet_data_dir)
        self._load_isco08(onet_data_dir)

    def _load_soc2018(self, data_dir: Path) -> None:
        # 1. Official O*NET 2019 -> SOC 2018 crosswalk gives all 867 SOC 2018 codes
        xw_path = data_dir / "ONET2019_to_SOC_Crosswalk_clean.csv"
        for row in read_csv_rows(xw_path):
            soc = normalize_soc6(row.get("2018 SOC Code", ""))
            title = (row.get("2018 SOC Title") or "").strip()
            if soc and len(soc) == 7:
                self.soc2018_titles.setdefault(soc, title)
                self.soc2018_to_broad[soc] = soc[:6] + "0"
                self.soc2018_to_major[soc] = soc[:2] + "-0000"

        # 2. BLS May 2021 OEWS gives official broad & major titles
        #    (Do not add OEWS-only hybrid detailed codes like 15-1256 that are outside official SOC 2018.)
        oews_path = data_dir / "GPTs-are-GPTs-main" / "data" / "national_May2021_dl.csv"
        if oews_path.exists():
            for row in read_csv_rows(oews_path):
                grp = (row.get("O_GROUP") or "").strip().lower()
                code = normalize_soc6(row.get("OCC_CODE", ""))
                title = (row.get("OCC_TITLE") or "").strip()
                if grp == "broad" and code:
                    self.broad_soc_titles[code] = title
                elif grp == "major" and code:
                    self.major_soc_titles[code] = title

        # 3. Fallback major titles from soc_broad.csv
        broad_csv = data_dir / "soc_broad.csv"
        if broad_csv.exists():
            for row in read_csv_rows(broad_csv, delimiter=";"):
                code = (row.get("Code") or "").strip()
                title = (row.get("Title") or "").strip()
                if code:
                    self.major_soc_titles.setdefault(code, title)

        # 4. Fill any broad title missing from OEWS (e.g. military 55-xxxx) using first child title
        for soc, broad in self.soc2018_to_broad.items():
            if broad not in self.broad_soc_titles:
                self.broad_soc_titles[broad] = self.soc2018_titles.get(soc, broad)

    def _load_isco08(self, data_dir: Path) -> None:
        isco_path = data_dir / "ISCO-08_structure.csv"
        for row in read_csv_rows(isco_path):
            if (row.get("ISCO_version") or "").strip() != "ISCO-08":
                continue
            u4 = normalize_isco4(row.get("unit", ""))
            d2 = (row.get("sub_major") or "").strip().zfill(2)
            d1 = (row.get("major") or "").strip()
            if u4:
                self.isco08_titles[u4] = (row.get("description") or "").strip()
            if d2:
                self.isco08_2d_titles.setdefault(d2, (row.get("sub_major_label") or "").strip())
            if d1:
                self.isco08_1d_titles.setdefault(d1, (row.get("major_label") or "").strip())


class WeightRegistry:
    """Stores pluggable employment weights by taxonomy and region/vintage."""

    def __init__(self) -> None:
        # weights[(taxonomy, profile_name)] = {code: employment_float}
        self._weights: Dict[Tuple[str, str], Dict[str, float]] = {}
        self.meta: Dict[Tuple[str, str], str] = {}

    def register(self, taxonomy: str, profile: str, weights: Dict[str, float], description: str) -> None:
        self._weights[(taxonomy, profile)] = {k: v for k, v in weights.items() if v is not None and v > 0}
        self.meta[(taxonomy, profile)] = description

    def get(self, taxonomy: str, profile: str) -> Dict[str, float]:
        if profile == "unweighted":
            return {}
        return self._weights.get((taxonomy, profile), {})

    def profiles_for(self, taxonomy: str) -> List[str]:
        return [p for (t, p) in self._weights.keys() if t == taxonomy]

    def load_us_oews_defaults(self, onet_data_dir: Path, exposure_data_dir: Path) -> None:
        """Load US BLS OEWS 2021 and OEWS 2023 mapped cleanly onto official SOC 2018 codes.

        BLS OEWS reports ~12 combined/hybrid occupation codes (e.g. 31-1128 Home Health &
        Personal Care Aides = 4.27M workers) rather than separate SOC 2018 codes. We split
        those hybrid codes onto their official SOC 2018 children using BLS empirical weights
        from `oews_soc_mapping.csv` (and equal splits for the remaining 4 OEWS combined codes),
        so no major civilian occupations are silently dropped from employment-weighted rollups.
        """
        # Official SOC 2018 code universe
        soc18_valid: Set[str] = set()
        for row in read_csv_rows(onet_data_dir / "ONET2019_to_SOC_Crosswalk_clean.csv"):
            c = normalize_soc6(row.get("2018 SOC Code", ""))
            if c and len(c) == 7:
                soc18_valid.add(c)

        # Load BLS OEWS -> SOC 2018 hybrid split weights
        oews_splits: Dict[str, List[Tuple[str, float]]] = defaultdict(list)
        map_path = exposure_data_dir / "Sam_Manning" / "data" / "intermediate" / "mappings" / "oews_soc_mapping.csv"
        if map_path.exists():
            for row in read_csv_rows(map_path):
                oc = normalize_soc6(row.get("oews_code", ""))
                sc = normalize_soc6(row.get("soc_code", ""))
                w = to_float(row.get("Weight"))
                if oc and sc in soc18_valid and w and w > 0:
                    oews_splits[oc].append((sc, w))

        # Explicit splits for the 4 OEWS combined codes whose mapping table entry points to a broad/hybrid code
        extra_splits: Dict[str, List[Tuple[str, float]]] = {
            "31-1128": [("31-1121", 0.5), ("31-1122", 0.5)],
            "31-1120": [("31-1121", 0.5), ("31-1122", 0.5)],
            "25-9045": [("25-9042", 1 / 3), ("25-9043", 1 / 3), ("25-9049", 1 / 3)],
            "13-2028": [("13-2022", 0.5), ("13-2023", 0.5)],
            "13-2020": [("13-2022", 0.5), ("13-2023", 0.5)],
            "25-2052": [("25-2055", 0.5), ("25-2056", 0.5)],
        }
        for oc, pairs in extra_splits.items():
            oews_splits[oc] = pairs

        def distribute(raw_map: Mapping[str, float]) -> Dict[str, float]:
            out: Dict[str, float] = defaultdict(float)
            for code, emp in raw_map.items():
                if not emp or emp <= 0:
                    continue
                if code in soc18_valid:
                    out[code] += emp
                else:
                    splits = oews_splits.get(code) or oews_splits.get(code[:6] + "0")
                    if splits:
                        tot_w = sum(w for _, w in splits) or 1.0
                        for sc, w in splits:
                            out[sc] += emp * (w / tot_w)
            return dict(out)

        raw_2021: Dict[str, float] = {}
        p2021 = onet_data_dir / "GPTs-are-GPTs-main" / "data" / "national_May2021_dl.csv"
        if p2021.exists():
            for row in read_csv_rows(p2021):
                if (row.get("O_GROUP") or "").strip().lower() == "detailed":
                    code = normalize_soc6(row.get("OCC_CODE", ""))
                    emp = to_float(row.get("TOT_EMP"))
                    if code and emp and emp > 0:
                        raw_2021[code] = emp
        oews_2021 = distribute(raw_2021)
        self.register("soc2018", "us_oews_2021", oews_2021, "US BLS OEWS May 2021 national employment mapped to SOC 2018")

        raw_2023: Dict[str, float] = defaultdict(float)
        p2023 = (
            exposure_data_dir
            / "Sam_Manning"
            / "data"
            / "intermediate"
            / "geographic_analysis"
            / "state_occupation_employment.csv"
        )
        if p2023.exists():
            for row in read_csv_rows(p2023):
                code = normalize_soc6(row.get("occupation_code", ""))
                emp = to_float(row.get("total_employment"))
                if code and emp and emp > 0:
                    raw_2023[code] += emp
        oews_2023 = distribute(raw_2023)
        merged_2023 = dict(oews_2021)
        merged_2023.update(oews_2023)
        self.register(
            "soc2018",
            "us_oews_2023",
            merged_2023,
            f"US BLS OEWS 2023 ({len(oews_2023)} SOCs w/ hybrid splits) + May 2021 fallback ({len(merged_2023)} total SOCs)",
        )

    def load_regional_isco_csv(self, csv_path: Path) -> List[str]:
        """Load regional ISCO-08 employment weights from a CSV.

        Expected columns: `region`, `isco08` (or `isco08_code`), `employment` (or `emp`).
        Each unique `region` is registered as `isco_region_<slug>`.
        """
        by_region: Dict[str, Dict[str, float]] = defaultdict(dict)
        for row in read_csv_rows(csv_path):
            region = (row.get("region") or "").strip()
            code = normalize_isco4(row.get("isco08") or row.get("isco08_code") or "")
            emp = to_float(row.get("employment") or row.get("emp"))
            if region and code and emp and emp > 0:
                by_region[region][code] = by_region[region].get(code, 0.0) + emp
        added: List[str] = []
        for region, wmap in by_region.items():
            slug = region.lower().replace(" ", "_")
            self.register("isco08", slug, wmap, f"Regional ISCO-08 employment weights: {region} ({csv_path.name})")
            added.append(slug)
        return added


class CrosswalkEngine:
    """Directed graph of occupational crosswalks with split-weighted projection."""

    def __init__(self, spine: TaxonomySpine, weights: WeightRegistry, onet_data_dir: Path) -> None:
        self.spine = spine
        self.weights = weights
        # edges[(src_tax, dst_tax)] = {src_code: set(dst_codes)}
        self.edges: Dict[Tuple[str, str], Dict[str, Set[str]]] = {}
        self._load_edges(onet_data_dir)
        self._register_us_derived_isco_weights()

    def _add_pair_table(
        self,
        src_tax: str,
        dst_tax: str,
        pairs: Iterable[Tuple[str, str]],
        bidirectional: bool = False,
    ) -> None:
        fwd: Dict[str, Set[str]] = defaultdict(set)
        rev: Dict[str, Set[str]] = defaultdict(set)
        for a, b in pairs:
            if a and b:
                fwd[a].add(b)
                if bidirectional:
                    rev[b].add(a)
        self.edges[(src_tax, dst_tax)] = dict(fwd)
        if bidirectional:
            self.edges[(dst_tax, src_tax)] = dict(rev)

    def _load_edges(self, data_dir: Path) -> None:
        # 1. O*NET-SOC 2019 -> SOC 2018 (strictly many-to-1)
        pairs_onet19_soc18: List[Tuple[str, str]] = []
        for row in read_csv_rows(data_dir / "ONET2019_to_SOC_Crosswalk_clean.csv"):
            a = normalize_onet(row.get("O*NET-SOC 2019 Code", ""))
            b = normalize_soc6(row.get("2018 SOC Code", ""))
            if a and b:
                pairs_onet19_soc18.append((a, b))
        self._add_pair_table("onetsoc2019", "soc2018", pairs_onet19_soc18, bidirectional=False)

        # 2. O*NET-SOC 2010 -> O*NET-SOC 2019
        pairs_onet10_19: List[Tuple[str, str]] = []
        for row in read_csv_rows(data_dir / "ONET2010_to_2019_Crosswalk.csv"):
            a = normalize_onet(row.get("O*NET-SOC 2010 Code", ""))
            b = normalize_onet(row.get("O*NET-SOC 2019 Code", ""))
            if a and b:
                pairs_onet10_19.append((a, b))
        self._add_pair_table("onetsoc2010", "onetsoc2019", pairs_onet10_19, bidirectional=False)

        # 3. SOC 2010 -> SOC 2018
        pairs_soc10_18: List[Tuple[str, str]] = []
        for row in read_xlsx_rows(data_dir / "soc_2010_to_2018_crosswalk_clean.xlsx"):
            a = normalize_soc6(row.get("2010 SOC Code", ""))
            b = normalize_soc6(row.get("2018 SOC Code", ""))
            if a and b:
                pairs_soc10_18.append((a, b))
        self._add_pair_table("soc2010", "soc2018", pairs_soc10_18, bidirectional=False)

        # 4. ISCO-08 <-> SOC 2018 (bidirectional many-to-many)
        pairs_isco_soc18: List[Tuple[str, str]] = []
        for row in read_csv_rows(data_dir / "isco08_soc2018_crosswalk_with_titles.csv"):
            a = normalize_isco4(row.get("ISCO-08 Code", ""))
            b = normalize_soc6(row.get("2018 SOC Code", ""))
            if a and b:
                pairs_isco_soc18.append((a, b))
        self._add_pair_table("isco08", "soc2018", pairs_isco_soc18, bidirectional=True)

        # 5. SOC 2018 -> Broad SOC and Major SOC (strictly many-to-1)
        self._add_pair_table("soc2018", "broad_soc", self.spine.soc2018_to_broad.items(), bidirectional=False)
        self._add_pair_table("soc2018", "major_soc", self.spine.soc2018_to_major.items(), bidirectional=False)

        # 6. ISCO-08 4-digit -> 2-digit and 1-digit (strictly many-to-1)
        self._add_pair_table(
            "isco08", "isco08_2d", ((c, c[:2]) for c in self.spine.isco08_titles), bidirectional=False
        )
        self._add_pair_table(
            "isco08", "isco08_1d", ((c, c[:1]) for c in self.spine.isco08_titles), bidirectional=False
        )

    def _register_us_derived_isco_weights(self) -> None:
        """Project US SOC 2018 employment onto ISCO-08 via split weights as a default baseline."""
        edge_map = self.edges.get(("soc2018", "isco08"), {})
        for profile in ("us_oews_2023", "us_oews_2021"):
            soc_w = self.weights.get("soc2018", profile)
            if not soc_w:
                continue
            isco_w: Dict[str, float] = defaultdict(float)
            for soc, emp in soc_w.items():
                targets = edge_map.get(soc)
                if not targets:
                    continue
                share = emp / len(targets)
                for isco in targets:
                    isco_w[isco] += share
            self.weights.register(
                "isco08",
                profile,
                dict(isco_w),
                f"ISCO-08 employment proxy split-projected from {profile} (US labor-market structure)",
            )

    def find_path(self, src_tax: str, dst_tax: str) -> List[str]:
        """BFS shortest path in the directed crosswalk graph."""
        if src_tax == dst_tax:
            return [src_tax]
        q: deque[List[str]] = deque([[src_tax]])
        seen: Set[str] = {src_tax}
        while q:
            path = q.popleft()
            cur = path[-1]
            for (u, v) in self.edges.keys():
                if u == cur and v not in seen:
                    nxt = path + [v]
                    if v == dst_tax:
                        return nxt
                    seen.add(v)
                    q.append(nxt)
        raise ValueError(f"No crosswalk path from '{src_tax}' to '{dst_tax}'")

    def _step_project(
        self,
        scores: Mapping[str, float],
        src_tax: str,
        dst_tax: str,
        weight_profile: str,
    ) -> Tuple[Dict[str, float], List[str], str]:
        """Project scores across a single directed edge src_tax -> dst_tax using split weights."""
        edge_map = self.edges[(src_tax, dst_tax)]
        src_weights = self.weights.get(src_tax, weight_profile)
        use_weights = bool(src_weights) and weight_profile != "unweighted"

        num: Dict[str, float] = defaultdict(float)
        den: Dict[str, float] = defaultdict(float)
        unmatched: List[str] = []

        for s_code, val in scores.items():
            if val is None:
                continue
            targets = edge_map.get(s_code)
            # Graceful fallback for newer O*NET 30.0 sub-codes (e.g. Teeselink): XX-XXXX.XX -> XX-XXXX
            if not targets and src_tax == "onetsoc2019" and dst_tax == "soc2018":
                cand = normalize_soc6(s_code)
                if cand in self.spine.soc2018_titles:
                    targets = {cand}
            if not targets:
                unmatched.append(s_code)
                continue
            base_w = src_weights.get(s_code, 0.0) if use_weights else 1.0
            # If employment is missing for a specific code (e.g. military), fall back to small/unweighted only if no weighted peers exist
            split_w = (base_w / len(targets)) if base_w > 0 else 0.0
            for t_code in targets:
                if split_w > 0:
                    num[t_code] += split_w * val
                    den[t_code] += split_w

        # Second pass: for any target that received ONLY zero-employment sources (e.g. military), take unweighted mean
        unw_num: Dict[str, float] = defaultdict(float)
        unw_den: Dict[str, float] = defaultdict(float)
        for s_code, val in scores.items():
            if val is None:
                continue
            targets = edge_map.get(s_code)
            if not targets and src_tax == "onetsoc2019" and dst_tax == "soc2018":
                cand = normalize_soc6(s_code)
                if cand in self.spine.soc2018_titles:
                    targets = {cand}
            if not targets:
                continue
            for t_code in targets:
                if den.get(t_code, 0.0) == 0.0:
                    unw_num[t_code] += val / len(targets)
                    unw_den[t_code] += 1.0 / len(targets)

        out: Dict[str, float] = {}
        for t_code, d in den.items():
            if d > 0:
                out[t_code] = num[t_code] / d
        for t_code, d in unw_den.items():
            if t_code not in out and d > 0:
                out[t_code] = unw_num[t_code] / d

        w_label = f"{weight_profile}_split" if use_weights else "unweighted_split"
        return out, unmatched, w_label

    def project(
        self,
        measure_id: str,
        scores_by_taxonomy: Mapping[str, Mapping[str, float]],
        target_taxonomy: str,
        weight_profile: str = "us_oews_2023",
    ) -> Tuple[Dict[str, float], ProjectionAudit]:
        """Project a measure to target_taxonomy, preferring native scores if available."""
        # 1. Native-first: if the measure already provides target_taxonomy, use it directly
        #    filtered strictly to the canonical spine so non-unit/spurious codes never leak into ranks.
        if target_taxonomy in scores_by_taxonomy:
            src_tax = target_taxonomy
            valid_spine = (
                set(self.spine.soc2018_titles) if target_taxonomy == "soc2018"
                else set(self.spine.isco08_titles) if target_taxonomy == "isco08"
                else None
            )
            cur_scores = {}
            unmatched = []
            for k, v in scores_by_taxonomy[src_tax].items():
                if v is None:
                    continue
                if valid_spine is not None and k not in valid_spine:
                    unmatched.append(k)
                else:
                    cur_scores[k] = v
            path = [src_tax]
            w_desc = "native"
        else:
            # Pick the source taxonomy with the shortest path to target_taxonomy
            best_src = min(
                scores_by_taxonomy.keys(),
                key=lambda s: len(self.find_path(s, target_taxonomy)),
            )
            path = self.find_path(best_src, target_taxonomy)
            src_tax = best_src
            cur_scores = {k: v for k, v in scores_by_taxonomy[src_tax].items() if v is not None}
            step_labels: List[str] = []
            unmatched = []
            for u, v in zip(path[:-1], path[1:]):
                cur_scores, step_unm, w_lbl = self._step_project(cur_scores, u, v, weight_profile)
                step_labels.append(f"{u}->{v}({w_lbl})")
                if u == src_tax:
                    unmatched = step_unm
            w_desc = " -> ".join(step_labels)

        universe_size = self._universe_size(target_taxonomy)
        n_src = sum(1 for v in scores_by_taxonomy[src_tax].values() if v is not None)
        n_tgt = len(cur_scores)
        audit = ProjectionAudit(
            measure_id=measure_id,
            source_taxonomy=src_tax,
            target_taxonomy=target_taxonomy,
            path=path,
            weighting=w_desc,
            n_source_valid=n_src,
            n_target_populated=n_tgt,
            n_target_universe=universe_size,
            coverage_pct=round(100.0 * n_tgt / universe_size, 1) if universe_size else 0.0,
            unmatched_source_count=len(unmatched),
            unmatched_source_sample=sorted(unmatched)[:8],
        )
        return cur_scores, audit

    def _universe_size(self, taxonomy: str) -> int:
        if taxonomy == "soc2018":
            return len(self.spine.soc2018_titles)
        if taxonomy == "broad_soc":
            return len(set(self.spine.soc2018_to_broad.values()))
        if taxonomy == "major_soc":
            return len(set(self.spine.soc2018_to_major.values()))
        if taxonomy == "isco08":
            return len(self.spine.isco08_titles)
        if taxonomy == "isco08_2d":
            return len(self.spine.isco08_2d_titles)
        if taxonomy == "isco08_1d":
            return len(self.spine.isco08_1d_titles)
        return 0
