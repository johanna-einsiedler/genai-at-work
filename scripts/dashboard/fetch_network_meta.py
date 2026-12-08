#!/usr/bin/env python3
"""Fetch OpenAlex metadata (IDs, referenced_works, cited_by_count, keywords, topics, abstracts)
for all Observatory Track 1, Track 2, and Track 3 studies into data/network/openalex_meta.json.
Zero external dependencies (Python 3 stdlib only).
"""

import json
import os
import re
import time
import urllib.parse
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
T1_PATH = os.path.join(ROOT, "dashboard", "data", "dashboard-pilot-fac17111-v8", "studies.json")
T2_PATH = os.path.join(ROOT, "dashboard", "data", "adoption", "exposure_panel.json")
T3_PATH = os.path.join(ROOT, "dashboard", "data", "labor_market", "t3_genai.json")
OUT_PATH = os.path.join(ROOT, "data", "network", "openalex_meta.json")

API = "https://api.openalex.org/works"
MAILTO = "observatory@aiandwork.org"

# Canonical DOIs for key T2 exposure index papers so internal citations connect T1/T3 -> T2
T2_DOIS = {
    "frey_osborne": "10.1016/j.techfore.2016.08.019",
    "brynjolfsson_sml": "10.1257/pandp.20181019",
    "webb_ai": "10.2139/ssrn.3482150",
    "felten_aioe": "10.1002/smj.3286",
    "felten_llm": "10.48550/arXiv.2303.01157",
    "felten_ig": "10.48550/arXiv.2303.01157",
    "eloundou_alpha": "10.1126/science.adj0998",
    "eloundou_beta": "10.1126/science.adj0998",
    "eloundou_gamma": "10.1126/science.adj0998",
    "gmyrek_ilo_2023": "10.54394/FHEM8239",
    "gmyrek_ilo_2025": "10.54394/FHEM8239",
    "anthropic_aei": "10.48550/arXiv.2503.04761",
}


def norm_doi(raw):
    if not raw:
        return ""
    s = str(raw).strip()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s, flags=re.I)
    s = re.sub(r"^doi:\s*", "", s, flags=re.I).strip().lower()
    return s if "/" in s else ""


def reconstruct_abstract(inv):
    if not inv or not isinstance(inv, dict):
        return ""
    pos = []
    for w, idxs in inv.items():
        for i in idxs:
            pos.append((i, w))
    pos.sort()
    return " ".join(w for _, w in pos)


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": f"ObservatoryAIWork/1.0 (mailto:{MAILTO})"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def collect_targets():
    targets = []  # list of (node_id, track, doi, title)
    t1 = json.load(open(T1_PATH, encoding="utf-8"))
    t1_s = t1.get("studies", t1)
    for rid, s in t1_s.items():
        targets.append((f"t1:{rid}", "T1", norm_doi(s.get("doi")), s.get("title") or ""))

    t2 = json.load(open(T2_PATH, encoding="utf-8"))
    for m in t2["meta"]["measures"]:
        mid = m["id"]
        if mid == "anthropic_observed":
            continue
        targets.append((f"t2:{mid}", "T2", norm_doi(T2_DOIS.get(mid, "")), m.get("label") or mid))
    targets.append(("t2:anthropic_aei", "T2", norm_doi(T2_DOIS["anthropic_aei"]), "Anthropic Economic Index"))

    t3 = json.load(open(T3_PATH, encoding="utf-8"))
    for p in t3["papers"]:
        targets.append((f"t3:{p['id']}", "T3", norm_doi(p.get("doi")), p.get("title") or ""))
    return targets


def pack_work(w):
    return {
        "openalex_id": w.get("id") or "",
        "doi": norm_doi(w.get("doi")),
        "cited_by_count": int(w.get("cited_by_count") or 0),
        "publication_year": w.get("publication_year"),
        "referenced_works": w.get("referenced_works") or [],
        "keywords": [
            {"name": kw.get("display_name"), "score": round(float(kw.get("score") or 0), 3)}
            for kw in (w.get("keywords") or [])
            if kw.get("display_name")
        ],
        "topics": [
            {"name": tp.get("display_name"), "score": round(float(tp.get("score") or 0), 3)}
            for tp in (w.get("topics") or [])[:5]
            if tp.get("display_name")
        ],
        "abstract": reconstruct_abstract(w.get("abstract_inverted_index")),
    }


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    cache = {}
    if os.path.exists(OUT_PATH):
        try:
            cache = json.load(open(OUT_PATH, encoding="utf-8"))
        except Exception:
            cache = {}

    targets = collect_targets()
    # 1. Batch lookup by DOI (40 per request)
    doi_to_nodes = {}
    for nid, track, doi, title in targets:
        if nid in cache and cache[nid].get("openalex_id"):
            continue
        if doi:
            doi_to_nodes.setdefault(doi, []).append(nid)

    dois = sorted(doi_to_nodes.keys())
    print(f"Fetching OpenAlex metadata for {len(dois)} unique DOIs ({len(targets)} total nodes)...")
    batch_sz = 40
    matched_dois = 0
    for i in range(0, len(dois), batch_sz):
        chunk = dois[i:i + batch_sz]
        flt = "doi:" + "|".join(chunk)
        params = urllib.parse.urlencode({
            "filter": flt,
            "per-page": 100,
            "mailto": MAILTO,
            "select": "id,doi,cited_by_count,publication_year,referenced_works,keywords,topics,abstract_inverted_index",
        })
        try:
            data = fetch_json(f"{API}?{params}")
            for w in data.get("results", []):
                wd = norm_doi(w.get("doi"))
                if wd in doi_to_nodes:
                    packed = pack_work(w)
                    for nid in doi_to_nodes[wd]:
                        cache[nid] = packed
                    matched_dois += 1
        except Exception as exc:
            print(f"  Batch {i//batch_sz} error: {exc}")
        time.sleep(0.25)

    # 2. Title fallback for unmatched nodes (cap to quick exact title search)
    unmatched = [(nid, title) for nid, _, _, title in targets if nid not in cache and len(title) > 15]
    print(f"DOI matched: {matched_dois}/{len(dois)}. Running title fallback for {len(unmatched)} remaining nodes...")
    title_hits = 0
    for nid, title in unmatched:
        clean_t = re.sub(r"[^\w\s-]", " ", title).strip()
        params = urllib.parse.urlencode({
            "search": clean_t[:140],
            "per-page": 1,
            "mailto": MAILTO,
            "select": "id,doi,display_name,cited_by_count,publication_year,referenced_works,keywords,topics,abstract_inverted_index",
        })
        try:
            data = fetch_json(f"{API}?{params}")
            res = data.get("results", [])
            if res:
                w = res[0]
                dn = re.sub(r"[^\w\s]", "", (w.get("display_name") or "").lower())
                tn = re.sub(r"[^\w\s]", "", title.lower())
                # Require strong word overlap
                ws1 = set(dn.split())
                ws2 = set(tn.split())
                if ws1 and ws2 and len(ws1 & ws2) / max(1, min(len(ws1), len(ws2))) >= 0.72:
                    cache[nid] = pack_work(w)
                    title_hits += 1
        except Exception:
            pass
        time.sleep(0.18)

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, separators=(",", ":"))

    # Quick internal citation count check
    oa_to_nid = {v["openalex_id"]: k for k, v in cache.items() if v.get("openalex_id")}
    edges = 0
    for nid, v in cache.items():
        for ref in v.get("referenced_works", []):
            if ref in oa_to_nid and oa_to_nid[ref] != nid:
                edges += 1
    has_abs = sum(1 for v in cache.values() if v.get("abstract"))
    has_kw = sum(1 for v in cache.values() if v.get("keywords"))
    print(f"Saved {OUT_PATH}: {len(cache)}/{len(targets)} nodes matched (+{title_hits} via title), {edges} internal citation edges, {has_abs} abstracts, {has_kw} keyword sets.")


if __name__ == "__main__":
    main()
