"""The query engine of the Exploratory tab's service: the exported tables in an in-memory DuckDB that can read nothing
else, and the run of one model-written query (2 Dec 2026).

A language model writes two things: `where`, a condition that selects estimates, and `sql`, one SELECT over the selection.
The engine makes the selection a view (`sel`), derives from it the units the dashboard counts studies by (`sel_units`),
and runs the SELECT. So a figure is computed from nothing but the selected estimates, and those are exactly the evidence
listed under it. What a query can do is bounded here, not by the prompt:
  - the database holds only the exported tables; external access (files, the network, extensions) is switched off and the
    configuration locked, so no query can read or write anything else;
  - `where` and `sql` must each be one statement, `sql` a SELECT; nothing else is run;
  - a query is interrupted after a few seconds, the rows returned are capped, memory and threads are limited.
"""
import json
import threading
from pathlib import Path

import duckdb

DATA = Path(__file__).resolve().parent / "data"
MAX_ROWS = 200                       # rows of a figure
TIMEOUT_S = 6.0
# the direction of several estimates counted once (calc/common.js studyUnits): better when every tested estimate is
# significantly better, worse when every one is significantly worse, otherwise no clear or mixed effect; no_test when none has a test
UNIT_DIRECTION = """CASE WHEN count(*) FILTER (WHERE d <> 'no_test') = 0 THEN 'no_test'
  WHEN bool_and(d = 'better') FILTER (WHERE d <> 'no_test') THEN 'better'
  WHEN bool_and(d = 'worse') FILTER (WHERE d <> 'no_test') THEN 'worse' ELSE 'no_clear_or_mixed' END"""
SEL_UNITS = """CREATE OR REPLACE TEMP VIEW sel_units AS
SELECT rid, study, any_value(year) AS year, task_type, task_type_label, outcome_kind, outcome_kind_label,
       unit_direction(direction) AS direction, count(*) AS n_estimates, median(pct) AS median_pct, list(est_id) AS est_ids,
       any_value(design) AS design, any_value(randomised) AS randomised, any_value(peer_reviewed) AS peer_reviewed, any_value(preregistered) AS preregistered
FROM sel WHERE direction IS NOT NULL
GROUP BY rid, study, task_type, task_type_label, outcome_kind, outcome_kind_label"""


class QueryError(Exception):
    """What a planner is told when its query cannot be run."""


def connect():
    con = duckdb.connect(":memory:")
    con.execute("SET threads = 2"); con.execute("SET memory_limit = '512MB'")
    for t in ("estimates", "studies"):
        con.execute(f"CREATE TABLE {t} AS SELECT * FROM read_json_auto('{(DATA / (t + '.json')).as_posix()}', maximum_object_size = 67108864)")
    con.execute(f"CREATE MACRO unit_direction(d) AS ({UNIT_DIRECTION})")
    con.execute("SET enable_external_access = false"); con.execute("SET lock_configuration = true")
    return con


def tables_meta():
    return json.loads((DATA / "tables.json").read_text(encoding="utf-8"))


def evidence_store():
    return json.loads((DATA / "evidence.json").read_text(encoding="utf-8"))


def _one(sql, kind):
    try:
        st = duckdb.extract_statements(sql)
    except Exception as e:  # noqa: BLE001
        raise QueryError(f"the SQL does not parse: {str(e)[:240]}")
    if len(st) != 1:
        raise QueryError("exactly one statement is allowed")
    if st[0].type != kind:
        raise QueryError("only a SELECT may be run")
    return sql


def _run(cur, sql):
    """Run with a time limit; DuckDB has none of its own."""
    timer = threading.Timer(TIMEOUT_S, cur.interrupt)
    timer.start()
    try:
        return cur.execute(sql)
    except duckdb.InterruptException:
        raise QueryError("the query took too long")
    except duckdb.Error as e:
        raise QueryError(str(e)[:400])
    finally:
        timer.cancel()


def _plain(v):
    if isinstance(v, float):
        return None if v != v or v in (float("inf"), float("-inf")) else v
    if isinstance(v, (int, str, bool)) or v is None:
        return v
    if isinstance(v, (list, tuple)):
        return [_plain(x) for x in v]
    return str(v)


def run_query(con, where, sql):
    """The selection and the figure query -> {columns, rows, est_ids (per row, or None), selected (every estimate id of the
    selection), truncated}. Raises QueryError with a message a planner can act on."""
    where = (where or "true").strip().rstrip(";")
    if ";" in where or "--" in where or "/*" in where:
        raise QueryError("`where` must be one condition, without ';' or comments")
    sql = (sql or "").strip().rstrip(";")
    _one(f"SELECT 1 FROM estimates WHERE ({where})", duckdb.StatementType.SELECT)
    _one(sql, duckdb.StatementType.SELECT)
    cur = con.cursor()
    try:
        _run(cur, f"CREATE OR REPLACE TEMP VIEW sel AS SELECT * FROM estimates WHERE ({where})")
        _run(cur, SEL_UNITS)
        selected = [r[0] for r in _run(cur, "SELECT est_id FROM sel ORDER BY study, est_id").fetchall()]
        if not selected:
            raise QueryError("the selection is empty: no estimate satisfies `where`")
        res = _run(cur, sql)
        names = [d[0] for d in res.description]
        got = res.fetchmany(MAX_ROWS + 1)
        truncated = len(got) > MAX_ROWS
        rows = [[_plain(v) for v in r] for r in got[:MAX_ROWS]]
    finally:
        cur.close()
    ids = None
    for key in ("est_ids", "est_id"):
        if key in names:
            k = names.index(key)
            flat = lambda v: [x for y in v for x in (flat(y) if isinstance(y, list) else [y])] if isinstance(v, list) else ([v] if v else [])
            ids = [sorted(set(map(str, flat(r[k])))) for r in rows]
            names = names[:k] + names[k + 1:]; rows = [r[:k] + r[k + 1:] for r in rows]
            break
    known = set(selected)
    if ids is not None:
        ids = [[x for x in row if x in known] for row in ids]
    return {"columns": names, "rows": rows, "est_ids": ids, "selected": selected, "truncated": truncated}


def estimates_by_id(con, ids):
    """The selected estimates as rows, for the evidence list and the writer."""
    if not ids:
        return []
    cur = con.cursor()
    try:
        cur.execute("CREATE OR REPLACE TEMP TABLE want AS SELECT unnest(?) AS est_id", [list(ids)])
        res = cur.execute("""SELECT e.est_id, e.rid, e.study, e.year, e.task, e.task_type_label, e.outcome_kind_label, e.measure, e.unit, e.subgroup, e.horizon, e.role,
            e.pct, e.pct_lo, e.pct_hi, e.direction, e.p, e.as_reported, e.arm, e.compared_with, s.title, s.doi, s.venue
            FROM estimates e JOIN want USING (est_id) LEFT JOIN studies s USING (rid) ORDER BY e.study, e.est_id""")
        names = [d[0] for d in res.description]
        return [dict(zip(names, map(_plain, r))) for r in res.fetchall()]
    finally:
        cur.close()
