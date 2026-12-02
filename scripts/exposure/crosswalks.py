"""Transparent, employment-weighted, future-proof occupational crosswalk engine.

Design principles
-----------------
1. Canonical civilian spines (Armed Forces excluded, matching BLS OEWS & ILO):
   - US spine: 6-digit civilian SOC 2018 (`XX-XXXX`, excluding `55-*`), rolling up
     to Broad SOC (`XX-XXX0`) and 22 Major Groups (`XX-0000`).
   - International spine: 4-digit civilian ISCO-08 (`XXXX`, excluding `0*`),
     rolling up to 2-digit Sub-Major (`XX`) and 9 Major Groups (`1`–`9`).
2. Native-first projection with strict spine filtering:
   - Measures shipping native ISCO-08 scores (ILO 2023/2025, DAIOE 2025) stay native
     at ISCO-08 without round-tripping through SOC.
   - Every projection (native and crosswalked) is filtered strictly to the canonical
     civilian spine so non-unit codes (e.g. 3-digit `0211`, `0315`) or military codes
     never leak into percentile ranks or correlations.
3. Split-weighted many-to-many crosswalks (proportional split, not IPF):
   - When source code `a` maps to `k_a` target codes, its weight is divided as
     `w_{a->b} = Emp(a) / k_a` (or `1 / k_a` on historical/O*NET ingestion steps).
4. Pluggable employment weights:
   - Uses official US BLS OEWS national employment (May 2022 if present in
     `t2_adoption_exposure/weights/national_M2022_dl.{xlsx,csv}`, else official
     May 2021 `national_May2021_dl.csv`, 140.9M civilian workers), distributing
     official BLS combined/hybrid codes via `oews_soc_mapping.csv`.
   - Clean CSV hook (`load_regional_isco_csv`) for regional ISCO-08 weights.
"""
from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Optional, Set, Tuple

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
    """Canonical civilian codebooks and hierarchy tables for SOC 2018 and ISCO-08."""

    def __init__(self, t2_dir: Path) -> None:
        self.soc2018_titles: Dict[str, str] = {}
        self.broad_soc_titles: Dict[str, str] = {}
        self.major_soc_titles: Dict[str, str] = {}
        self.soc2018_to_broad: Dict[str, str] = {}
        self.soc2018_to_major: Dict[str, str] = {}

        self.isco08_titles: Dict[str, str] = {}
        self.isco08_2d_titles: Dict[str, str] = {}
        self.isco08_1d_titles: Dict[str, str] = {}

        self._load_soc2018(t2_dir)
        self._load_isco08(t2_dir)

    def _load_soc2018(self, t2_dir: Path) -> None:
        xw_dir = t2_dir / "crosswalks"
        w_dir = t2_dir / "weights"

        # 1. Official O*NET 2019 -> SOC 2018 crosswalk (civilian only: exclude 55-xxxx military)
        for row in read_csv_rows(xw_dir / "ONET2019_to_SOC_Crosswalk_clean.csv"):
            soc = normalize_soc6(row.get("2018 SOC Code", ""))
            title = (row.get("2018 SOC Title") or "").strip()
            if soc and len(soc) == 7 and not soc.startswith("55-"):
                self.soc2018_titles.setdefault(soc, title)
                self.soc2018_to_major[soc] = soc[:2] + "-0000"

        # 2. BLS OEWS gives official broad/major titles AND exact detailed->broad parent mapping
        #    (crucial for Physicians 29-1210, whose 13 detailed codes span 29-1211..29-1218 and 29-1221..29-1229;
        #     there is no 29-1220 broad group in official SOC 2018).
        oews_det_to_broad: Dict[str, str] = {}
        oews_path = w_dir / "national_May2021_dl.csv"
        if oews_path.exists():
            cur_broad: Optional[str] = None
            for row in read_csv_rows(oews_path):
                grp = (row.get("O_GROUP") or "").strip().lower()
                code = normalize_soc6(row.get("OCC_CODE", ""))
                title = (row.get("OCC_TITLE") or "").strip()
                if code.startswith("55-"):
                    continue
                if grp == "broad" and code:
                    self.broad_soc_titles[code] = title
                    cur_broad = code
                elif grp == "major" and code:
                    self.major_soc_titles[code] = title
                    cur_broad = None
                elif grp == "detailed" and code and cur_broad:
                    oews_det_to_broad[code] = cur_broad

        # Assign official broad parent for every civilian detailed SOC 2018 code
        for soc in self.soc2018_titles:
            if soc in oews_det_to_broad:
                self.soc2018_to_broad[soc] = oews_det_to_broad[soc]
            elif soc.startswith("29-122"):
                # Official SOC 2018 Physicians (29-1210) fallback
                self.soc2018_to_broad[soc] = "29-1210"
            else:
                self.soc2018_to_broad[soc] = soc[:6] + "0"

        # 3. Fallback major titles from soc_broad.csv
        broad_csv = xw_dir / "soc_broad.csv"
        if broad_csv.exists():
            for row in read_csv_rows(broad_csv, delimiter=";"):
                code = (row.get("Code") or "").strip()
                title = (row.get("Title") or "").strip()
                if code and not code.startswith("55-"):
                    self.major_soc_titles.setdefault(code, title)

        # 4. Fill any remaining broad title (e.g. 45-3030 Fishing & Hunting Workers, omitted from OEWS)
        for soc, broad in self.soc2018_to_broad.items():
            if broad not in self.broad_soc_titles:
                self.broad_soc_titles[broad] = self.soc2018_titles.get(soc, broad)

    def _load_isco08(self, t2_dir: Path) -> None:
        isco_path = t2_dir / "crosswalks" / "ISCO-08_structure.csv"
        for row in read_csv_rows(isco_path):
            if (row.get("ISCO_version") or "").strip() != "ISCO-08":
                continue
            d1 = (row.get("major") or "").strip()
            # Exclude Armed Forces (major group 0: 0110, 0210, 0310)
            if d1 == "0":
                continue
            u4 = normalize_isco4(row.get("unit", ""))
            d2 = (row.get("sub_major") or "").strip().zfill(2)
            if u4 and not u4.startswith("0"):
                self.isco08_titles[u4] = (row.get("description") or "").strip()
            if d2 and not d2.startswith("0"):
                self.isco08_2d_titles.setdefault(d2, (row.get("sub_major_label") or "").strip())
            if d1:
                self.isco08_1d_titles.setdefault(d1, (row.get("major_label") or "").strip())

    def valid_codes(self, taxonomy: str) -> Optional[Set[str]]:
        if taxonomy == "soc2018":
            return set(self.soc2018_titles)
        if taxonomy == "broad_soc":
            return set(self.soc2018_to_broad.values())
        if taxonomy == "major_soc":
            return set(self.soc2018_to_major.values())
        if taxonomy == "isco08":
            return set(self.isco08_titles)
        if taxonomy == "isco08_2d":
            return set(self.isco08_2d_titles)
        if taxonomy == "isco08_1d":
            return set(self.isco08_1d_titles)
        return None


class WeightRegistry:
    """Stores pluggable employment weights by taxonomy and region/vintage."""

    def __init__(self) -> None:
        self._weights: Dict[Tuple[str, str], Dict[str, float]] = {}
        self.meta: Dict[Tuple[str, str], str] = {}
        self.default_us_profile: str = "us_oews_2021"

    def register(self, taxonomy: str, profile: str, weights: Dict[str, float], description: str) -> None:
        self._weights[(taxonomy, profile)] = {k: v for k, v in weights.items() if v is not None and v > 0}
        self.meta[(taxonomy, profile)] = description

    def get(self, taxonomy: str, profile: str) -> Dict[str, float]:
        if profile == "unweighted":
            return {}
        return self._weights.get((taxonomy, profile), {})

    def profiles_for(self, taxonomy: str) -> List[str]:
        return [p for (t, p) in self._weights.keys() if t == taxonomy]

    def load_us_oews_defaults(self, t2_dir: Path, spine: TaxonomySpine) -> None:
        """Load official US BLS OEWS national employment mapped cleanly to civilian SOC 2018.

        Automatically prefers May 2022 (`weights/national_M2022_dl.xlsx` or `.csv`) if present
        (last full pre-GenAI year), falling back to official May 2021 (`national_May2021_dl.csv`,
        140.9M civilian workers). Distributes official BLS OEWS combined/hybrid codes onto their
        official SOC 2018 children using BLS empirical split weights from `oews_soc_mapping.csv`.
        """
        xw_dir = t2_dir / "crosswalks"
        w_dir = t2_dir / "weights"
        soc18_valid = set(spine.soc2018_titles)

        oews_splits: Dict[str, List[Tuple[str, float]]] = defaultdict(list)
        map_path = xw_dir / "oews_soc_mapping.csv"
        if map_path.exists():
            for row in read_csv_rows(map_path):
                oc = normalize_soc6(row.get("oews_code", ""))
                sc = normalize_soc6(row.get("soc_code", ""))
                w = to_float(row.get("Weight"))
                if oc and sc in soc18_valid and w and w > 0:
                    oews_splits[oc].append((sc, w))

        # Explicit splits for BLS OEWS combined codes whose mapping table entry points to a broad/hybrid code
        extra_splits: Dict[str, List[Tuple[str, float]]] = {
            "31-1128": [("31-1121", 0.5), ("31-1122", 0.5)],
            "31-1120": [("31-1121", 0.5), ("31-1122", 0.5)],
            "25-9045": [("25-9042", 1 / 3), ("25-9043", 1 / 3), ("25-9049", 1 / 3)],
            "13-2028": [("13-2022", 0.5), ("13-2023", 0.5)],
            "13-2020": [("13-2022", 0.5), ("13-2023", 0.5)],
            "25-2052": [("25-2055", 0.5), ("25-2056", 0.5)],
            "15-1256": [("15-1252", 0.88), ("15-1253", 0.12)],  # May 2021 OEWS combined Software Devs & QA Analysts
            "15-1257": [("15-1254", 0.5), ("15-1255", 0.5)],    # May 2021 OEWS combined Web Devs & Digital Interface Designers
            "19-4099": [("19-4099", 1.0)],
            "29-2098": [("29-2099", 1.0)],
            "39-1098": [("39-1014", 0.5), ("39-1022", 0.5)],
            "41-3091": [("41-3091", 1.0)],
            "51-2090": [("51-2092", 0.83), ("51-2099", 0.17)],
        }
        for oc, pairs in extra_splits.items():
            valid_pairs = [(sc, w) for sc, w in pairs if sc in soc18_valid]
            if valid_pairs:
                oews_splits[oc] = valid_pairs

        def distribute(raw_map: Mapping[str, float]) -> Dict[str, float]:
            out: Dict[str, float] = defaultdict(float)
            for code, emp in raw_map.items():
                if not emp or emp <= 0 or code.startswith("55-"):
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

        def read_oews_file(path: Path) -> Dict[str, float]:
            rows = read_xlsx_rows(path) if path.suffix.lower() == ".xlsx" else read_csv_rows(path)
            raw: Dict[str, float] = {}
            for row in rows:
                grp = (row.get("O_GROUP") or row.get("o_group") or "").strip().lower()
                if grp != "detailed":
                    continue
                code = normalize_soc6(row.get("OCC_CODE") or row.get("occ_code") or "")
                emp = to_float(row.get("TOT_EMP") or row.get("tot_emp"))
                if code and emp and emp > 0:
                    raw[code] = emp
            return distribute(raw)

        # Load May 2021 official BLS OEWS
        p2021 = w_dir / "national_May2021_dl.csv"
        if p2021.exists():
            w21 = read_oews_file(p2021)
            self.register(
                "soc2018",
                "us_oews_2021",
                w21,
                f"Official US BLS OEWS May 2021 national employment ({len(w21)} civilian SOCs, {sum(w21.values())/1e6:.1f}M workers; pre-GenAI baseline)",
            )
            self.default_us_profile = "us_oews_2021"

        # Optional May 2022 official BLS OEWS (preferred pre-GenAI year when file is present)
        for cand in (w_dir / "national_M2022_dl.xlsx", w_dir / "national_M2022_dl.csv"):
            if cand.exists():
                w22 = read_oews_file(cand)
                self.register(
                    "soc2018",
                    "us_oews_2022",
                    w22,
                    f"Official US BLS OEWS May 2022 national employment ({len(w22)} civilian SOCs, {sum(w22.values())/1e6:.1f}M workers; pre-GenAI baseline)",
                )
                self.default_us_profile = "us_oews_2022"
                break

    def load_regional_isco_csv(self, csv_path: Path) -> List[str]:
        """Load regional ISCO-08 employment weights from a CSV (columns: region, isco08, employment)."""
        by_region: Dict[str, Dict[str, float]] = defaultdict(dict)
        for row in read_csv_rows(csv_path):
            region = (row.get("region") or "").strip()
            code = normalize_isco4(row.get("isco08") or row.get("isco08_code") or "")
            emp = to_float(row.get("employment") or row.get("emp"))
            if region and code and not code.startswith("0") and emp and emp > 0:
                by_region[region][code] = by_region[region].get(code, 0.0) + emp
        added: List[str] = []
        for region, wmap in by_region.items():
            slug = region.lower().replace(" ", "_")
            self.register("isco08", slug, wmap, f"Regional ISCO-08 employment weights: {region} ({csv_path.name})")
            added.append(slug)
        return added


class CrosswalkEngine:
    """Directed graph of occupational crosswalks with split-weighted projection."""

    def __init__(self, spine: TaxonomySpine, weights: WeightRegistry, t2_dir: Path) -> None:
        self.spine = spine
        self.weights = weights
        self.edges: Dict[Tuple[str, str], Dict[str, Set[str]]] = {}
        self._load_edges(t2_dir / "crosswalks")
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

    def _load_edges(self, xw_dir: Path) -> None:
        valid_soc18 = set(self.spine.soc2018_titles)
        valid_isco08 = set(self.spine.isco08_titles)

        # 1. O*NET-SOC 2019 -> SOC 2018 (civilian only)
        pairs_onet19_soc18: List[Tuple[str, str]] = []
        for row in read_csv_rows(xw_dir / "ONET2019_to_SOC_Crosswalk_clean.csv"):
            a = normalize_onet(row.get("O*NET-SOC 2019 Code", ""))
            b = normalize_soc6(row.get("2018 SOC Code", ""))
            if a and b in valid_soc18:
                pairs_onet19_soc18.append((a, b))
        self._add_pair_table("onetsoc2019", "soc2018", pairs_onet19_soc18, bidirectional=False)

        # 2. O*NET-SOC 2010 -> O*NET-SOC 2019
        pairs_onet10_19: List[Tuple[str, str]] = []
        for row in read_csv_rows(xw_dir / "ONET2010_to_2019_Crosswalk.csv"):
            a = normalize_onet(row.get("O*NET-SOC 2010 Code", ""))
            b = normalize_onet(row.get("O*NET-SOC 2019 Code", ""))
            if a and b and not b.startswith("55-"):
                pairs_onet10_19.append((a, b))
        self._add_pair_table("onetsoc2010", "onetsoc2019", pairs_onet10_19, bidirectional=False)

        # 3. SOC 2010 -> SOC 2018 (civilian only)
        pairs_soc10_18: List[Tuple[str, str]] = []
        for row in read_xlsx_rows(xw_dir / "soc_2010_to_2018_crosswalk_clean.xlsx"):
            a = normalize_soc6(row.get("2010 SOC Code", ""))
            b = normalize_soc6(row.get("2018 SOC Code", ""))
            if a and b in valid_soc18:
                pairs_soc10_18.append((a, b))
        self._add_pair_table("soc2010", "soc2018", pairs_soc10_18, bidirectional=False)

        # 4. ISCO-08 <-> SOC 2018 (strictly filtered to canonical civilian spines: drops 0310, 0211, 0315, 55-xxxx)
        pairs_isco_soc18: List[Tuple[str, str]] = []
        for row in read_csv_rows(xw_dir / "isco08_soc2018_crosswalk_with_titles.csv"):
            a = normalize_isco4(row.get("ISCO-08 Code", ""))
            b = normalize_soc6(row.get("2018 SOC Code", ""))
            if a in valid_isco08 and b in valid_soc18:
                pairs_isco_soc18.append((a, b))
        self._add_pair_table("isco08", "soc2018", pairs_isco_soc18, bidirectional=True)

        # 5. SOC 2018 -> Broad SOC and Major SOC
        self._add_pair_table("soc2018", "broad_soc", self.spine.soc2018_to_broad.items(), bidirectional=False)
        self._add_pair_table("soc2018", "major_soc", self.spine.soc2018_to_major.items(), bidirectional=False)

        # 6. ISCO-08 4-digit -> 2-digit and 1-digit
        self._add_pair_table("isco08", "isco08_2d", ((c, c[:2]) for c in valid_isco08), bidirectional=False)
        self._add_pair_table("isco08", "isco08_1d", ((c, c[:1]) for c in valid_isco08), bidirectional=False)

    def _register_us_derived_isco_weights(self) -> None:
        """Project US SOC 2018 employment onto civilian ISCO-08 via split weights (Emp(s)/k_s)."""
        edge_map = self.edges.get(("soc2018", "isco08"), {})
        for profile in self.weights.profiles_for("soc2018"):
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
                f"ISCO-08 employment proxy split-projected from {profile} (proportional split, not IPF)",
            )

    def find_path(self, src_tax: str, dst_tax: str) -> List[str]:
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
            if not targets and src_tax == "onetsoc2019" and dst_tax == "soc2018":
                cand = normalize_soc6(s_code)
                if cand in self.spine.soc2018_titles:
                    targets = {cand}
            if not targets:
                unmatched.append(s_code)
                continue
            base_w = src_weights.get(s_code, 0.0) if use_weights else 1.0
            split_w = (base_w / len(targets)) if base_w > 0 else 0.0
            for t_code in targets:
                if split_w > 0:
                    num[t_code] += split_w * val
                    den[t_code] += split_w

        # Unweighted fallback for any target receiving only zero-employment sources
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
        weight_profile: str = "us_oews_2021",
    ) -> Tuple[Dict[str, float], ProjectionAudit]:
        if target_taxonomy in scores_by_taxonomy:
            src_tax = target_taxonomy
            cur_scores = {k: v for k, v in scores_by_taxonomy[src_tax].items() if v is not None}
            path = [src_tax]
            w_desc = "native"
            unmatched: List[str] = []
        else:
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

        # Always filter output strictly to the canonical civilian spine (native AND crosswalked)
        valid_spine = self.spine.valid_codes(target_taxonomy)
        if valid_spine is not None:
            dropped = [k for k in cur_scores if k not in valid_spine]
            if dropped:
                unmatched = list(unmatched) + dropped
            cur_scores = {k: v for k, v in cur_scores.items() if k in valid_spine}

        universe_size = len(valid_spine) if valid_spine is not None else 0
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
            unmatched_source_sample=sorted(set(unmatched))[:8],
        )
        return cur_scores, audit
