#!/usr/bin/env python3
"""Download the coders' calibration datasets from Metalens into the exports folder — the same
files the dataset page's "Export JSON" gives, fetched over the API with each coder's account.

    python3 -m scripts.screening.calibration_fetch MANIFEST [--exports DIR] [--match calibration]

MANIFEST is the seed manifest (base, accounts with email and password; never committed). Every
private dataset of an account whose title matches --match (a regex) is written as
<coder>-<title slug>-<id>-<date>.json;
calibration_collect then reads them (the newest export per paper wins).
"""
import argparse
import json
import re
import sys
import time
from pathlib import Path

import httpx

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .calibration_collect import EXPORTS  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("manifest", type=Path)
    ap.add_argument("--exports", default=str(EXPORTS))
    ap.add_argument("--match", default=r"^(calibration|50 papers)", help="a regex the dataset title must match (case-insensitive)")
    a = ap.parse_args()
    m = json.loads(a.manifest.read_text())
    out = Path(a.exports); out.mkdir(parents=True, exist_ok=True)
    day = time.strftime("%Y%m%d")
    for acct in m["accounts"]:
        with httpx.Client(base_url=m["base"], timeout=httpx.Timeout(300.0, connect=30.0)) as c:
            r = c.post("/api/auth/login", json={"email": acct["email"], "password": acct["password"]})
            if r.status_code != 200:
                print(f"{acct['dataset']}: login failed ({r.status_code})"); continue
            who = re.sub(r"[^a-z0-9]+", "-", acct["dataset"].split()[-1].lower())          # coder1 … from the manifest's dataset name
            sets = [d for d in c.get("/api/datasets").json()["datasets"]
                    if d.get("visibility") != "public" and re.search(a.match, d.get("title") or "", re.I)]   # the account's own
            for d in sets:
                r = c.get(f"/api/datasets/{d['id']}/export")
                if r.status_code != 200:
                    print(f"  {d['title']}: export failed ({r.status_code})"); continue
                data = r.json()
                if not data.get("papers"):
                    print(f"  {d['title']} ({d['id'][:8]}): empty, skipped"); continue
                slug = re.sub(r"[^a-z0-9]+", "-", (d.get("title") or d["id"]).lower()).strip("-")
                path = out / f"{who}-{slug}-{d['id'][:8]}-{day}.json"
                path.write_text(json.dumps(data, ensure_ascii=False))
                papers = data.get("papers") or []
                recs = [rec for p in papers for rec in (p.get("records") or [])]
                print(f"  {d['title']}: {len(papers)} papers, {sum(1 for x in recs if x.get('verification_status') == 'verified')} verified, "
                      f"{sum(1 for x in recs if x.get('verification_status') == 'flagged')} flagged -> {path.name}")
            c.post("/api/auth/logout")
    return 0


if __name__ == "__main__":
    sys.exit(main())
