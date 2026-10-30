#!/usr/bin/env python3
"""The adjudication of the full-text calibration on Metalens, for coder 1: one dataset with every
calibration paper (the union of the three coders' sets), one record each.

    python3 -m scripts.screening.calibration_adjudication [--local URL [--local-n N]]

Each record shows, per criterion, the coders' final labels (the authors' decisions and the
coders' review-page answers applied, as calibration_collect reads them), the authors' decision
where there is one, and the rule check — the model's reading of the paper's abstract and quoted
passages against the criteria and the agreed rules (calibration_review's flags) — with the
full-text judge's probability as the chip. The call is prefilled where every coder who coded the
paper agrees and no flag stands, left empty where they differ. Below the criteria: the coders
one by one (verdict, labels, sample size, note, their review-page answers), the situations the
paper presents (the rule check's tags), the other calibration papers in the same situations with
their labels, and the sample size. The model's quotes come from the calibration import files, so
every criterion still opens its passages in the PDF.

Confidence per criterion orders the queue (triage low first): low when the coders differ, a
flag stands, the authors left it open or nobody labelled it; medium when one coder labelled it;
high when two agree or the authors decided it.

Reads screening/fulltext/T1/{calibration_T1.csv, calibration_review.csv, calibration_decisions.csv,
fulltext_scores.jsonl}, the exports (through calibration_collect.read_exports), the rule-check
cache (metalens/review_cache.jsonl) and metalens/import/<record_id>.json + .pdf.

Writes screening/fulltext/T1/metalens_preset/genai-work-fulltext-t1-adjudication.json (also into
~/.metalens/presets/ when that folder exists), metalens/adjudication/papers/<record_id>.json + .pdf
(hard links to the import PDFs), metalens/adjudication/seed_manifest.json (coder1's account from
the calibration manifest; it holds a password: never committed, mode 600) and
calibration_adjudication.csv (one row per paper: the prefills and levels, tracked).

Seeding metalens.tech (the user's step, from the Metalens worktree with its venv):
    python scripts/seed_accounts.py <repo>/screening/fulltext/T1/metalens/adjudication/seed_manifest.json
"""
import argparse
import csv
import json
import os
import shutil
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .calibration_collect import CRITS, EXPORTS, FULL, answers_text, read_exports  # noqa: E402
from .calibration_review import (CODERS, SHORT, TAGS, cache_key, labelled, labels_of, load_cache,  # noqa: E402
                                 load_decisions, model_readings, verdict)

ROOT = Path(__file__).resolve().parents[2]
PRESET_IN = FULL / "metalens_preset" / "genai-work-fulltext-t1.json"
PRESET_ID = "genai-work-fulltext-t1-adjudication"
PRESET_OUT = FULL / "metalens_preset" / f"{PRESET_ID}.json"
IMPORT = FULL / "metalens" / "import"
OUT = FULL / "metalens" / "adjudication"
PAPERS = OUT / "papers"
MANIFEST_IN = FULL / "metalens" / "calibration" / "seed_manifest.json"
MANIFEST_OUT = OUT / "seed_manifest.json"
CSV_OUT = FULL / "calibration_adjudication.csv"
DATASET = "calibration adjudication coder1"
LABEL = {c: SHORT[c] for c in CRITS}
MAX_SIMILAR = 25


# ------------------------------------------------------------------ the preset

def build_preset():
    """The full-text review preset with the check under each criterion and the coders below."""
    spec = json.loads(PRESET_IN.read_text(encoding="utf-8"))
    spec["id"], spec["version"] = PRESET_ID, 1
    spec["meta"].update({
        "title": "GenAI at work — Work experiments full-text adjudication",
        "tagline": "Settle each calibration paper: the coders' labels, the authors' decisions and the rule check under every criterion, the passages in the PDF.",
        "description": "Adjudication of the full-text calibration (Work experiments) of the systematic review of generative AI at work. "
                       "Each criterion shows the coders' final labels, the authors' decision where there is one, and a model's check of the labels "
                       "against the criteria and the agreed rules; the call is prefilled where the coders agree and nothing stands against it. "
                       "Inclusion is derived in code: all four criteria true, then the size rules."})
    by_name = {f["name"]: f for f in spec["entries"]["fields"]}
    fields = []
    for c in CRITS:
        f = dict(by_name[c])
        f["help"] = f["help"].split(". Not prefilled")[0] + ". Prefilled where the coders agree and nothing stands against it; empty where they differ: decide from the paper."
        fields.append(f)
        fields.append({"name": f"{c}_review", "type": "text", "label": f"{LABEL[c]}: review", "evidence": "none",
                       "help": "the coders' final labels on this criterion, the authors' decision if any, and the rule check: a model's reading of the "
                               "abstract and the quoted passages against the criteria and the rules agreed (R1 to R7), with the coder's answer where they were asked"})
        fields.append({"name": f"{c}_p", "type": "number", "label": f"{LABEL[c]}: model probability", "evidence": "none",
                       "help": "the full-text judge's probability that the criterion is met (its own reading of the paper, not the coders')"})
    fields.append(by_name["t1_n"])
    fields += [
        {"name": "coders", "type": "text", "label": "The coders", "evidence": "none",
         "help": "one line per coder who coded the paper: role, status, verdict, the four labels, the sample size, their note, and what they answered on their review page"},
        {"name": "situations", "type": "list", "label": "Situations", "evidence": "none",
         "help": "the situations the paper presents, tagged by the rule check (" + "; ".join(f"{t}: {d}" for t, (c, d) in TAGS.items())
                 + "); sort the grid by this column to see the papers in one situation together"},
        {"name": "similar_cases", "type": "text", "label": "Similar cases", "evidence": "none",
         "help": "the other calibration papers in the same situations, with the coders' final labels on the criterion the situation bears on"},
        by_name["review_notes"],
        by_name["flagged_because"],
    ]
    spec["entries"]["fields"] = fields
    spec["entries"]["help"] = "exactly one per paper: the four Work experiments criteria, adjudicated"
    spec["entries"]["title"] = "Work experiments full-text adjudication"
    shown = ["t1_n", "coders", "situations", "similar_cases", "review_notes"]
    spec["display"]["review"] = {"layout": "criteria", "blind": False,
                                 "criteria": [{"call": c, "probability": f"{c}_p", "reasoning": f"{c}_review"} for c in CRITS],
                                 "quotes": "mixed", "fields": shown}
    spec["display"]["tabs"] = [{"id": "criteria", "label": "Criteria", "fields": list(CRITS) + shown},
                               {"id": "check", "label": "Check", "fields": [x for c in CRITS for x in (f"{c}_review", f"{c}_p")] + ["flagged_because"]}]
    return spec


# ------------------------------------------------------------------ the records

def status_word(g):
    return g.get("status") or "unverified"


def decided_text(d):
    return f"Decided {d['value']} by {d['by']} on {d['decided_at']}: {d['note']}"


def as_int(n):
    """A coder's sample size as an integer: 27, 27.0 or "27"; None for "-", "-1", "" or nothing."""
    try:
        x = float(str(n).strip())
    except ValueError:
        return None
    return int(x) if x >= 0 and x == int(x) else None


def strip_short(crit, detail):
    """The flag details start with the criterion's short label: drop it."""
    for pre in (f"{SHORT.get(crit, crit)}: ", "n: "):
        if detail.startswith(pre):
            return detail[len(pre):]
    return detail


def build_record(rid, s, coders, got, flags, checks, decisions, models, base):
    """One import file: the calibration import's metadata and quotes, the adjudication cells."""
    labs = {c: labels_of(got[(c, rid)]["values"]) for c in coders}
    ns = {c: got[(c, rid)]["values"].get("t1_n") for c in coders}
    role = lambda c: "primary" if s["primary"] == c else "second" if s["second"] == c else "extra"
    entry, conf, levels = {}, {}, {}
    for crit in CRITS:
        vals = {labs[c][crit] for c in coders if labs[c][crit]}
        d = decisions.get((rid, crit))
        fl = [f for f in flags if f["criterion"] == crit]
        answered = [c for c in coders if labs[c][crit]]
        parts = [" · ".join(f"{c} ({role(c)}, {status_word(got[(c, rid)])}): {labs[c][crit] or 'not answered'}" for c in coders)
                 + (" — the coders differ." if len(vals) > 1 else " — the coders agree." if len(answered) > 1 and len(vals) == 1 else "")]
        if d:
            parts.append(decided_text(d) + ".")
        for f in fl:
            parts.append(f"⚑ {f['coder']}'s label, {f['flag'].replace('_', ' ')}" + (" (R7, parked)" if f["kind"] == "parked" else "") + f": {strip_short(crit, f['detail'])}")
        entry[f"{crit}_review"] = " ".join(parts)
        m = models.get(rid)
        entry[f"{crit}_p"] = round(m["judge"][crit], 2) if m else None
        if d and d["value"] in ("true", "false"):
            entry[crit], level, why = d["value"], "high", "decided by the authors"
        elif d and d["value"] == "open":
            entry[crit], level, why = None, "low", "left open by the authors"
        elif len(vals) > 1:
            entry[crit], level, why = None, "low", "the coders differ"
        elif not vals and any("false" in labs[c].values() for c in coders):
            entry[crit], level, why = None, "medium", "not answered: the coders stop at the first false"
        elif not vals:
            entry[crit], level, why = None, "low", "not labelled yet"
        elif any(f["kind"] == "rule" for f in fl):
            entry[crit], level, why = None, "low", "a flag stands against the label"
        elif len(answered) == 1:
            entry[crit], level, why = next(iter(vals)), "medium", "one coder"
        else:
            entry[crit], level, why = next(iter(vals)), "high", "the coders agree"
        conf[crit] = {"level": level, "notes": why}
        levels[crit] = level
    # the sample size: the decided n, else the coders' when they agree
    dn = decisions.get((rid, "t1_n"))
    nvals = {as_int(n) for n in ns.values() if as_int(n) is not None}
    nflags = [f for f in flags if f["criterion"] == "t1_n"]
    entry["t1_n"] = int(dn["value"]) if dn and str(dn["value"]).lstrip("-").isdigit() else (next(iter(nvals)) if len(nvals) == 1 else None)
    conf["n"] = {"level": "low" if nflags or (dn is None and len(nvals) != 1) else "high",
                 "notes": " · ".join(f"{c}: {as_int(ns[c]) if as_int(ns[c]) is not None else 'not stated'}" for c in coders)
                 + (f". {decided_text(dn)}." if dn else "") + "".join(f" ⚑ {f['coder']}, {f['flag'].replace('_', ' ')}: {strip_short('t1_n', f['detail'])}" for f in nflags)}
    # the coders, one by one
    lines = []
    for c in coders:
        g, lab = got[(c, rid)], labs[c]
        v = verdict(lab).upper() if labelled(lab) else "INCOMPLETE"
        lines.append(f"{c} · {role(c)} · {status_word(g)} · {v} — " + " · ".join(f"{LABEL[k]} {lab[k] or '–'}" for k in CRITS)
                     + f" · n {as_int(ns[c]) if as_int(ns[c]) is not None else '–'}")
        note = (g["values"].get("review_notes") or "").strip()
        if note:
            lines.append(f"   note: {note}")
        if g.get("decided"):
            lines.append("   cells replaced by the authors' decisions: " + ", ".join(LABEL.get(k, k) for k in g["decided"]))
        if g.get("answers"):
            lines.append("   on their review page: " + answers_text(g))
    for f in flags:
        if not f["criterion"]:
            lines.append(f"⚑ {f['coder']}, {f['flag'].replace('_', ' ')}: {f['detail']}")
    entry["coders"] = "\n".join(lines)
    # situations and the similar cases
    sits = sorted({t for c in coders for t in (checks.get((c, rid)) or {}).get("situations") or []})
    entry["situations"] = sits
    sim = []
    for t in sits:
        crit = TAGS[t][0]
        others = sorted(r2 for r2, ts in base["situations"].items() if t in ts and r2 != rid)
        head = f"{t} — {TAGS[t][1]} ({LABEL[crit]}): {len(others)} other paper{'s' if len(others) != 1 else ''}"
        rows = []
        for r2 in others[:MAX_SIMILAR]:
            labs2 = base["labels"][r2]
            d2 = decisions.get((r2, crit))
            rows.append(f"   {r2} {base['title'][r2][:70]} — " + ", ".join(f"{c2} {labs2[c2][crit] or '–'}" for c2 in base["coders"][r2])
                        + (f" (decided {d2['value']})" if d2 else ""))
        if len(others) > MAX_SIMILAR:
            rows.append(f"   … and {len(others) - MAX_SIMILAR} more (sort the grid by Situations)")
        sim.append("\n".join([head] + rows))
    entry["similar_cases"] = "\n".join(sim)
    g1 = got.get(("coder1", rid))
    entry["review_notes"] = (g1["values"].get("review_notes") or None) if g1 else None
    src = json.loads((IMPORT / f"{rid}.json").read_text(encoding="utf-8"))
    entry["flagged_because"] = (src.get("screening") or [{}])[0].get("flagged_because") or ""
    entry["confidence"] = conf
    return ({"paper_metadata": src["paper_metadata"], "screening": [entry], "evidence": src.get("evidence") or [],
             "source_pdf": f"{rid}.pdf"}, levels)


def write_manifest():
    """coder1's account from the calibration manifest, pointed at the adjudication preset and papers."""
    if not MANIFEST_IN.exists():
        print(f"   no {MANIFEST_IN.relative_to(ROOT)}: the seed manifest is not written", file=sys.stderr)
        return False
    m = json.loads(MANIFEST_IN.read_text(encoding="utf-8"))
    acct = next((a for a in m.get("accounts") or [] if "coder1" in (a.get("dataset") or "")), None)
    if not acct:
        print("   no coder1 account in the calibration manifest: the seed manifest is not written", file=sys.stderr)
        return False
    out = {"base": m.get("base") or "https://metalens.tech",
           "preset": os.path.relpath(PRESET_OUT, OUT), "papers": "papers",
           "produced_by": "calibration adjudication: the coders' final labels, the authors' decisions, the rule check; the model's quotes",
           "accounts": [{"email": acct["email"], "password": acct["password"], "dataset": DATASET}]}
    MANIFEST_OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    os.chmod(MANIFEST_OUT, 0o600)
    return True


def local_import(url, n, spec, ids):
    """A look at the result on a local engine: the preset, a dataset, the first n papers."""
    import httpx
    c = httpx.Client(base_url=url, timeout=httpx.Timeout(600.0, connect=10.0), headers={"X-Session-Id": "dashboard-build"})
    title = spec["meta"]["title"]
    schema = None
    for row in c.get("/api/presets", params={"usage": "import"}).json()["presets"]:
        if (((row.get("spec") or {}).get("meta") or {}).get("title") or row.get("title")) == title:
            schema = row["schema_id"]
    if not schema:
        r = c.post("/api/presets", json={"spec": spec, "visibility": "private", "keep_id": True})
        r.raise_for_status()
        schema = r.json()["schema_id"]
    ds = next((d["id"] for d in c.get("/api/datasets").json()["datasets"] if d["title"] == f"{DATASET} (local test)" and d.get("schema_id") == schema), None)
    if not ds:
        r = c.post("/api/datasets", json={"title": f"{DATASET} (local test)", "schema_id": schema, "visibility": "private"})
        r.raise_for_status()
        ds = r.json()["id"]
    have = {d.get("filename"): d.get("document_id") or d.get("id") for d in c.get("/api/documents", params={"dataset": ds, "limit": 5000}).json()["documents"]}
    for rid in ids[:n]:
        if f"{rid}.pdf" in have:
            c.delete(f"/api/documents/{have[f'{rid}.pdf']}")
        data = {"result": (PAPERS / f"{rid}.json").read_text(encoding="utf-8"), "schema_id": schema, "dataset_id": ds, "produced_by": "adjudication test"}
        r = c.post("/api/ingest-pdf", data=data, files={"pdf": (f"{rid}.pdf", (PAPERS / f"{rid}.pdf").read_bytes(), "application/pdf")})
        j = r.json() if r.status_code == 200 else {}
        print(f"   {rid}: {r.status_code} {j.get('n_records')} record(s), {j.get('n_highlights')} quote(s) located, {j.get('n_issues')} issue(s)" if j else f"   {rid}: {r.status_code} {r.text[:200]}")
    print(f"   {url}/dataset?id={ds}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--local", help="also import the first papers into a local engine at this URL, for a look")
    ap.add_argument("--local-n", type=int, default=4)
    a = ap.parse_args()
    sample = {r["record_id"]: r for r in csv.DictReader((FULL / "calibration_T1.csv").open()) if r["role"] == "sample"}
    got = read_exports(EXPORTS)
    flags_by = defaultdict(list)
    for f in csv.DictReader((FULL / "calibration_review.csv").open(encoding="utf-8")):
        if f["kind"] in ("rule", "parked"):
            flags_by[f["record_id"]].append(f)
    cache = load_cache()
    checks = {}
    for (coder, rid), g in got.items():
        line = cache.get(cache_key(coder, rid, g["values"]))
        if line:
            checks[(coder, rid)] = line["answer"]
    decisions, models = load_decisions(), model_readings()
    ids = sorted(set(sample) | {rid for (_, rid) in got})
    coders_of = {rid: [c for c in ("primary", "second") if sample.get(rid, {}).get(c) and (sample[rid][c], rid) in got] for rid in ids}
    coders_of = {rid: [sample[rid][k] for k in cs] + [c for c in CODERS if (c, rid) in got and c not in (sample[rid][k] for k in cs)] for rid, cs in coders_of.items()}
    base = {"labels": {rid: {c: labels_of(got[(c, rid)]["values"]) for c in coders_of[rid]} for rid in ids},
            "coders": coders_of,
            "title": {rid: sample.get(rid, {}).get("title") or "" for rid in ids},
            "situations": {rid: {t for c in coders_of[rid] for t in (checks.get((c, rid)) or {}).get("situations") or []} for rid in ids}}
    spec = build_preset()
    PRESET_OUT.write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding="utf-8")
    home = Path.home() / ".metalens" / "presets"
    if home.is_dir():
        shutil.copy(PRESET_OUT, home / PRESET_OUT.name)
    PAPERS.mkdir(parents=True, exist_ok=True)
    rows, missing = [], []
    for rid in ids:
        if not (IMPORT / f"{rid}.json").exists() or not (IMPORT / f"{rid}.pdf").exists():
            missing.append(rid)
            continue
        rec, levels = build_record(rid, sample[rid], coders_of[rid], got, flags_by.get(rid, []), checks, decisions, models, base)
        (PAPERS / f"{rid}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
        pdf = PAPERS / f"{rid}.pdf"
        if not pdf.exists():
            try:
                os.link(IMPORT / f"{rid}.pdf", pdf)
            except OSError:
                shutil.copy(IMPORT / f"{rid}.pdf", pdf)
        e = rec["screening"][0]
        rows.append({"record_id": rid, "title": base["title"][rid], "coders": "+".join(coders_of[rid]),
                     **{c: e[c] or "" for c in CRITS}, **{f"{c}_level": levels[c] for c in CRITS},
                     "t1_n": e["t1_n"] if e["t1_n"] is not None else "", "situations": "|".join(e["situations"]),
                     "flags": len(flags_by.get(rid, [])),
                     "low": sum(1 for c in CRITS if levels[c] == "low")})
    cols = ["record_id", "title", "coders"] + list(CRITS) + [f"{c}_level" for c in CRITS] + ["t1_n", "situations", "flags", "low"]
    with CSV_OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    manifest = write_manifest()
    lv = defaultdict(int)
    for r in rows:
        for c in CRITS:
            lv[r[f"{c}_level"]] += 1
    print(f"{len(rows)} papers -> {PAPERS.relative_to(ROOT)} (preset {PRESET_OUT.relative_to(ROOT)}{', copied to ~/.metalens/presets' if home.is_dir() else ''}); "
          f"criteria prefilled {sum(1 for r in rows for c in CRITS if r[c])} of {4 * len(rows)}; levels {dict(lv)}; "
          f"papers with a low criterion {sum(1 for r in rows if r['low'])}; summary {CSV_OUT.relative_to(ROOT)}"
          + (f"; manifest {MANIFEST_OUT.relative_to(ROOT)} (mode 600, ignored by git)" if manifest else ""))
    if missing:
        print(f"   no import file or PDF for {len(missing)}: {', '.join(missing)}")
    if a.local:
        local_import(a.local, a.local_n, spec, [r["record_id"] for r in sorted(rows, key=lambda r: -r["low"])])
    return 0


if __name__ == "__main__":
    sys.exit(main())
