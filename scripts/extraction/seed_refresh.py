#!/usr/bin/env python3
"""After a change of a validation preset that keeps its schema id (display keys such as `sections`, `evidence`,
`display: stacked`): bring the coders' private copies of the preset up to date on a Metalens server and refresh the
stored schema row by re-ingesting one paper in each coder's dataset. Reads a seeding manifest (the same file
Metalens's scripts/seed_accounts.py takes; it holds the passwords, so it stays out of git), runs that seeder first
when something is missing (idempotent), then per account: sign in, find the account's own copy of the preset by its
title, PATCH its spec, re-ingest the chosen paper (delete and ingest again) into the account's dataset, sign out.
Nothing printed names an account.

    python3 -m scripts.extraction.seed_refresh labeling/metalens/seed/seed_judgment.json [--base https://beta.metalens.tech] [--paper RID] [--no-seed] [--no-ingest]

--no-ingest only updates the preset copies (a change of wording or version that leaves the import files as they are).
"""
import argparse
import re
import json
import subprocess
import sys
from pathlib import Path

import httpx

SEEDER = Path("/Users/einsie0004/Documents/research/42_labelling_software/stages-layout/scripts/seed_accounts.py")


def login(base, email, password, timeout=600.0):
    c = httpx.Client(base_url=base, timeout=httpx.Timeout(timeout, connect=20.0), follow_redirects=True)
    r = c.post("/api/auth/login", json={"email": email, "password": password})
    if r.status_code != 200:
        c.close(); return None, f"sign-in failed ({r.status_code})"
    return c, "signed in"


def own_preset(c, title):
    """The account's own copy of the preset: by exact title, else by the title without its version suffix (the copy still
    reads "— v2" when the spec went to v3; the PATCH brings the title along)."""
    base = re.sub(r"\s+—\s+v\d+$", "", title)
    rows = [r for r in c.get("/api/presets", params={"usage": "import"}).json()["presets"] if r.get("personal") and r.get("owned")]
    rtitle = lambda r: ((r.get("spec") or {}).get("meta") or {}).get("title") or r.get("title") or ""
    for want in (lambda t: t == title, lambda t: re.sub(r"\s+—\s+v\d+$", "", t) == base):
        for row in rows:
            if want(rtitle(row)):
                return row.get("preset_id") or row.get("id"), row.get("schema_id")
    return None, None


def refresh_account(c, spec, acct, folder, rid, produced_by, ingest=True):
    title = spec["meta"]["title"]
    pid, schema_id = own_preset(c, title)
    if not pid:
        return f"no own copy of “{title}”: run the seeder first"
    r = c.patch(f"/api/presets/{pid}", json={"spec": spec})
    if r.status_code != 200:
        return f"preset PATCH failed ({r.status_code} {r.text[:160]})"
    out = [f"preset copy updated ({pid[:8]}…)"]
    if not ingest:
        return "; ".join(out)
    _, schema_id2 = own_preset(c, title)
    schema_id = schema_id2 or schema_id
    ds = next((d["id"] for d in c.get("/api/datasets").json()["datasets"] if d["title"] == acct["dataset"]), None)
    if not ds:
        return "; ".join(out + [f"dataset “{acct['dataset']}” not found"])
    docs = {d.get("filename"): d.get("document_id") or d.get("id") for d in c.get("/api/documents", params={"dataset": ds, "limit": 5000}).json()["documents"]}
    js, pdf = folder / f"{rid}.json", folder / f"{rid}.pdf"
    if not js.exists() or not pdf.exists():
        return "; ".join(out + [f"{rid}: no import file or PDF"])
    if f"{rid}.pdf" in docs:
        r = c.delete(f"/api/documents/{docs[f'{rid}.pdf']}")
        if r.status_code != 200:
            return "; ".join(out + [f"{rid}: could not remove the old copy ({r.status_code})"])
    r = c.post("/api/ingest-pdf", data={"result": js.read_text(encoding="utf-8"), "schema_id": schema_id, "dataset_id": ds, "produced_by": produced_by or ""},
               files={"pdf": (pdf.name, pdf.read_bytes(), "application/pdf")})
    if r.status_code != 200:
        return "; ".join(out + [f"{rid}: ingest failed ({r.status_code} {r.text[:120]})"])
    j = r.json()
    out.append(f"{rid} re-ingested: {j.get('n_highlights')} quote(s) located; dataset {c.base_url}/dataset?id={ds}")
    return "; ".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("manifest", type=Path); ap.add_argument("--base"); ap.add_argument("--paper"); ap.add_argument("--no-seed", action="store_true")
    ap.add_argument("--account", type=int, help="only this account (1-based position in the manifest)")
    ap.add_argument("--no-ingest", action="store_true", help="update the preset copies only; re-ingest nothing")
    ap.add_argument("--timeout", type=float, default=600.0, help="seconds to wait for one request (an image-only PDF took the live server over 10 min, 18 Nov 2026)")
    a = ap.parse_args()
    m = json.loads(a.manifest.read_text(encoding="utf-8")); root = a.manifest.resolve().parent
    base = (a.base or m.get("base") or "").rstrip("/")
    spec = json.loads((root / m["preset"]).read_text(encoding="utf-8"))
    folder = root / m["papers"]
    if not a.no_seed:
        print(f"seeder first ({base}) …", flush=True)
        r = subprocess.run([sys.executable, str(SEEDER), str(a.manifest), "--base", base], capture_output=True, text=True)
        import re
        print(re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+", "…@…", r.stdout + r.stderr)[-1500:])
    for i, acct in enumerate(m.get("accounts") or [], 1):
        if a.account and i != a.account:
            continue
        rid = a.paper or (acct.get("papers") or [None])[0]
        c, how = login(base, acct["email"], acct["password"], a.timeout)
        if not c:
            print(f"account {i}: {how}"); continue
        try:
            print(f"account {i} ({acct['dataset']}): {refresh_account(c, spec, acct, folder, rid, m.get('produced_by'), ingest=not a.no_ingest)}", flush=True)
        except httpx.HTTPError as e:                                   # one account's failure leaves the next ones to run
            print(f"account {i} ({acct['dataset']}): failed — {type(e).__name__}: {e}", flush=True)
        finally:
            try:
                c.post("/api/auth/logout")
            except Exception:
                pass
            c.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
