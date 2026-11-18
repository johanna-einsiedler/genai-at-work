#!/usr/bin/env python3
"""Push a folder of import files into a dataset of a running Metalens engine (the local one by default): the dataset
found or created by title and schema, every paper ingested with its PDF (scripts/dashboard/build.py does the same for the
dashboard's release; this is the general form the validation workflows use).

    python3 -m scripts.extraction.metalens_push --folder DIR --title "judgment coder1" --schema genai-work-judgment [--ids FILE] [--force] [--url http://127.0.0.1:8775]
"""
import argparse
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

PRODUCED_BY = "gemini-3.1-pro-preview · four-pass extraction (scripts/extraction/split.py), unverified"


def client(url, session="validation-push"):
    import httpx
    return httpx.Client(base_url=url, timeout=httpx.Timeout(1800.0, connect=10.0), headers={"X-Session-Id": session})


def ensure_dataset(c, title, schema_id, description=None):
    """(dataset id, 'reused' | 'created'): the dataset of this title and schema."""
    for d in c.get("/api/datasets").json()["datasets"]:
        if d["title"] == title and d.get("schema_id") == schema_id:
            return d["id"], "reused"
    r = c.post("/api/datasets", json={"title": title, "schema_id": schema_id, "visibility": "private"})
    r.raise_for_status()
    ds = r.json()["id"]
    if description:
        c.patch(f"/api/datasets/{ds}", json={"description": description})
    return ds, "created"


def import_papers(c, ds, schema_id, folder, ids=None, force=False, produced_by=PRODUCED_BY):
    """Ingest <rid>.json + <rid>.pdf for each id (every pair in the folder when ids is None); a paper already in the dataset
    is skipped unless force (then removed and ingested afresh). Returns (done, skipped, failed)."""
    folder = Path(folder)
    ids = list(ids) if ids else sorted(p.stem for p in folder.glob("*.json"))
    have = {d.get("filename"): d.get("document_id") or d.get("id") or d.get("doc_id")
            for d in c.get("/api/documents", params={"dataset": ds, "limit": 5000}).json()["documents"]}
    done, skipped, failed = [], [], []
    for rid in ids:
        js, pdf = folder / f"{rid}.json", folder / f"{rid}.pdf"
        if not js.exists() or not pdf.exists():
            print(f"  ! {rid}: no import file or PDF — skipped"); failed.append(rid); continue
        if pdf.name in have:
            if not force:
                skipped.append(rid); continue
            r = c.delete(f"/api/documents/{have[pdf.name]}")
            if r.status_code != 200:
                print(f"  ✗ {rid}: could not remove the old copy ({r.status_code} {r.text[:120]})"); failed.append(rid); continue
        data = {"result": js.read_text(encoding="utf-8"), "schema_id": schema_id, "dataset_id": ds, "produced_by": produced_by}
        try:
            r = c.post("/api/ingest-pdf", data=data, files={"pdf": (pdf.name, pdf.read_bytes(), "application/pdf")})
        except Exception as e:
            print(f"  ✗ {rid}: {type(e).__name__} {str(e)[:120]}", flush=True); failed.append(rid); continue
        if r.status_code != 200:
            print(f"  ✗ {rid}: {r.status_code} {r.text[:200]}"); failed.append(rid); continue
        j = r.json(); done.append(rid)
        print(f"  ✓ {rid}: {j.get('n_records')} record(s), {j.get('n_highlights')} quote(s) located, {j.get('n_pages')} pages, {j.get('n_issues')} issues")
    print(f"  {len(done)} imported · {len(skipped)} already there · {len(failed)} failed")
    return done, skipped, failed


def resolve_schema(c, preset_id):
    """The content-addressed schema id (preset@hash) of a loaded import preset; the id itself when the engine lists none
    (a dataset created on a bare preset id renders its papers in the generic layout)."""
    try:
        for row in c.get("/api/presets", params={"usage": "import"}).json().get("presets", []):
            if ((row.get("spec") or {}).get("id") or row.get("id")) == preset_id and row.get("schema_id"):
                return row["schema_id"]
    except Exception:
        pass
    return preset_id


def push(folder, title, schema_id, ids=None, force=False, url="http://127.0.0.1:8775", description=None):
    c = client(url)
    schema_id = resolve_schema(c, schema_id)
    ds, how = ensure_dataset(c, title, schema_id, description)
    print(f"dataset {how}: {url}/dataset?id={ds}  ({title}, {schema_id})")
    return ds, import_papers(c, ds, schema_id, folder, ids, force)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--folder", required=True); ap.add_argument("--title", required=True); ap.add_argument("--schema", required=True)
    ap.add_argument("--ids"); ap.add_argument("--force", action="store_true"); ap.add_argument("--url", default="http://127.0.0.1:8775")
    a = ap.parse_args()
    ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else None
    push(a.folder, a.title, a.schema, ids, a.force, a.url)
    return 0


if __name__ == "__main__":
    sys.exit(main())
