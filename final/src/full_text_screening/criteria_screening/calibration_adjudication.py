#!/usr/bin/env python3
"""The adjudication of the full-text calibration on Metalens, for coder 1: one dataset with the
calibration papers that need a look, one record each.

    python3 -m scripts.screening.calibration_adjudication [--local URL [--local-n N]]

A paper is in the dataset when, on some criterion, (a) two coders answered and differ (and the
authors have not decided it), (b) a coder labelled a paper in the same situation the other way
(a likely inconsistency of that coder's own labelling), or (c) a possible rule violation is
flagged (calibration_review's rule flags; a label differing from an authors' decision is not
one); also when two coders gave different sample sizes. Nothing of the model's confidence is
shown: no judge probability, no chip.

Each record shows, per criterion, the coders' final labels (the authors' decisions and the
coders' review-page answers applied, as calibration_collect reads them; both labels when two
coded), the authors' decision where there is one, then ⚑ every possible rule violation (the
model's reading of the abstract and the quoted passages against the criteria and the rules
R1 to R7, with the coder's answer where they were asked) and ≠ every inconsistency: the other
papers in the same situation where the same coder labelled the criterion the other way, with
that coder's note there. The call is prefilled where every coder who coded the paper agrees
and nothing stands against it, left empty otherwise. Below the criteria: the coders one by one
(verdict, labels, sample size, note, their review-page answers), the situations the paper
presents (the rule check's tags), the inconsistencies per coder, and the sample size. The
model's quotes come from the calibration import files, so every criterion still opens its
passages in the PDF.

Confidence per criterion orders the queue (triage low first): low when the coders differ, a
flag or an inconsistency stands, the authors left it open or nobody labelled it; medium when
one coder labelled it; high when two agree or the authors decided it.

Reads screening/fulltext/T1/{calibration_T1.csv, calibration_review.csv, calibration_decisions.csv},
the exports (through calibration_collect.read_exports), the rule-check
cache (metalens/review_cache.jsonl) and metalens/import/<record_id>.json + .pdf.

Writes screening/fulltext/T1/metalens_preset/genai-work-fulltext-t1-adjudication.json (also into
~/.metalens/presets/ when that folder exists), metalens/adjudication/papers/<record_id>.json + .pdf
(hard links to the import PDFs), metalens/adjudication/seed_manifest.json (coder1's account from
the calibration manifest; it holds a password: never committed, mode 600) and
calibration_adjudication.csv (one row per calibration paper, included or not, with the reasons; tracked).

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
VERSION = 2                 # bumped with every change of the preset: the seeding script reuses a preset and a dataset by title
DATASET = f"calibration adjudication v{VERSION} coder1"
LABEL = {c: SHORT[c] for c in CRITS}
MAX_SIMILAR = 25


# ------------------------------------------------------------------ the preset

def build_preset():
    """The full-text review preset with the check under each criterion and the coders below."""
    spec = json.loads(PRESET_IN.read_text(encoding="utf-8"))
    spec["id"], spec["version"] = PRESET_ID, VERSION
    spec["meta"].update({
        "title": f"GenAI at work — Work experiments full-text adjudication v{VERSION}",
        "tagline": "Settle the calibration papers that need a look: the coders' labels, possible rule violations and inconsistencies under every criterion, the passages in the PDF.",
        "description": "Adjudication of the full-text calibration (Work experiments) of the systematic review of generative AI at work: the papers "
                       "where two coders disagree, a coder labelled a similar paper the other way, or a label may break an agreed rule. "
                       "Each criterion shows the coders' final labels and the authors' decision where there is one, then the possible rule "
                       "violations (⚑) and the inconsistencies (≠); the call is prefilled where the coders agree and nothing stands against it. "
                       "Inclusion is derived in code: all four criteria true, then the size rules."})
    by_name = {f["name"]: f for f in spec["entries"]["fields"]}
    fields = []
    for c in CRITS:
        f = dict(by_name[c])
        f["help"] = f["help"].split(". Not prefilled")[0] + ". Prefilled where the coders agree and nothing stands against it; empty where they differ: decide from the paper."
        fields.append(f)
        fields.append({"name": f"{c}_review", "type": "text", "label": f"{LABEL[c]}: review", "evidence": "none",
                       "help": "the coders' final labels on this criterion and the authors' decision if any; then ⚑ each possible rule violation (a model's "
                               "reading of the abstract and the quoted passages against the criteria and the rules agreed, R1 to R7, with the coder's "
                               "answer where they were asked) and ≠ each inconsistency (another paper in the same situation that the same coder "
                               "labelled the other way, with their note there)"})
    fields.append(by_name["t1_n"])
    fields += [
        {"name": "coders", "type": "text", "label": "The coders", "evidence": "none",
         "help": "one line per coder who coded the paper: role, status, verdict, the four labels, the sample size, their note, and what they answered on their review page"},
        {"name": "situations", "type": "list", "label": "Situations", "evidence": "none",
         "help": "the situations the paper presents, tagged by the rule check (" + "; ".join(f"{t}: {d}" for t, (c, d) in TAGS.items())
                 + "); sort the grid by this column to see the papers in one situation together"},
        {"name": "inconsistencies", "type": "text", "label": "Inconsistencies", "evidence": "none",
         "help": "per coder and criterion, the other calibration papers in the same situation that this coder labelled the other way, with their note there"},
        by_name["review_notes"],
        by_name["flagged_because"],
    ]
    spec["entries"]["fields"] = fields
    spec["entries"]["help"] = "exactly one per paper: the four Work experiments criteria, adjudicated"
    spec["entries"]["title"] = "Work experiments full-text adjudication"
    shown = ["t1_n", "coders", "situations", "inconsistencies", "review_notes"]
    spec["display"]["review"] = {"layout": "criteria", "blind": False,
                                 "criteria": [{"call": c, "reasoning": f"{c}_review"} for c in CRITS],
                                 "quotes": "mixed", "fields": shown}
    spec["display"]["tabs"] = [{"id": "criteria", "label": "Criteria", "fields": list(CRITS) + shown},
                               {"id": "check", "label": "Check", "fields": [f"{c}_review" for c in CRITS] + ["flagged_because"]}]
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


OTHER = {"true": "false", "false": "true"}
DECIDED_FLAGS = {"decided_otherwise", "n_decided_otherwise"}      # a label differing from an authors' decision: settled, not a violation


MIN_MAJORITY = 3            # a coder's labelling in a situation counts as settled from this many papers the one way …
MAX_MINORITY = 1 / 3        # … and a label is an inconsistency when fewer than this share of their papers in it go the other way
MAX_LISTED = 8


def inconsistent(rid, coder, crit, label, base):
    """[(tags, n_other, n_all, [(rid2, note2), …])]: the situations of this paper, bearing on `crit`,
    in which the same coder labelled most other papers the other way — at least MIN_MAJORITY
    of them, this label's side under MAX_MINORITY of their papers in the situation."""
    if not label:
        return []
    out = {}
    for t in sorted(base["situations"].get(rid) or ()):
        if TAGS[t][0] != crit:
            continue
        own = {rid2: (base["labels"].get(rid2) or {}).get(coder, {}).get(crit) for rid2, ts in base["situations"].items() if t in ts}
        own = {r2: l for r2, l in own.items() if l in ("true", "false")}
        other = sorted(r2 for r2, l in own.items() if l != label)
        if len(other) >= MIN_MAJORITY and (len(own) - len(other)) / len(own) < MAX_MINORITY:
            key = tuple(other)
            out.setdefault(key, [[], len(other), len(own)])[0].append(t)
    return [(tags, n_other, n_all, [(r2, (base["notes"].get(r2) or {}).get(coder) or "") for r2 in other])
            for other, (tags, n_other, n_all) in out.items()]


def where_text(base, others, with_notes=3):
    """The other papers, capped, the first few with the coder's note there."""
    parts = []
    for i, (r2, note2) in enumerate(others[:MAX_LISTED]):
        parts.append(f"{r2} “{base['title'][r2][:60]}”" + (f" (note: {note2[:160]})" if note2 and i < with_notes else ""))
    if len(others) > MAX_LISTED:
        parts.append(f"and {len(others) - MAX_LISTED} more")
    return ", ".join(parts)


def build_record(rid, s, coders, got, flags, checks, decisions, base):
    """One import file: the calibration import's metadata and quotes, the adjudication cells.
    Returns (record, levels, reasons): the reasons the paper needs a look (empty: it does not)."""
    labs = {c: labels_of(got[(c, rid)]["values"]) for c in coders}
    ns = {c: got[(c, rid)]["values"].get("t1_n") for c in coders}
    role = lambda c: "primary" if s["primary"] == c else "second" if s["second"] == c else "extra"
    entry, conf, levels, reasons, incons = {}, {}, {}, [], defaultdict(list)
    for crit in CRITS:
        vals = {labs[c][crit] for c in coders if labs[c][crit]}
        d = decisions.get((rid, crit))
        fl = [f for f in flags if f["criterion"] == crit and f["flag"] not in DECIDED_FLAGS]
        answered = [c for c in coders if labs[c][crit]]
        parts = [" · ".join(f"{c} ({role(c)}, {status_word(got[(c, rid)])}): {labs[c][crit] or 'not answered'}" for c in coders)
                 + (" — the coders differ." if len(vals) > 1 else " — the coders agree." if len(answered) > 1 and len(vals) == 1 else "")]
        if d:
            parts.append(decided_text(d) + ".")
        for f in fl:
            parts.append(f"⚑ possible rule violation — {f['coder']}'s label, {f['flag'].replace('_', ' ')}" + (" (R7, parked)" if f["kind"] == "parked" else "") + f": {strip_short(crit, f['detail'])}")
        for c in coders:
            for tags, n_other, n_all, others in inconsistent(rid, c, crit, labs[c][crit], base):
                incons[c].append((crit, tags, n_other, n_all, others))
                parts.append(f"≠ {c} labelled {labs[c][crit]} here but {OTHER[labs[c][crit]]} on {n_other} of their {n_all} papers in this situation "
                             f"({', '.join(tags)}): {where_text(base, others)}.")
        entry[f"{crit}_review"] = " ".join(parts)
        if len(vals) > 1 and not (d and d["value"] in ("true", "false")):
            reasons.append(f"{LABEL[crit]}: the coders differ")
        if fl:
            reasons.append(f"{LABEL[crit]}: possible rule violation ({', '.join(sorted({f['flag'] for f in fl}))})")
        if any(x[0] == crit for xs in incons.values() for x in xs):
            reasons.append(f"{LABEL[crit]}: inconsistency ({', '.join(sorted({c for c, xs in incons.items() if any(x[0] == crit for x in xs)}))})")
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
            entry[crit], level, why = None, "low", "a possible rule violation stands against the label"
        elif any(x[0] == crit for xs in incons.values() for x in xs):
            entry[crit], level, why = None, "low", "a coder labelled a similar paper the other way"
        elif len(answered) == 1:
            entry[crit], level, why = next(iter(vals)), "medium", "one coder"
        else:
            entry[crit], level, why = next(iter(vals)), "high", "the coders agree"
        conf[crit] = {"level": level, "notes": why}
        levels[crit] = level
    # the sample size: the decided n, else the coders' when they agree
    dn = decisions.get((rid, "t1_n"))
    nvals = {as_int(n) for n in ns.values() if as_int(n) is not None}
    nflags = [f for f in flags if f["criterion"] == "t1_n" and f["flag"] not in DECIDED_FLAGS]
    if len(nvals) > 1 and not dn:
        reasons.append("n: the coders differ")
    if nflags:
        reasons.append("n: possible rule violation (" + ", ".join(sorted({f["flag"] for f in nflags})) + ")")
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
        if not f["criterion"] and f["flag"] not in DECIDED_FLAGS:
            lines.append(f"⚑ possible rule violation — {f['coder']}, {f['flag'].replace('_', ' ')}: {f['detail']}")
            reasons.append(f"paper: possible rule violation ({f['flag']})")
    entry["coders"] = "\n".join(lines)
    # situations and the inconsistencies
    sits = sorted({t for c in coders for t in (checks.get((c, rid)) or {}).get("situations") or []})
    entry["situations"] = sits
    blocks = []
    for c in coders:
        for crit, tags, n_other, n_all, others in incons[c]:
            blocks.append(f"{c} · {LABEL[crit]} {labs[c][crit]} here, {OTHER[labs[c][crit]]} on {n_other} of their {n_all} papers in [{', '.join(tags)}]:\n   "
                          + "\n   ".join(f"{r2} {base['title'][r2][:70]}" + (f" — their note: {note2}" if note2 else "") for r2, note2 in others))
    entry["inconsistencies"] = "\n".join(blocks) or "none: on the situations this paper presents, each coder labelled the other papers the same way"
    g1 = got.get(("coder1", rid))
    entry["review_notes"] = (g1["values"].get("review_notes") or None) if g1 else None
    src = json.loads((IMPORT / f"{rid}.json").read_text(encoding="utf-8"))
    entry["flagged_because"] = (src.get("screening") or [{}])[0].get("flagged_because") or ""
    entry["confidence"] = conf
    return ({"paper_metadata": src["paper_metadata"], "screening": [entry], "evidence": src.get("evidence") or [],
             "source_pdf": f"{rid}.pdf"}, levels, reasons)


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
           "produced_by": "calibration adjudication: the coders' final labels, the authors' decisions, possible rule violations and inconsistencies; the model's quotes",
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
    decisions = load_decisions()
    ids = sorted(set(sample) | {rid for (_, rid) in got})
    coders_of = {rid: [c for c in ("primary", "second") if sample.get(rid, {}).get(c) and (sample[rid][c], rid) in got] for rid in ids}
    coders_of = {rid: [sample[rid][k] for k in cs] + [c for c in CODERS if (c, rid) in got and c not in (sample[rid][k] for k in cs)] for rid, cs in coders_of.items()}
    base = {"labels": {rid: {c: labels_of(got[(c, rid)]["values"]) for c in coders_of[rid]} for rid in ids},
            "coders": coders_of,
            "title": {rid: sample.get(rid, {}).get("title") or "" for rid in ids},
            "notes": {rid: {c: (got[(c, rid)]["values"].get("review_notes") or "").strip() for c in coders_of[rid]} for rid in ids},
            "situations": {rid: {t for c in coders_of[rid] for t in (checks.get((c, rid)) or {}).get("situations") or []} for rid in ids}}
    spec = build_preset()
    PRESET_OUT.write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding="utf-8")
    home = Path.home() / ".metalens" / "presets"
    if home.is_dir():
        shutil.copy(PRESET_OUT, home / PRESET_OUT.name)
    PAPERS.mkdir(parents=True, exist_ok=True)
    for old in PAPERS.iterdir():                         # only the papers that need a look are seeded
        old.unlink()
    rows, missing = [], []
    for rid in ids:
        if not (IMPORT / f"{rid}.json").exists() or not (IMPORT / f"{rid}.pdf").exists():
            missing.append(rid)
            continue
        rec, levels, reasons = build_record(rid, sample[rid], coders_of[rid], got, flags_by.get(rid, []), checks, decisions, base)
        if reasons:
            (PAPERS / f"{rid}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
            try:
                os.link(IMPORT / f"{rid}.pdf", PAPERS / f"{rid}.pdf")
            except OSError:
                shutil.copy(IMPORT / f"{rid}.pdf", PAPERS / f"{rid}.pdf")
        e = rec["screening"][0]
        rows.append({"record_id": rid, "title": base["title"][rid], "coders": "+".join(coders_of[rid]),
                     "included": int(bool(reasons)), "reasons": " | ".join(reasons),
                     **{c: e[c] or "" for c in CRITS}, **{f"{c}_level": levels[c] for c in CRITS},
                     "t1_n": e["t1_n"] if e["t1_n"] is not None else "", "situations": "|".join(e["situations"]),
                     "flags": len([f for f in flags_by.get(rid, []) if f["flag"] not in DECIDED_FLAGS]),
                     "low": sum(1 for c in CRITS if levels[c] == "low")})
    cols = ["record_id", "title", "coders", "included", "reasons"] + list(CRITS) + [f"{c}_level" for c in CRITS] + ["t1_n", "situations", "flags", "low"]
    with CSV_OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    manifest = write_manifest()
    lv = defaultdict(int)
    for r in rows:
        if r["included"]:
            for c in CRITS:
                lv[r[f"{c}_level"]] += 1
    inc = [r for r in rows if r["included"]]
    why = defaultdict(int)
    for r in inc:
        for kind in {x.split(": ")[1].split(" (")[0] for x in r["reasons"].split(" | ")}:
            why[kind] += 1
    print(f"{len(inc)} of {len(rows)} papers need a look -> {PAPERS.relative_to(ROOT)} (preset {PRESET_OUT.relative_to(ROOT)}"
          f"{', copied to ~/.metalens/presets' if home.is_dir() else ''}); papers by reason {dict(why)}; "
          f"criteria prefilled {sum(1 for r in inc for c in CRITS if r[c])} of {4 * len(inc)}; levels {dict(lv)}; summary {CSV_OUT.relative_to(ROOT)}"
          + (f"; manifest {MANIFEST_OUT.relative_to(ROOT)} (mode 600, ignored by git)" if manifest else ""))
    if missing:
        print(f"   no import file or PDF for {len(missing)}: {', '.join(missing)}")
    if a.local:
        local_import(a.local, a.local_n, spec, [r["record_id"] for r in sorted(inc, key=lambda r: -r["low"])])
    return 0


if __name__ == "__main__":
    sys.exit(main())
