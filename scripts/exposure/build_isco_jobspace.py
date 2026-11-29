#!/usr/bin/env python3
"""Build a native ISCO-08 occupation similarity network (Jobspace) from ESCO v1.1.1,
following Mealy, del Rio-Chanona & Farmer (2018).

Pipeline (pure Python stdlib):
  1. Map 3,007 ESCO occupations -> 4-digit ISCO-08 unit groups (`occupations.csv`).
  2. Aggregate 123,788 ESCO occupation-skill relations (`essential`=1.0, `optional`=0.5)
     to 4-digit ISCO-08 skill profiles.
  3. Apply IDF weighting and compute pairwise cosine similarity across all ISCO-08 unit groups.
  4. Extract the Maximum Spanning Tree (MST) backbone + top similarity edges (~2.2 edges/node)
     to preserve both global connectivity and local cluster structure.
  5. Run deterministic force-directed layout (Fruchterman-Reingold, seeded by ISCO major group)
     and normalize coordinates to [0.04, 0.96].
  6. Export `dashboard/data/adoption/network_isco08.json`.
"""
from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Set, Tuple

from .crosswalks import TaxonomySpine, WeightRegistry, normalize_isco4
from .readers import read_csv_rows

ROOT = Path(__file__).resolve().parents[2]
ESCO_DIR = ROOT / "t2_exposure_measures" / "exposure" / "data" / "ESCO"
ONET_DATA_DIR = ROOT / "t2_exposure_measures" / "ONET_networks" / "data"
EXP_DATA_DIR = ROOT / "t2_exposure_measures" / "exposure" / "data"
OUT_PATH = ROOT / "dashboard" / "data" / "adoption" / "network_isco08.json"


def build_isco_jobspace() -> Dict[str, object]:
    spine = TaxonomySpine(ONET_DATA_DIR)

    # 1. ESCO occupation ID -> 4-digit ISCO-08 code
    occ_to_isco: Dict[str, str] = {}
    isco_occ_counts: Dict[str, int] = defaultdict(int)
    for row in read_csv_rows(ESCO_DIR / "occupations.csv"):
        oid = (row.get("ID") or "").strip()
        isco = normalize_isco4(row.get("ISCOGROUPCODE") or "")
        if oid and isco and len(isco) == 4:
            occ_to_isco[oid] = isco
            isco_occ_counts[isco] += 1

    # 2. Aggregate ESCO skills -> ISCO-08 skill vectors (essential=1.0, optional=0.5)
    raw_vecs: Dict[str, Dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for row in read_csv_rows(ESCO_DIR / "occupation_skill_relations.csv"):
        oid = (row.get("OCCUPATIONID") or "").strip()
        sid = (row.get("SKILLID") or "").strip()
        rel = (row.get("RELATIONTYPE") or "").strip().lower()
        isco = occ_to_isco.get(oid)
        if not isco or not sid:
            continue
        w = 1.0 if rel == "essential" else 0.5
        raw_vecs[isco][sid] += w

    # Normalize each ISCO's raw skill frequency by number of ESCO occupations in that ISCO
    iscos = sorted(k for k in raw_vecs.keys() if k in spine.isco08_titles and not k.startswith("0"))
    n_docs = len(iscos)
    df: Dict[str, int] = defaultdict(int)
    for isco in iscos:
        n_o = isco_occ_counts[isco] or 1
        for sid in list(raw_vecs[isco].keys()):
            raw_vecs[isco][sid] /= n_o
            df[sid] += 1

    # 3. TF-IDF + L2 normalization
    tfidf: Dict[str, Dict[str, float]] = {}
    for isco in iscos:
        vec = {sid: tf * math.log((n_docs + 1.0) / (df[sid] + 1.0) + 1.0) for sid, tf in raw_vecs[isco].items()}
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        tfidf[isco] = {sid: v / norm for sid, v in vec.items()}

    # 4. Pairwise cosine similarity (using inverted index for speed)
    inv: Dict[str, List[Tuple[int, float]]] = defaultdict(list)
    for i, isco in enumerate(iscos):
        for sid, val in tfidf[isco].items():
            inv[sid].append((i, val))

    dots: Dict[Tuple[int, int], float] = defaultdict(float)
    for postings in inv.values():
        m = len(postings)
        if m < 2 or m > 350:
            continue
        for a in range(m):
            ia, va = postings[a]
            for b in range(a + 1, m):
                ib, vb = postings[b]
                key = (ia, ib) if ia < ib else (ib, ia)
                dots[key] += va * vb

    # Sort all edges by descending similarity
    all_edges = sorted(((w, i, j) for (i, j), w in dots.items() if w > 0.01), reverse=True)

    # 5. Maximum Spanning Tree (Kruskal) + top extra edges for local clustering
    parent = list(range(n_docs))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    mst_edges: List[Tuple[int, int, float]] = []
    mst_set: Set[Tuple[int, int]] = set()
    for w, i, j in all_edges:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj
            mst_edges.append((i, j, w))
            mst_set.add((i, j))
            if len(mst_edges) == n_docs - 1:
                break

    # Add strongest non-MST edges up to ~2.1x node count (capped at 4 extra per node)
    deg = defaultdict(int)
    for i, j, _ in mst_edges:
        deg[i] += 1
        deg[j] += 1

    extra_edges: List[Tuple[int, int, float]] = []
    target_extra = int(n_docs * 1.15)
    for w, i, j in all_edges:
        if (i, j) in mst_set:
            continue
        if w < 0.22 or len(extra_edges) >= target_extra:
            break
        if deg[i] < 7 and deg[j] < 7:
            extra_edges.append((i, j, w))
            deg[i] += 1
            deg[j] += 1

    edges = mst_edges + extra_edges

    # 6. Deterministic Fruchterman-Reingold layout seeded by ISCO 1-digit major group
    major_order = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    pos_x = [0.0] * n_docs
    pos_y = [0.0] * n_docs
    by_maj = defaultdict(list)
    for i, isco in enumerate(iscos):
        by_maj[isco[0]].append(i)

    for mi, mkey in enumerate(major_order):
        ang0 = 2.0 * math.pi * mi / len(major_order)
        members = by_maj.get(mkey, [])
        for k, idx in enumerate(members):
            r = 0.55 + 0.35 * ((k % 7) / 6.0)
            a = ang0 + (k - len(members) / 2.0) * 0.012
            pos_x[idx] = r * math.cos(a)
            pos_y[idx] = r * math.sin(a)

    area = 4.0
    k_opt = math.sqrt(area / n_docs) * 0.92
    k2 = k_opt * k_opt

    n_iter = 180
    for it in range(n_iter):
        temp = 0.18 * (1.0 - it / n_iter) ** 1.3 + 0.004
        dx = [0.0] * n_docs
        dy = [0.0] * n_docs

        # Pairwise repulsion
        for i in range(n_docs):
            xi, yi = pos_x[i], pos_y[i]
            for j in range(i + 1, n_docs):
                vx = xi - pos_x[j]
                vy = yi - pos_y[j]
                dist2 = vx * vx + vy * vy + 1e-6
                f = k2 / dist2
                fx = vx * f
                fy = vy * f
                dx[i] += fx
                dy[i] += fy
                dx[j] -= fx
                dy[j] -= fy

        # Edge attraction (MST weighted slightly higher than extra edges)
        for idx_e, (i, j, w) in enumerate(edges):
            vx = pos_x[i] - pos_x[j]
            vy = pos_y[i] - pos_y[j]
            dist = math.sqrt(vx * vx + vy * vy + 1e-6)
            mult = (1.1 + 1.8 * w) if idx_e < len(mst_edges) else (0.5 + 1.1 * w)
            f = (dist * dist / k_opt) * mult * 0.35
            fx = (vx / dist) * f
            fy = (vy / dist) * f
            dx[i] -= fx
            dy[i] -= fy
            dx[j] += fx
            dy[j] += fy

        # Gentle gravity toward center
        for i in range(n_docs):
            dx[i] -= pos_x[i] * 0.06
            dy[i] -= pos_y[i] * 0.06
            disp = math.sqrt(dx[i] * dx[i] + dy[i] * dy[i]) + 1e-9
            step = min(disp, temp)
            pos_x[i] += (dx[i] / disp) * step
            pos_y[i] += (dy[i] / disp) * step

    # Normalize coordinates to [0.04, 0.96]
    min_x, max_x = min(pos_x), max(pos_x)
    min_y, max_y = min(pos_y), max(pos_y)
    span_x = (max_x - min_x) or 1.0
    span_y = (max_y - min_y) or 1.0

    # Attach US-derived ISCO employment proxy for optional node sizing
    weights = WeightRegistry()
    weights.load_us_oews_defaults(ONET_DATA_DIR, EXP_DATA_DIR)

    nodes = []
    for i, isco in enumerate(iscos):
        d1 = isco[0]
        nodes.append({
            "id": isco,
            "t": spine.isco08_titles.get(isco, isco),
            "m": d1,
            "c": spine.isco08_1d_titles.get(d1, d1),
            "x": round(0.04 + 0.92 * (pos_x[i] - min_x) / span_x, 4),
            "y": round(0.04 + 0.92 * (pos_y[i] - min_y) / span_y, 4),
            "n_esco": isco_occ_counts[isco],
        })

    edge_list = [[iscos[i], iscos[j], round(w, 3)] for i, j, w in edges]

    payload = {
        "meta": {
            "method": "Native ESCO v1.1.1 -> ISCO-08 TF-IDF skill-similarity Maximum Spanning Tree + top edges (Mealy, del Rio-Chanona & Farmer 2018)",
            "source": "ESCO v1.1.1 (3,007 occupations, 123,788 occupation-skill links)",
            "n_nodes": len(nodes),
            "n_edges": len(edge_list),
            "n_mst_edges": len(mst_edges),
        },
        "nodes": nodes,
        "edges": edge_list,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print(f"Built native ESCO->ISCO-08 jobspace: {len(nodes)} nodes, {len(edge_list)} edges ({len(mst_edges)} MST) -> {OUT_PATH}")
    return payload


if __name__ == "__main__":
    build_isco_jobspace()
