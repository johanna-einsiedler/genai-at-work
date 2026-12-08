#!/usr/bin/env python3
"""Build dashboard/data/network/landscape.json uniting Tracks 1, 2, and 3:
- Unified study/measure nodes across T1 (168), T2 (18 indices + 3 usage platforms), and T3 (121 GenAI)
- Multi-layer edges: uses_measure (T3->T2), methodology (IDF-weighted k-NN), research_question (IDF-weighted k-NN),
  and citation (internal OpenAlex directed edges)
- Bipartite hub-and-spoke graph (Methods, Topics, T2 Measures)
- Keyword emergence over time (Share % & RCA) + Centrality vs. Growth Frontier Radar
  for both Included Observatory studies (titles + OpenAlex abstracts/keywords) and Broader Screened Abstracts.
"""

import collections
import csv
import json
import math
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
T1_PATH = os.path.join(ROOT, "dashboard", "data", "dashboard-pilot-fac17111-v8", "studies.json")
T2_PATH = os.path.join(ROOT, "dashboard", "data", "adoption", "exposure_panel.json")
T3_PATH = os.path.join(ROOT, "dashboard", "data", "labor_market", "t3_genai.json")
OA_PATH = os.path.join(ROOT, "data", "network", "openalex_meta.json")
SCREENED_ABS = os.path.join(ROOT, "screening", "abstract", "T1", "abstracts.csv")
OUT_PATH = os.path.join(ROOT, "dashboard", "data", "network", "landscape.json")


def fval(fields, key):
    v = (fields or {}).get(key)
    if isinstance(v, dict):
        v = v.get("value")
    if isinstance(v, list):
        out = []
        for x in v:
            out.append(str(x.get("value") if isinstance(x, dict) else x).strip())
        return [x for x in out if x]
    return str(v).strip() if v is not None else ""


def short_author(authors):
    if not authors:
        return ""
    if isinstance(authors, list):
        a0 = str(authors[0]).strip()
        return f"{a0.split(',')[0]}{' et al.' if len(authors) > 1 else ''}"
    s = str(authors).strip()
    parts = [p.strip() for p in re.split(r";|\band\b", s) if p.strip()]
    if not parts:
        return ""
    first = parts[0].split(",")[0].strip()
    return f"{first}{' et al.' if len(parts) > 1 else ''}"


def build_idf_knn(nodes, feat_fn, k=3, min_sim=0.18, max_edges=520):
    """Compute IDF-weighted cosine similarity and retain top-k backbone per node."""
    N = len(nodes)
    node_feats = {}
    df = collections.Counter()
    for n in nodes:
        fs = set(f for f in feat_fn(n) if f)
        node_feats[n["id"]] = fs
        for f in fs:
            df[f] += 1

    idf = {f: math.log((N + 1.0) / (c + 0.5)) for f, c in df.items() if c >= 2}
    # Precompute weighted vectors & norms
    vecs = {}
    norms = {}
    for nid, fs in node_feats.items():
        v = {f: idf[f] for f in fs if f in idf}
        norm = math.sqrt(sum(w * w for w in v.values()))
        if norm > 0:
            vecs[nid] = v
            norms[nid] = norm

    # Inverted index for fast pair scoring
    inv = collections.defaultdict(list)
    for nid, v in vecs.items():
        for f in v:
            inv[f].append(nid)

    pair_dot = collections.defaultdict(float)
    pair_shared = collections.defaultdict(list)
    for f, nids in inv.items():
        w2 = idf[f] * idf[f]
        if len(nids) > 180:  # ultra-ubiquitous feature still gets low w2, fine to skip if huge
            pass
        for i in range(len(nids)):
            u = nids[i]
            for j in range(i + 1, len(nids)):
                v = nids[j]
                key = (u, v) if u < v else (v, u)
                pair_dot[key] += w2
                pair_shared[key].append(f)

    adj = collections.defaultdict(list)
    for (u, v), dot in pair_dot.items():
        sim = dot / (norms[u] * norms[v])
        if sim >= min_sim:
            adj[u].append((sim, v, pair_shared[(u, v)]))
            adj[v].append((sim, u, pair_shared[(u, v)]))

    kept = {}
    for u, nbrs in adj.items():
        nbrs.sort(key=lambda x: -x[0])
        for sim, v, shared in nbrs[:k]:
            key = (u, v) if u < v else (v, u)
            if key not in kept or sim > kept[key][0]:
                # Keep top 3 rarest shared features as edge explanation
                top_sh = sorted(shared, key=lambda f: -idf.get(f, 0))[:3]
                kept[key] = (round(sim, 3), top_sh)

    edges = [
        {"source": u, "target": v, "weight": w, "shared": sh}
        for (u, v), (w, sh) in sorted(kept.items(), key=lambda kv: -kv[1][0])[:max_edges]
    ]
    return edges


# Curated + frontier concepts for Keyword Emergence & Frontier Radar
CONCEPTS = [
    ("ChatGPT", "Tool / model", r"\bchatgpt\b"),
    ("LLMs / GenAI", "Tool / model", r"\b(llm|llms|large language model|generative ai|genai)\b"),
    ("AI agents / agentic AI", "Frontier", r"\b(agentic|ai agent|ai agents|llm agent|autonomous agent)\b"),
    ("Reasoning / multi-agent", "Frontier", r"\b(multi-agent|reasoning model|chain-of-thought|vibe coding|o1|o3)\b"),
    ("Coding assistants / Copilot", "Tool / model", r"\b(copilot|coding assistant|code generation|software develop)\b"),
    ("Human-AI collaboration", "Work & org", r"\b(human-ai|human–ai|human ai collaboration|human-in-the-loop|co-pilot)\b"),
    ("Entry-level / junior", "Labor market", r"\b(entry[- ]level|junior|early[- ]career|seniority)\b"),
    ("Skill compression / inequality", "Work & org", r"\b(inequalit|skill gap|equaliz|equalis|lower[- ]skill|novice)\b"),
    ("Automation vs. augmentation", "Labor market", r"\b(augmentat|substitut|complementar|displac)\b"),
    ("Job postings / vacancies", "Labor market", r"\b(job posting|vacanc|hiring demand|lightcast|revelio)\b"),
    ("Wages & earnings", "Labor market", r"\b(wage|wages|earning|salary|salaries|pay)\b"),
    ("Remote work / WFH", "Frontier", r"\b(remote work|work from home|wfh|telework)\b"),
    ("Productivity / performance", "Work & org", r"\b(productivit|performance|time saving|output quality)\b"),
    ("Creativity / ideation", "Work & org", r"\b(creativ|ideation|brainstorm|innovation|divergent)\b"),
    ("Task reallocation / skills", "Work & org", r"\b(task shift|task reallocat|reorgani|new task|skill demand)\b"),
    ("Freelance / online markets", "Labor market", r"\b(freelanc|upwork|fiverr|online labor market|gig)\b"),
    ("Trust / over-reliance", "Work & org", r"\b(trust|over-?reliance|calibration|hallucinat|automation bias)\b"),
    ("Customer service / BPO", "Sector", r"\b(customer service|customer support|call center|bpo)\b"),
]


def compute_keyword_emergence(docs):
    """docs: list of (year_str, text_lower). Returns time series (share & RCA) + centrality-growth radar."""
    YEARS = ["2023", "2024", "2025", "2026"]
    by_y = {y: [txt for yr, txt in docs if yr == y] for y in YEARS}
    tot_all = sum(len(v) for v in by_y.values())
    if tot_all == 0:
        return {"years": YEARS, "doc_counts": {y: 0 for y in YEARS}, "concepts": [], "cooc_edges": []}

    compiled = [(name, cat, re.compile(pat, re.I)) for name, cat, pat in CONCEPTS]
    doc_hits = []  # per doc list of matched concept indices
    counts_by_y = {name: {y: 0 for y in YEARS} for name, _, _ in CONCEPTS}

    for y in YEARS:
        for txt in by_y[y]:
            matched = []
            for idx, (name, _, rx) in enumerate(compiled):
                if rx.search(txt):
                    counts_by_y[name][y] += 1
                    matched.append(idx)
            if matched:
                doc_hits.append(matched)

    # Co-occurrence matrix for centrality
    cooc = collections.Counter()
    deg = collections.Counter()
    for matched in doc_hits:
        for i in range(len(matched)):
            for j in range(i + 1, len(matched)):
                u, v = matched[i], matched[j]
                cooc[(u, v)] += 1
                deg[u] += 1
                deg[v] += 1

    max_deg = max(1, max(deg.values()) if deg else 1)

    concepts_out = []
    for idx, (name, cat, _) in enumerate(compiled):
        cy = counts_by_y[name]
        tot_c = sum(cy.values())
        if tot_c < 2:
            continue
        overall_share = tot_c / tot_all
        shares = {}
        rca = {}
        for y in YEARS:
            ny = max(1, len(by_y[y]))
            sh = cy[y] / ny
            shares[y] = round(100.0 * sh, 2)
            rca[y] = round(sh / overall_share, 2) if overall_share > 0 else 0.0

        # Early (2023-24) vs Late (2025-26) share growth (Laplace-smoothed for clean finite ratio)
        n_early = max(1, len(by_y["2023"]) + len(by_y["2024"]))
        n_late = max(1, len(by_y["2025"]) + len(by_y["2026"]))
        s_early = (cy["2023"] + cy["2024"] + 0.5) / (n_early + 1.0)
        s_late = (cy["2025"] + cy["2026"] + 0.5) / (n_late + 1.0)
        growth_ratio = round(s_late / s_early, 2)
        centrality = round(deg[idx] / max_deg, 3)

        concepts_out.append({
            "id": idx,
            "name": name,
            "category": cat,
            "total": tot_c,
            "counts": cy,
            "shares": shares,
            "rca": rca,
            "centrality": centrality,
            "growth_ratio": growth_ratio,
        })

    # Top co-occurrence edges between surviving concepts
    valid_ids = {c["id"] for c in concepts_out}
    cooc_edges = [
        {"source": u, "target": v, "weight": w}
        for (u, v), w in cooc.most_common(45)
        if u in valid_ids and v in valid_ids and w >= 2
    ]

    return {
        "years": YEARS,
        "doc_counts": {y: len(by_y[y]) for y in YEARS},
        "total_docs": tot_all,
        "concepts": sorted(concepts_out, key=lambda c: -c["growth_ratio"]),
        "cooc_edges": cooc_edges,
    }


def main():
    oa_cache = {}
    if os.path.exists(OA_PATH):
        oa_cache = json.load(open(OA_PATH, encoding="utf-8"))

    nodes = []
    node_meta_feats = {}
    node_rq_feats = {}

    # 1. Track 1: 168 Experimental Evidence studies
    t1 = json.load(open(T1_PATH, encoding="utf-8"))
    t1_s = t1.get("studies", t1)
    for rid, s in t1_s.items():
        nid = f"t1:{rid}"
        flds = s.get("fields") or {}
        design = fval(flds, "research_design")
        id_strat = fval(flds, "identification_strategy")
        scale = fval(flds, "scale")
        topic = fval(flds, "focus_topic")
        if topic.startswith("other:"):
            topic = "other"
        yr = str(s.get("year") or str(s.get("date") or "")[:4])
        oa = oa_cache.get(nid, {})
        nodes.append({
            "id": nid,
            "raw_id": rid,
            "track": "T1",
            "title": s.get("title") or "",
            "authors": short_author(s.get("authors")),
            "year": int(yr) if yr.isdigit() else 0,
            "doi": s.get("doi") or "",
            "design": design,
            "id_strategy": id_strat,
            "scale": scale,
            "focus_topic": topic,
            "shock_event": "",
            "sector_focus": "",
            "url": f"papers/{rid}.html",
            "cited_by_count": oa.get("cited_by_count", 0),
            "keywords": [k["name"] for k in oa.get("keywords", [])[:6]],
            "oa_topics": [t["name"] for t in oa.get("topics", [])[:3]],
            "has_abstract": bool(oa.get("abstract")),
        })
        node_meta_feats[nid] = [
            f"design:{design}" if design else "",
            f"id:{id_strat}" if id_strat else "",
            f"scale:{scale}" if scale else "",
        ]
        node_rq_feats[nid] = [
            f"topic:{topic}" if topic and topic != "other" else "",
            *[f"oat:{t['name'].lower()}" for t in oa.get("topics", [])[:3]],
            *[f"kw:{k['name'].lower()}" for k in oa.get("keywords", [])[:5]],
        ]

    # 2. Track 2: 18 Academic Exposure Indices + 3 Usage Platforms
    t2 = json.load(open(T2_PATH, encoding="utf-8"))
    for m in t2["meta"]["measures"]:
        if m["id"] == "anthropic_observed":
            continue
        nid = f"t2:{m['id']}"
        oa = oa_cache.get(nid, {})
        nodes.append({
            "id": nid,
            "raw_id": m["id"],
            "track": "T2",
            "title": m.get("label") or m["id"],
            "authors": m.get("paper") or m.get("short_label") or "",
            "year": int(m.get("year") or 0),
            "doi": oa.get("doi", ""),
            "design": f"exposure_{m.get('category', 'index')}",
            "id_strategy": "",
            "scale": "macro",
            "focus_topic": "exposure_index",
            "shock_event": "",
            "sector_focus": "economy_wide",
            "url": "adoption.html#exposure-compare",
            "cited_by_count": oa.get("cited_by_count", 0),
            "keywords": [k["name"] for k in oa.get("keywords", [])[:6]],
            "oa_topics": [t["name"] for t in oa.get("topics", [])[:3]],
            "has_abstract": bool(oa.get("abstract")),
        })
        node_meta_feats[nid] = [f"era:{m.get('era', '')}", f"cat:{m.get('category', '')}"]
        node_rq_feats[nid] = [
            "topic:exposure_index",
            *[f"oat:{t['name'].lower()}" for t in oa.get("topics", [])[:3]],
        ]

    for pid, title, url in [
        ("t2:anthropic_aei", "Anthropic Economic Index (AEI)", "adoption.html#covered"),
        ("t2:openai_signals", "OpenAI Signals", "adoption.html#covered"),
        ("t2:google_atlas", "Google ATLAS", "adoption.html#covered"),
    ]:
        oa = oa_cache.get(pid, {})
        nodes.append({
            "id": pid,
            "raw_id": pid.split(":")[1],
            "track": "T2",
            "title": title,
            "authors": title.split()[0],
            "year": 2025 if "Anthropic" in title else 2026,
            "doi": oa.get("doi", ""),
            "design": "usage_telemetry",
            "id_strategy": "",
            "scale": "macro",
            "focus_topic": "adoption_usage",
            "shock_event": "",
            "sector_focus": "economy_wide",
            "url": url,
            "cited_by_count": oa.get("cited_by_count", 0),
            "keywords": [k["name"] for k in oa.get("keywords", [])[:6]],
            "oa_topics": [t["name"] for t in oa.get("topics", [])[:3]],
            "has_abstract": bool(oa.get("abstract")),
        })
        node_meta_feats[pid] = ["design:usage_telemetry", "scale:macro"]
        node_rq_feats[pid] = ["topic:adoption_usage"]

    # 3. Track 3: 121 Primary GenAI Labor-Market Studies
    t3 = json.load(open(T3_PATH, encoding="utf-8"))
    t3_f_by_p = collections.defaultdict(list)
    for f in t3["findings"]:
        t3_f_by_p[f["pid"]].append(f)

    t2_patterns = [
        ("t2:eloundou_beta", re.compile(r"eloundou|gpt-?4|gpts are gpts|beta exposure", re.I)),
        ("t2:felten_aioe", re.compile(r"felten|aioe", re.I)),
        ("t2:gmyrek_ilo_2025", re.compile(r"\bilo\b|gmyrek|nask", re.I)),
        ("t2:webb_ai", re.compile(r"\bwebb\b", re.I)),
        ("t2:brynjolfsson_sml", re.compile(r"brynjolfsson|sml", re.I)),
        ("t2:frey_osborne", re.compile(r"frey.*osborne", re.I)),
        ("t2:anthropic_aei", re.compile(r"anthropic economic index|\bhanda\b|\bclaude\b", re.I)),
    ]
    valid_t2_ids = {n["id"] for n in nodes if n["track"] == "T2"}
    uses_measure_edges = []

    for p in t3["papers"]:
        rid = p["id"]
        nid = f"t3:{rid}"
        yr = str(p.get("pub_date") or "")[:4]
        oa = oa_cache.get(nid, {})
        p_f = t3_f_by_p.get(rid, [])
        outcomes = sorted({f["type"] for f in p_f if f.get("type")})
        stages = sorted({f["career_stage"] for f in p_f if f.get("career_stage") and f["career_stage"] != "all_workers"})

        nodes.append({
            "id": nid,
            "raw_id": rid,
            "track": "T3",
            "title": p.get("title") or "",
            "authors": short_author(p.get("authors")),
            "year": int(yr) if yr.isdigit() else 0,
            "doi": p.get("doi") or "",
            "design": p.get("design") or "",
            "id_strategy": p.get("id_strategy") or "",
            "scale": p.get("scale") or "",
            "focus_topic": p.get("focus_topic") or "",
            "shock_event": p.get("shock_event") or "",
            "sector_focus": p.get("sector_focus") or "",
            "url": f"labor_market.html#explorer",
            "cited_by_count": oa.get("cited_by_count", 0),
            "keywords": [k["name"] for k in oa.get("keywords", [])[:6]],
            "oa_topics": [t["name"] for t in oa.get("topics", [])[:3]],
            "has_abstract": bool(oa.get("abstract")),
        })

        node_meta_feats[nid] = [
            f"design:{p.get('design')}" if p.get("design") else "",
            f"id:{p.get('id_strategy')}" if p.get("id_strategy") and p.get("id_strategy") != "none" else "",
            f"shock:{p.get('shock_event')}" if p.get("shock_event") and p.get("shock_event") != "none" else "",
            f"timing:{p.get('treatment_timing')}" if p.get("treatment_timing") else "",
            f"scale:{p.get('scale')}" if p.get("scale") else "",
        ]
        node_rq_feats[nid] = [
            f"topic:{p.get('focus_topic')}" if p.get("focus_topic") and p.get("focus_topic") != "other" else "",
            f"sector:{p.get('sector_focus')}" if p.get("sector_focus") and p.get("sector_focus") != "economy_wide" else "",
            *[f"stage:{st}" for st in stages],
            *[f"out:{o}" for o in outcomes[:3]],
            *[f"oat:{t['name'].lower()}" for t in oa.get("topics", [])[:3]],
            *[f"kw:{k['name'].lower()}" for k in oa.get("keywords", [])[:5]],
        ]

        # Direct T3 -> T2 uses_measure edges
        blob = " ".join([
            p.get("treatment_intensity_detail") or "",
            p.get("exposure_measure") or "",
            " ".join(p.get("providers") or []),
        ])
        for t2_id, rx in t2_patterns:
            if t2_id in valid_t2_ids and rx.search(blob):
                uses_measure_edges.append({"source": nid, "target": t2_id, "weight": 1.0, "shared": ["uses_measure"]})

    # 4. IDF-weighted similarity layers (methodology & research_question)
    study_nodes = [n for n in nodes if n["track"] in ("T1", "T3")]
    method_edges = build_idf_knn(study_nodes, lambda n: node_meta_feats.get(n["id"], []), k=3, min_sim=0.25, max_edges=460)
    rq_edges = build_idf_knn(study_nodes, lambda n: node_rq_feats.get(n["id"], []), k=3, min_sim=0.22, max_edges=460)

    # 5. Internal Citation edges from OpenAlex cache
    oa_to_nids = collections.defaultdict(list)
    for nid, v in oa_cache.items():
        if v.get("openalex_id"):
            oa_to_nids[v["openalex_id"]].append(nid)
    valid_nids = {n["id"] for n in nodes}
    cit_seen = set()
    citation_edges = []
    in_deg = collections.Counter()
    for nid, v in oa_cache.items():
        if nid not in valid_nids:
            continue
        for ref in v.get("referenced_works", []):
            for tgt in oa_to_nids.get(ref, []):
                if tgt in valid_nids and tgt != nid and (nid, tgt) not in cit_seen:
                    cit_seen.add((nid, tgt))
                    citation_edges.append({"source": nid, "target": tgt, "weight": 1.0})
                    in_deg[tgt] += 1

    for n in nodes:
        n["internal_citations"] = in_deg.get(n["id"], 0)

    # 6. Bipartite hubs (clean Method + Topic + Shock hubs uniting T1 & T3)
    hub_defs = [
        ("hub:online_rct", "Online RCT", "method", lambda n: n["design"] == "online_rct"),
        ("hub:field_rct", "Field RCT", "method", lambda n: n["design"] == "field_rct"),
        ("hub:lab_rct", "Lab RCT", "method", lambda n: n["design"] == "lab_rct"),
        ("hub:natural_exp", "Natural experiment", "method", lambda n: n["design"] == "natural_experiment"),
        ("hub:observational", "Observational", "method", lambda n: n["design"] == "observational"),
        ("hub:chatgpt_shock", "ChatGPT (Nov 2022)", "shock", lambda n: n["shock_event"] == "chatgpt_nov2022"),
        ("hub:productivity", "Productivity", "topic", lambda n: n["focus_topic"] == "productivity"),
        ("hub:inequality", "Inequality & skill split", "topic", lambda n: n["focus_topic"] == "inequality"),
        ("hub:sub_comp", "Substitutes vs. complements", "topic", lambda n: n["focus_topic"] == "substitute_complement"),
        ("hub:entry_level", "Entry-level / junior jobs", "topic", lambda n: n["focus_topic"] == "entry_level" or "stage:entry_level_junior" in node_rq_feats.get(n["id"], [])),
        ("hub:software_it", "Software dev & IT", "sector", lambda n: n["sector_focus"] == "software_dev_it"),
        ("hub:freelance", "Freelance platforms", "sector", lambda n: n["sector_focus"] == "freelance_online_markets"),
    ]
    hubs = []
    hub_edges = []
    for hid, hlabel, hcat, pred in hub_defs:
        members = [n["id"] for n in study_nodes if pred(n)]
        if members:
            hubs.append({"id": hid, "label": hlabel, "category": hcat, "count": len(members)})
            for mid in members:
                hub_edges.append({"source": mid, "target": hid})

    # 7. Keyword Emergence & Frontier Radar (Included vs. Broader Screened)
    inc_docs = []
    for n in study_nodes:
        if n["year"] in (2023, 2024, 2025, 2026):
            oa = oa_cache.get(n["id"], {})
            txt = " ".join([
                n["title"],
                oa.get("abstract") or "",
                " ".join(n["keywords"]),
                " ".join(n["oa_topics"]),
            ]).lower()
            inc_docs.append((str(n["year"]), txt))

    scr_docs = []
    if os.path.exists(SCREENED_ABS):
        with open(SCREENED_ABS, newline="", encoding="utf-8", errors="ignore") as f:
            for r in csv.DictReader(f):
                y = str(r.get("year") or "")[:4]
                if y in ("2023", "2024", "2025", "2026"):
                    scr_docs.append((y, ((r.get("title") or "") + " " + (r.get("abstract") or "")).lower()))

    kw_included = compute_keyword_emergence(inc_docs)
    kw_screened = compute_keyword_emergence(scr_docs)

    payload = {
        "meta": {
            "n_nodes": len(nodes),
            "n_t1": sum(1 for n in nodes if n["track"] == "T1"),
            "n_t2": sum(1 for n in nodes if n["track"] == "T2"),
            "n_t3": sum(1 for n in nodes if n["track"] == "T3"),
            "n_uses_measure": len(uses_measure_edges),
            "n_methodology": len(method_edges),
            "n_research_question": len(rq_edges),
            "n_citations": len(citation_edges),
            "n_oa_matched": sum(1 for n in nodes if n["id"] in oa_cache),
            "citations_ready": len(citation_edges) > 0,
            "keywords_ready": sum(1 for n in nodes if n["keywords"]) > 0,
        },
        "nodes": nodes,
        "edges": {
            "uses_measure": uses_measure_edges,
            "methodology": method_edges,
            "research_question": rq_edges,
            "citation": citation_edges,
        },
        "bipartite": {
            "hubs": hubs,
            "edges": hub_edges,
        },
        "keywords": {
            "included": kw_included,
            "screened": kw_screened,
        },
    }

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Wrote {OUT_PATH} ({os.path.getsize(OUT_PATH)//1024} KB):")
    print(json.dumps(payload["meta"], indent=2))


if __name__ == "__main__":
    main()
