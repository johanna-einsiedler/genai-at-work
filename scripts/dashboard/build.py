#!/usr/bin/env python3
"""Cut the dashboard's data: a Metalens RELEASE of the extracted records.

    python3 -m scripts.dashboard.build [--force] [--ids FILE] [--url http://127.0.0.1:8775]

Steps, against the local Metalens engine (every request is the owner there):
  1. the split records, assisted, as import files  (scripts.extraction.metalens --import --assisted-split)
  2. a dataset "dashboard pilot" under the current preset; each paper imported once (--force re-imports)
  3. a release of that dataset (409 "nothing changed" → the latest one is reused)
  4. the release downloaded as static files into dashboard/data/<slug>-vN/ and
     dashboard/data/config.json pointed at it; dashboard/metalens.json (the manifest an external
     dashboard publishes) written from release.json
  5. the paper-level fields (research design, sample, period …), which a release does not carry,
     as the sidecar dashboard/data/<slug>-vN/studies.json, value with quote and page
  6. lib/d3.v7.min.js and lib/metalens-dash.js refreshed from the Metalens checkout

When the coders' verified dataset on metalens.tech is released, this script is not needed:
download that release ("⬇ files" on the dataset page) into dashboard/data/ and point config.json
at the folder; the page derives everything at load.
"""
import argparse
import io
import json
import shutil
import sys
import time
import zipfile
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..extraction import metalens as M  # noqa: E402
from ..extraction import taxonomy as T  # noqa: E402
from ..screening.common import load_papers as load_pool  # noqa: E402   (the pool and the widened search's papers of a release)

ROOT = Path(__file__).resolve().parents[2]
DASH = ROOT / "dashboard"
DATA = DASH / "data"
TITLE = "dashboard pilot"
DESCRIPTION = ("Work experiments on generative AI: tasks, arms, outcomes and every reported estimate of "
               "the included papers, extracted in four passes and checked against the PDF; verification by the coders in progress.")
KEYWORDS = ["generative AI", "work", "productivity", "experiments", "systematic review", "living review"]
AUTHORS = "Johanna Einsiedler, Ole Teutloff"
from ..extraction.same_study import OUT_OF_ANALYSIS as SAME_PAPER   # other reports of an included study, and papers excluded on review (same_study.py)
from ..extraction.route import both_arms_ai                           # the automatic criterion-1 filter (27 Nov 2026): no arm without AI
STUDY_FIELDS = ("scale", "research_design", "identification_strategy", "experimental_design", "unit_of_analysis", "data_source",
                "period_start_year", "period_start_month", "period_end_year", "period_end_month", "sample_size",
                "preregistered", "incentivized", "vendor_affiliated", "focus_topic", "focus_topic_secondary", "focus_dimension", "study_notes")


def client(url):
    import httpx
    return httpx.Client(base_url=url, timeout=httpx.Timeout(1800.0, connect=10.0), headers={"X-Session-Id": "dashboard-build"})


def ensure_dataset(c, schema_id):
    for d in c.get("/api/datasets").json()["datasets"]:
        if d["title"] == TITLE and d.get("schema_id") == schema_id:
            return d["id"], "reused"
    r = c.post("/api/datasets", json={"title": TITLE, "schema_id": schema_id, "visibility": "private"})
    r.raise_for_status()
    ds = r.json()["id"]
    c.patch(f"/api/datasets/{ds}", json={"description": DESCRIPTION, "keywords": KEYWORDS})
    return ds, "created"


REVIEW_ONLY = ("claims", "exhibits", "exhibit_cells", "flags", "routed", "route_reasons", "triage_score")


def dashboard_payload(js):
    """The import file as the dashboard's dataset takes it: without the review fields of the extraction contract v20
    (validation_imports.pilot_fields), which the dashboard's preset does not declare, their evidence rows and the exhibit items
    added for them. The file itself keeps them for the coders' project; dropping them here keeps the largest papers under the
    engine's 1 MB form part (9a7a19a1d253: 1,081 KB folded, about 850 KB without them)."""
    import re
    o = json.loads(js.read_text(encoding="utf-8")); pm = o["paper_metadata"]
    for k in REVIEW_ONLY:
        pm.pop(k, None)
    added = {str(it.get("n")) for it in pm.get("evidence_items") or [] if sorted(it.get("bears_on") or []) == ["exhibit_cells", "exhibits"]}
    pm["evidence_items"] = [it for it in pm.get("evidence_items") or [] if str(it.get("n")) not in added]
    drop = re.compile(r"^paper_metadata\.(claims|exhibits|exhibit_cells|flags)\[|\.(treatment|composite_of|task_description)$")
    rows = []
    for e in o.get("evidence") or []:
        m = re.match(r"item (\d+) ", e.get("source") or "")
        if m and m.group(1) in added and "paper_metadata.evidence_items" in (e["field"] if isinstance(e["field"], list) else [e["field"]]):
            continue
        fields = [f for f in (e["field"] if isinstance(e["field"], list) else [e["field"]]) if not drop.search(f or "")]
        if fields:
            rows.append(dict(e, field=fields if len(fields) > 1 else fields[0]))
    o["evidence"] = rows
    for t in o.get("tasks") or []:
        t.pop("task_description", None)
        for a in t.get("arms") or []:
            a.pop("treatment", None)
        for x in t.get("outcomes") or []:
            x.pop("composite_of", None)
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))


def import_papers(c, ds, schema_id, folder, ids, force):
    have = {d.get("filename"): d.get("document_id") or d.get("id") or d.get("doc_id")
            for d in c.get("/api/documents", params={"dataset": ds, "limit": 5000}).json()["documents"]}
    done = skipped = 0
    failed = []
    for rid in ids:
        js, pdf = folder / f"{rid}.json", folder / f"{rid}.pdf"
        if not js.exists() or not pdf.exists():
            print(f"  ! {rid}: no import file or PDF — skipped")
            failed.append(rid)
            continue
        if pdf.name in have:
            if not force:
                skipped += 1
                continue
            r = c.delete(f"/api/documents/{have[pdf.name]}")
            if r.status_code != 200:
                print(f"  ✗ {rid}: could not remove the old copy ({r.status_code} {r.text[:120]})")
                failed.append(rid)
                continue
        data = {"result": dashboard_payload(js), "schema_id": schema_id, "dataset_id": ds,
                "produced_by": "gemini-3.1-pro-preview · four-pass extraction (scripts/extraction/split.py), unverified"}
        try:
            r = c.post("/api/ingest-pdf", data=data, files={"pdf": (pdf.name, pdf.read_bytes(), "application/pdf")})
        except Exception as e:                                    # a slow ingest (the engine locates every quote): the next paper still runs
            print(f"  ✗ {rid}: {type(e).__name__} {str(e)[:120]}", flush=True)
            failed.append(rid)
            continue
        if r.status_code != 200:
            print(f"  ✗ {rid}: {r.status_code} {r.text[:160]}")
            failed.append(rid)
            continue
        j = r.json()
        done += 1
        print(f"  ✓ {rid}: {j.get('n_records')} record(s), {j.get('n_highlights')} quote(s) located, {j.get('n_pages')} pages, {j.get('n_issues')} issues")
    print(f"  {done} imported · {skipped} already there" + (f" · {len(failed)} FAILED: {' '.join(failed)}" if failed else ""))
    return failed


def cut_release(c, ds):
    r = c.post(f"/api/datasets/{ds}/releases", json={"notes": "pilot: the model's records, not yet verified", "doi": False, "publish": None})
    if r.status_code == 200:
        rel = r.json()
        print(f"  release v{rel['number']} created ({(rel.get('credibility') or {}).get('label')})")
        return rel["number"]
    if r.status_code == 409:
        rels = c.get(f"/api/datasets/{ds}/releases").json()
        rows = rels.get("releases") or rels
        n = max(x["number"] for x in rows)
        print(f"  nothing changed since release v{n}; reusing it")
        return n
    raise SystemExit(f"release failed: {r.status_code} {r.text[:200]}")


def download(c, ds, n):
    r = c.get(f"/api/datasets/{ds}/releases/{n}/export")
    r.raise_for_status()
    z = zipfile.ZipFile(io.BytesIO(r.content))
    top = sorted({p.split("/")[0] for p in z.namelist() if "/" in p})
    folder = top[0] if len(top) == 1 else None
    out = DATA / folder if folder else None
    if out is None:                                           # flat zip: name the folder after the release
        meta = json.loads(z.read("release.json"))
        folder = f"{meta['dataset']['slug']}-v{meta['release']['number']}"
        out = DATA / folder
    if out.exists():
        shutil.rmtree(out)
    for name in z.namelist():
        rel = name.split("/", 1)[1] if (folder and name.startswith(folder + "/")) else name
        if not rel or name.endswith("/"):
            continue
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(z.read(name))
    return out


def studies_sidecar(folder, ids, out):
    """The paper-level cells of each record (a release has no paper scope): {rid: {field: {value, quote, page}}}."""
    rows = {}
    pool = load_pool()
    for rid in ids:
        js = folder / f"{rid}.json"
        if not js.exists():
            continue
        d = json.loads(js.read_text(encoding="utf-8"))
        meta = d["paper_metadata"]
        date = (pool.get(rid) or {}).get("date") or ""                    # publication month, for the papers-over-time chart
        quotes = {}
        for e in d.get("evidence") or []:
            for f in (e.get("field") if isinstance(e.get("field"), list) else [e.get("field") or ""]):   # a folded row names several fields
                if f.startswith("paper_metadata.") and f.count(".") == 1 and f[15:] not in quotes:
                    quotes[f[15:]] = {"quote": e.get("snippet"), "page": e.get("page")}
        rows[rid] = {"title": meta.get("title"), "doi": meta.get("doi"), "year": meta.get("year"), "journal": meta.get("journal"),
                     "authors": meta.get("authors") or [], "date": date[:10] or None,
                     "fields": {f: {"value": meta.get(f), **quotes.get(f, {})} for f in STUDY_FIELDS if f in meta}}
    labels = {}
    for f in STUDY_FIELDS:
        v = T.field(f, "study") if hasattr(T, "field") else None
        if v:
            labels[f] = {"label": v.get("label") or f, "options": {o["code"]: o["label"] for o in (T.option_rows(f) or [])} if v.get("options") else {}}
    (out / "studies.json").write_text(json.dumps({"note": "paper-level fields from the import files; outside the release",
                                                  "labels": labels, "studies": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
    return len(rows)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", default="http://127.0.0.1:8775")
    ap.add_argument("--ids", help="record ids, one per line (default: every split record)")
    ap.add_argument("--force", action="store_true", help="rewrite the import files and re-import papers already in the dataset")
    ap.add_argument("--no-import", action="store_true", help="skip steps 1 and 2 (cut and download only)")
    ap.add_argument("--allow-partial", action="store_true", help="cut the release even when a paper failed to import")
    ap.add_argument("--no-write", action="store_true", help="skip step 1: import the files as they are in labeling/metalens/import_pilot/")
    a = ap.parse_args()
    ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else [p.name for p in sorted(M.SPLIT_DIR.glob("*")) if (p / "record.json").exists() and p.name not in SAME_PAPER
                                                                                and not both_arms_ai(json.loads((p / "record.json").read_text(encoding="utf-8")).get("record") or {})]
    with client(a.url) as c:
        if c.get("/healthz").status_code != 200:
            raise SystemExit("the local Metalens engine is not running on " + a.url)
        presets = c.get("/api/presets", params={"usage": "import"}).json()["presets"]
        want = M.PRESET_ID + "-evidence@"                       # the staged preset the coders use (labeling/metalens_preset/*-evidence.json)
        schema_id = next((p["schema_id"] for p in presets if p["schema_id"].startswith(want)), None)
        if not schema_id:
            raise SystemExit(f"the engine does not know the preset {M.PRESET_ID}")
        print(f"preset {schema_id}")
        if not a.no_import and not a.no_write:
            written, skipped, issues = M.write_imports(ids, force=True, split=True, assisted=True)
            print(f"import files: {len(written)} written ({issues} validator issues) -> {M.IMPORT_PILOT.relative_to(ROOT)}/")
        ds, how = ensure_dataset(c, schema_id)
        print(f"dataset {how}: {a.url}/dataset?id={ds}")
        if not a.no_import:
            failed = import_papers(c, ds, schema_id, M.IMPORT_PILOT, ids, a.force)
            if failed and not a.allow_partial:                     # a release missing papers would read as the full set
                raise SystemExit(f"{len(failed)} papers failed to import; no release was cut. Fix them, or pass --allow-partial to cut one without them.")
        n = cut_release(c, ds)
        out = download(c, ds, n)
        meta = json.loads((out / "release.json").read_text(encoding="utf-8"))
        units = {u["id"]: u.get("n_rows") for u in meta.get("units") or []}
        print(f"  release files -> {out.relative_to(ROOT)}/  units {units}  credibility {(meta.get('credibility') or {}).get('label')}")
        every = sorted(p.stem for p in M.IMPORT_PILOT.glob("*.json"))          # the sidecar covers every paper imported, not only this run's
        k = studies_sidecar(M.IMPORT_PILOT, every, out)
        print(f"  studies.json: {k} papers' study fields")
        from .peer_reviewed import add as add_peer_reviewed            # where each study appeared (peer reviewed or not), a study field of the page
        print(f"  studies.json: peer review {add_peer_reviewed(out)}")
        from .descriptions import add as add_descriptions              # the tooltips' task and outcome descriptions, from pass 2
        print("  descriptions.json: %d tasks, %d outcomes (%d papers without a pass-2 file)" % add_descriptions(out))
        sub = ROOT / "labeling" / "taxonomy" / "subgroups.json"                 # the subgroup taxonomy (scripts/extraction/subgroups.py), read by the page
        if sub.exists():
            shutil.copyfile(sub, out / "subgroups.json")
    DATA.mkdir(parents=True, exist_ok=True)
    cfg = {"release": out.name, "release_number": meta["release"]["number"], "dataset_id": ds, "dataset_url": f"{a.url}/dataset?id={ds}",
           "dataset_public": False,                               # a local pilot: the page shows no dataset link
           "content_sha": meta["release"].get("content_sha"), "built_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "n_papers": meta.get("n_papers"), "units": units}
    if (DATA / "config.json").exists():                           # the Exploratory tab's service address and site key are set when the service is deployed (explore_service/deploy.sh), not by a build
        cfg.update({k: v for k, v in json.loads((DATA / "config.json").read_text(encoding="utf-8")).items() if k.startswith("explore_")})
    (DATA / "config.json").write_text(json.dumps(cfg, indent=1), encoding="utf-8")
    manifest = {"format": "metalens-dashboard", "dataset": meta["dataset"].get("slug"), "release": out.name,
                "release_number": meta["release"]["number"], "content_sha": meta["release"].get("content_sha"),
                "release_created_at": meta["release"].get("created_at"), "n_papers": meta.get("n_papers"),
                "preview": "preview.png", "description": DESCRIPTION[:300], "authors": AUTHORS, "keywords": KEYWORDS[:8]}
    (DASH / "metalens.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    src = Path(M.METALENS_SRC) / "paperlens" / "static"
    for name, sub in (("d3.v7.min.js", "vendor"), ("metalens-dash.js", "devkit")):
        if (src / sub / name).exists():
            shutil.copyfile(src / sub / name, DASH / "lib" / name)
    print(f"-> {DATA / 'config.json'}, {DASH / 'metalens.json'}, lib/ refreshed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
