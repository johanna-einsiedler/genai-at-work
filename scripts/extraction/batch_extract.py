#!/usr/bin/env python3
"""The extraction of a list of papers through the Gemini Batch API, in rounds (the user, 2 Dec 2026): half the price.

    python3 -m scripts.extraction.batch_extract --ids FILE --out labeling/split_wide --prefix xwide --budget 250 --yes
    python3 -m scripts.extraction.batch_extract --ids FILE --out labeling/split_wide --status

A paper goes through split.py's own flow, with the prompts, keys and caches of a live run (labeling/llm/split_<hash>_…):
the four passes (exhibits, estimands, estimates, design), then the design pass twice more (runs r2 and r3), so that
every design cell has three readings. Each pass is built on the one before, so the run goes in rounds
(screening/fulltext_batch.py): a paper stops at the first call its cache lacks, the calls of all papers are a round's
batch jobs, and the flow is run again on the answers. An answer that is not in the schema's shape, or that was cut
off, is asked for again, twice at most; what is still open then is called live, where split.py's own handling of an
answer that does not fit applies. After that, with no model call: the three design readings are merged
(stability.py), and the routing rule is applied (route.py) and written to <out>/routed.csv.

--out is the folder the records go to, one subfolder per paper. The records in use are in labeling/split; the
widened search's records are not part of the pool or of its flow, so theirs go to a folder of their own
(labeling/split_wide) and nothing downstream of labeling/split sees them. --budget stops the run once the answers
it asked for come to that many dollars (thinking included, batch answers at half price); a run started again goes
on where it stopped. A widened record's abstract is taken from the widened search's file and withheld, as the
pool's is.

A paper whose sample size the screening gate left open is settled here: route.py reads its record
(C5_size_settled_by_record, or C5_size_not_settled with the reason, which sends it to a coder). --status counts them.
"""
import argparse
import contextlib
import csv
import io
import json
import sys
import time
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

ROOT = Path(__file__).resolve().parents[2]
RUNS = ("r2", "r3")


def setup(out):
    """Point the extraction's modules at the folder (each keeps the records' folder in a name of its own)."""
    from . import records as RC, route as R, split as S, stability as ST
    S.OUT = out; ST.SPLIT = out; RC.SPLIT = out; R.SPLIT = out; R.ROUTED = out / "routed.csv"
    out.mkdir(parents=True, exist_ok=True)
    return S, ST, R


def all_titles():
    from .extract import titles
    tt = titles()
    f = ROOT / "screening" / "scopes" / "no_design" / "wider_kept.jsonl"
    for line in (f.open(encoding="utf-8") if f.exists() else []):
        r = json.loads(line); tt.setdefault(r["record_id"], r.get("title") or "")
    return tt


def in_use(out):
    """Is this the folder of the records in use (labeling/split)? Its routed.csv is the pool's routing file, written by
    route.py --write over every record, and no run's own file may take its place."""
    return out.resolve() == (ROOT / "labeling" / "split").resolve()


def state_dir(out, prefix):
    """Where a run keeps its own files: the records' folder, or labeling/llm/batches/<prefix>/ for the records in use."""
    d = (ROOT / "labeling" / "llm" / "batches" / prefix) if in_use(out) else out
    d.mkdir(parents=True, exist_ok=True)
    return d


def done(out, rid, tag=None):
    return ((out / rid / "runs" / tag) if tag else (out / rid)).joinpath("record.json").exists()


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def run(a):
    from ..screening.fulltext_batch import report, rounds
    from .llm import Pending, client as make_client, spent
    out = Path(a.out).resolve()
    S, ST, R = setup(out)
    ids = [x for x in Path(a.ids).read_text().split() if x.strip()]
    tt = all_titles()
    store = S.STORE / f"split_{S.split_hash()}_{S.MODEL}"
    store.mkdir(parents=True, exist_ok=True)
    state_f = state_dir(out, a.prefix) / f"batch_state_{a.prefix}.json"   # a run's own start: the budget is the run's, not the folder's (the first run's file is batch_state.json)
    # the budget counts this run's own papers only: two runs share the answer folder, and on 3 Dec 2026 the pool's six papers
    # stopped at once because the widened run had spent $60 beside them. A state file written before that is counted again.
    mine = set(ids)
    state = json.loads(state_f.read_text()) if state_f.exists() else {}
    if not state.get("of_own_papers"):
        state = {"spent_at_start": spent(store, S.MODEL, mine), "of_own_papers": True, "started_at": state.get("started_at") or time.strftime("%Y-%m-%dT%H:%M:%S")}
    state_f.write_text(json.dumps(state, indent=1))
    used = lambda: spent(store, S.MODEL, mine) - state["spent_at_start"]
    failed = {}
    todo = [r for r in ids if not (done(out, r) and all(done(out, r, t) for t in RUNS))]
    say(f"{len(ids)} papers, {len(ids) - len(todo)} with a record and both further design readings, {len(todo)} to run (prompt {S.split_hash()}, design {S.design_hash()}); "
        f"${used():.2f} used so far" + (f" of a budget of ${a.budget:.0f}" if a.budget else ""))
    if not a.yes or not todo:
        return status(a)

    def step(rid, client):
        """One paper as far as the stored answers carry it: the record, then the two further design readings."""
        with contextlib.redirect_stdout(io.StringIO()):
            if not done(out, rid):
                r = S.run(rid, tt.get(rid, ""), client)
                if isinstance(r, dict) and r.get("status") == "no_text":
                    raise RuntimeError("no text")
            waiting = None
            for tag in RUNS:
                if not done(out, rid, tag):
                    try:
                        S.run(rid, tt.get(rid, ""), client, run_tag=tag, rerun=("d",))
                    except Pending as e:
                        waiting = e
            if waiting:
                raise waiting

    def build(col):
        if a.budget and used() >= a.budget:
            say(f"the budget of ${a.budget:.0f} is used (${used():.2f}): nothing more is asked for")
            return
        n = 0
        for rid in todo:
            if rid in failed:
                continue
            try:
                step(rid, col)
            except Pending:
                n += 1
            except Exception as e:  # noqa: BLE001
                failed[rid] = f"{type(e).__name__}: {str(e)[:160]}"
        say(f"   {sum(1 for r in todo if done(out, r))} of {len(todo)} records written, {n} papers waiting for an answer, {len(failed)} failed; ${used():.2f} used")

    # an empty list is an answer here (a paper without figures, an estimand without subgroups); the shape check refuses what is malformed
    rounds(build, a.prefix, S.MODEL, strict=True, max_rounds=18, empty_lists_ok=True)
    # what the batches left open, live (an answer that was cut off twice, a call a job did not answer)
    rest = [r for r in todo if r not in failed and not (done(out, r) and all(done(out, r, t) for t in RUNS))]
    if rest and not (a.budget and used() >= a.budget):
        say(f"{len(rest)} papers left to live calls")
        from concurrent.futures import ThreadPoolExecutor
        client = make_client()

        def live(rid):
            try:
                step(rid, client)
            except Exception as e:  # noqa: BLE001
                failed[rid] = f"{type(e).__name__}: {str(e)[:160]}"
        with ThreadPoolExecutor(max_workers=4) as ex:
            list(ex.map(live, rest))
    for rid, why in sorted(failed.items()):
        say(f"   failed {rid}: {why}")
    (state_dir(out, a.prefix) / "failed.json").write_text(json.dumps(failed, indent=1))
    # the three design readings into one record: every paper whose record does not carry them yet (a run that was stopped
    # between the last answer and this step left three such records on 3 Dec 2026)
    merge_readings(out, ids, ST)
    return _finish(a, report, used)


def unmerged(out, rid):
    try:
        return "_runs" not in (json.loads((out / rid / "record.json").read_text(encoding="utf-8"))["record"].get("study") or {})
    except (OSError, ValueError, KeyError):
        return False


def merge_readings(out, ids, ST):
    for rid in ids:
        if done(out, rid) and all(done(out, rid, t) for t in RUNS) and unmerged(out, rid):
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    ST.one(rid, list(RUNS))
            except Exception as e:  # noqa: BLE001
                say(f"   the readings of {rid} were not merged: {type(e).__name__}: {str(e)[:120]}")


def _finish(a, report, used):
    report(a.prefix)
    say(f"${used():.2f} for the answers this run asked for (thinking included, batch answers at half price)")
    return status(a)


def status(a):
    out = Path(a.out).resolve()
    S, ST, R = setup(out)
    ids = [x for x in Path(a.ids).read_text().split() if x.strip()]
    have = [r for r in ids if done(out, r)]
    merge_readings(out, have, ST)
    if in_use(out):                                                 # the records in use: the routing is route.py --write's, over every record
        print(json.dumps({"papers": len(ids), "extracted": len(have), "with_three_design_readings": sum(1 for r in have if all(done(out, r, t) for t in RUNS)),
                          "next": "python3 -m scripts.extraction.route --write, then the steps a release needs"}, indent=1))
        return 0
    rows = R.routing(rids=set(have)) if have else []
    if have:
        with (out / "routed.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=R.COLS); w.writeheader(); w.writerows(rows)
    by = {}
    for r in rows:
        by.setdefault(r["record_id"], []).append(r)
    gate = R.gate_open()
    per = []
    for rid in ids:
        rr = by.get(rid, [])
        codes = [r["code"] for r in rr if r["source"] != "info"]
        size = next((r for r in rr if r["code"] in R.SIZE_CODE.values()), None)
        per.append({"record_id": rid, "extracted": int(rid in have), "design_readings": 1 + sum(done(out, rid, t) for t in RUNS) if rid in have else 0,
                    "size_left_open_by_the_gate": int(rid in gate), "size": "" if not size else {"C5_size_settled_by_record": "settled by the record",
                                                                                                    "C5_excluded_200_or_under_in_every_reading": "excluded: 200 or under in every reading",
                                                                                                    "C5_excluded_no_size_in_any_reading": "excluded: no size in any reading"}.get(size["code"], "not settled: to a coder"),
                    "size_detail": size["detail"] if size else "", "other_flags": "; ".join(c for c in codes if c != "C5_size_not_settled"),
                    "outcome": "" if rid not in have else ("excluded on sample size by the record" if size and size["code"].startswith("C5_excluded") else "stays in" if not codes else "to a coder")})
    with (out / "size_settlement.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(per[0].keys())); w.writeheader(); w.writerows(per)
    summary = {"papers": len(ids), "extracted": len(have), "with_three_design_readings": sum(1 for p in per if p["design_readings"] == 3),
               "size_left_open_by_the_gate": sum(p["size_left_open_by_the_gate"] for p in per if p["extracted"]),
               "size": dict(Counter(p["size"] for p in per if p["extracted"] and p["size"]).most_common()),
               "outcome": dict(Counter(p["outcome"] for p in per if p["extracted"]).most_common()),
               "codes_sending_to_a_coder": dict(Counter(r["code"] for r in rows if r["source"] != "info").most_common())}
    (out / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", required=True, help="a file of record ids"); ap.add_argument("--out", required=True, help="the folder the records go to")
    ap.add_argument("--prefix", default="xtr", help="the name the run's batch jobs carry"); ap.add_argument("--budget", type=float)
    ap.add_argument("--yes", action="store_true"); ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    return status(a) if a.status else run(a)


if __name__ == "__main__":
    sys.exit(main())
