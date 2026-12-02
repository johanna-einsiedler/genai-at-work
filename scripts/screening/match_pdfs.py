#!/usr/bin/env python3
"""Which record is a PDF that somebody downloaded by hand? (2 Dec 2026)

    python3 -I scripts/screening/match_pdfs.py --folder DIR --out LIST.csv [--known HASHES.json]

PDFs downloaded by hand carry the publisher's file name ("1-s2.0-S0003687026000141-main.pdf", "3706598.3714082.pdf"),
not a record id. This reads the first pages of every PDF in DIR (files from outside: run it with -I; it imports nothing
of the repository) and looks the paper up among the records the three screenings kept at the abstract:

    T3     screening/abstract/T3/queues/fulltext_queue.csv       the labour-market tier's kept records
    wide   screening/scopes/no_design/wider_kept.jsonl           the widened T1 search's kept records
    pool   screening/abstract/queues/fulltext_queue.csv          the pool's kept records, and
           screening/fulltext/T1/missing_pdfs_20261202.csv       the list of pool PDFs still wanted

A match is, in this order: a DOI that stands in the file's name, its metadata or its first two pages and is a record's
DOI ("doi"); the SSRN number in the file's name or on its first pages, where a record's DOI or link carries it ("SSRN
number": a working paper's title often changes between versions); an arXiv number likewise ("arxiv"); a record's title standing in the first two pages, compared without
spaces and punctuation ("title in text"); or at least 0.85 of a title's words on the first page ("title words 0.xx",
to be looked at). A DOI match also says how many of the title's words the first page holds: a DOI on a first page can
be a cited paper's, so a DOI match with few title words is "doi only" and wants a look. A file named by a record id is
that record. `title_words` is the share of the matched record's title words (longer than three letters) that the first
page holds, whatever the route: a low share under an SSRN number or a DOI is a retitled version or a wrong record, to
be looked at. One row per file and matched record; a file that matches nothing has an empty record_id. Files with the
same content are listed once, with the other names in `same_as`. Nothing is copied, renamed or deleted.
"""
import argparse
import csv
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOI = re.compile(r"10\.\d{4,9}/[^\s\"<>{}|\\^`\[\]]+", re.I)
ARXIV = re.compile(r"arxiv:\s*(\d{4}\.\d{4,5})", re.I)
ID_NAME = re.compile(r"^(nd)?[0-9a-f]{10,12}$")
SSRN_DOI = re.compile(r"^10\.2139/ssrn\.(\d+)$")
SSRN_URL = re.compile(r"ssrn\.com/.*abstract(?:_id)?=(\d+)", re.I)
SSRN_FILE = re.compile(r"ssrn[-_ ]?(\d{6,8})", re.I)
SSRN_STAMP = re.compile(r"Electronic copy available at:\s*https?://ssrn\.com/abstract=(\d+)", re.I)


def norm_doi(d):
    d = unicodedata.normalize("NFKC", d or "").strip().lower()
    d = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", d)
    return d.rstrip(".,;:)]}'\"")


def words(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z0-9]+", t)


def squash(t):
    return "".join(words(t))


def records():
    """{set: [{record_id, title, doi, arxiv}]}"""
    out = {"T3": [], "wide": [], "pool": []}
    f = ROOT / "screening/abstract/T3/queues/fulltext_queue.csv"
    if f.exists():
        out["T3"] = [{"record_id": r["record_id"], "title": r["title"], "doi": norm_doi(r.get("doi")), "arxiv": "", "url": r.get("url") or ""} for r in csv.DictReader(f.open(encoding="utf-8"))]
    f = ROOT / "screening/scopes/no_design/wider_kept.jsonl"
    if f.exists():
        for l in f.open(encoding="utf-8"):
            r = json.loads(l)
            out["wide"].append({"record_id": r["record_id"], "title": r.get("title") or "", "doi": norm_doi(r.get("doi")), "arxiv": str(r.get("arxiv_id") or "").split("v")[0]})
    seen = set()
    for f in (ROOT / "screening/abstract/queues/fulltext_queue.csv", ROOT / "screening/fulltext/T1/missing_pdfs_20261202.csv"):
        if f.exists():
            for r in csv.DictReader(f.open(encoding="utf-8-sig")):
                if r["record_id"] not in seen and not r["record_id"].startswith("nd"):
                    seen.add(r["record_id"]); out["pool"].append({"record_id": r["record_id"], "title": r["title"], "doi": norm_doi(r.get("doi")), "arxiv": "", "url": r.get("url") or r.get("link") or ""})
    return out


def read(path, PdfReader):
    """(pages, text of the first two pages, text of the first page, the file's metadata as one string)"""
    try:
        rd = PdfReader(str(path))
        n = len(rd.pages)
        first = [(rd.pages[i].extract_text() or "") for i in range(min(2, n))]
        meta = " ".join(str(v) for v in (rd.metadata or {}).values() if isinstance(v, str))[:2000]
        return n, "\n".join(first), (first[0] if first else ""), meta
    except Exception as e:  # noqa: BLE001
        return 0, "", "", f"unreadable: {type(e).__name__}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--folder", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--skip-id-names", action="store_true", help="leave out files whose name is a record id (the fetched ones)")
    a = ap.parse_args()
    try:
        from pypdf import PdfReader
    except ImportError:                                            # under -I the user's packages are not on the path: add that one folder
        import site
        sys.path.append(site.getusersitepackages())
        from pypdf import PdfReader
    recs = records()
    by_doi, by_arxiv, by_ssrn, titles = {}, {}, {}, []
    for s, rows in recs.items():
        for r in rows:
            if r["doi"]:
                by_doi.setdefault(r["doi"], []).append((s, r))
            for num in set(SSRN_DOI.findall(r["doi"]) + SSRN_URL.findall(r.get("url") or "")):
                by_ssrn.setdefault(num, []).append((s, r))
            if r["arxiv"]:
                by_arxiv.setdefault(r["arxiv"], []).append((s, r))
            w = words(r["title"])
            if len(w) >= 4:
                titles.append((squash(r["title"]), {x for x in w if len(x) > 3}, s, r))
    by_id = {r["record_id"]: (s, r) for s, rows in recs.items() for r in rows}
    files = sorted(p for p in Path(a.folder).rglob("*.pdf") if not p.name.startswith("._"))
    if a.skip_id_names:
        files = [p for p in files if not ID_NAME.match(p.stem)]
    seen, rows = {}, []
    for n, p in enumerate(files, 1):
        h = hashlib.sha1(p.read_bytes()).hexdigest()
        if h in seen:
            seen[h]["same_as"].append(p.name); continue
        pages, two, first, meta = read(p, PdfReader)
        base = {"file": p.name, "same_as": [], "sha1": h, "pages": pages}
        seen[h] = base
        sq2, w1 = squash(two), set(words(first))
        share = lambda tw: (len(tw & w1) / len(tw)) if tw else 0.0
        found = []                                                 # (set, record, how)
        if ID_NAME.match(p.stem) and p.stem in by_id:
            s, r = by_id[p.stem]; found.append((s, r, "file name is the record id"))
        if not found:
            name = p.stem.replace("_", "/", 1) if re.match(r"^10\.\d{4,9}_", p.stem) else ("10.1145/" + p.stem if re.fullmatch(r"\d{7}(\.\d{7})?", p.stem) else "")
            dois = [norm_doi(x) for x in ([name] if name else []) + DOI.findall(meta) + DOI.findall(two)]
            dois += [norm_doi(x.replace(" ", "")) for x in re.findall(r"10\.\d{4,9}/\s?[^\s\"<>]+", two)]
            for d in dict.fromkeys(dois):
                for cand in (d, d.rstrip(".").rsplit(".pdf", 1)[0]):
                    if cand in by_doi:
                        for s, r in by_doi[cand]:
                            tw = {x for x in words(r["title"]) if len(x) > 3}
                            found.append((s, r, "doi" if share(tw) >= 0.6 else f"doi only (title words {share(tw):.2f})"))
                        break
                if found:
                    break
        if not found:
            for num in dict.fromkeys(SSRN_FILE.findall(p.stem) + SSRN_STAMP.findall(two)):
                for s, r in by_ssrn.get(num, []):
                    found.append((s, r, "SSRN number"))
                if found:
                    break
        if not found:
            for x in ARXIV.findall(two) + ARXIV.findall(meta):
                for s, r in by_arxiv.get(x, []):
                    found.append((s, r, "arxiv"))
                if found:
                    break
        if not found and sq2:
            hits = [(len(sq), s, r) for sq, tw, s, r in titles if len(sq) >= 25 and sq in sq2]
            if hits:
                top = max(h[0] for h in hits)
                found = [(s, r, "title in text") for ln, s, r in hits if ln == top]
        if not found and w1:
            best = max(((share(tw), s, r) for sq, tw, s, r in titles if len(tw) >= 4), key=lambda x: x[0], default=None)
            if best and best[0] >= 0.85:
                found = [(s, r, f"title words {x[0]:.2f}") for x in [best] for s, r in [(x[1], x[2])]]
        if not found:
            rows.append({**base, "set": "", "record_id": "", "how": "no match" if two.strip() else ("no text on the first pages" if pages else meta or "unreadable"), "title": " ".join(first.split())[:140]})
        for s, r, how in dict.fromkeys((s, r["record_id"], how) for s, r, how in found):
            t = by_id[r][1]["title"] if r in by_id else ""
            rows.append({**base, "set": s, "record_id": r, "how": how, "title_words": f"{share({x for x in words(t) if len(x) > 3}):.2f}" if w1 else "", "title": t})
        if n % 50 == 0:
            print(f"   {n}/{len(files)}", flush=True)
    for r in rows:
        r["same_as"] = "; ".join(seen[r["sha1"]]["same_as"])
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["file", "same_as", "pages", "set", "record_id", "how", "title_words", "title", "sha1"]); w.writeheader(); w.writerows(rows)
    distinct = len(seen)
    matched = {r["sha1"] for r in rows if r["record_id"]}
    print(f"{len(files)} PDFs, {distinct} distinct: {len(matched)} matched to a record, {distinct - len(matched)} not -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
