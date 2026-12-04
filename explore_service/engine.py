"""The query engine of the Exploratory tab's service: the exported tables in an in-memory DuckDB that can read nothing
else, and the run of one model-written query (2 Dec 2026).

A language model writes two things: `where`, a condition that selects estimates, and `sql`, one SELECT over the selection.
The engine makes the selection a view (`sel`), derives from it the units the dashboard counts studies by (`sel_units`),
and runs the SELECT. So a figure is computed from nothing but the selected estimates, and those are exactly the evidence
listed under it.

Three data sets since 4 Dec 2026 (the user: the labour-market studies and the exposure measures as well), one per
question (DATASETS): the experiments (`estimates`, as before), the labour-market studies' findings (`lm_findings`) and the
occupational exposure scores (`exposure`). Each has its base table, which `where` selects from, and what counts as the
evidence of a row: an estimate, a finding, or the measure a score comes from.

What a query can do is bounded here, not by the prompt:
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


# name -> the table `where` selects from, the column that names a row's evidence, the result columns that carry it (a list
# for a row that aggregates, a single id for a row that is one item), whether the single id stays a column of the result,
# the order the selection is listed in, the files the data set needs
DATASETS = {
    "experiments": {"base": "estimates", "id": "est_id", "row_ids": ("est_ids", "est_id"), "keep": False, "order": "study, est_id", "files": ("estimates", "studies")},
    "labour_market": {"base": "lm_findings", "id": "finding_id", "row_ids": ("finding_ids", "finding_id"), "keep": False, "order": "study, finding_id", "files": ("lm_findings", "lm_papers")},
    "exposure": {"base": "exposure", "id": "measure", "row_ids": ("measures", "measure"), "keep": True, "order": "measure",
                 "files": ("exposure_scores", "exposure_occupations", "exposure_measures", "exposure_correlations", "exposure_usage_correlations")},
}
EXPOSURE = """CREATE TABLE exposure AS
SELECT o.level, o.code, o.occupation, o.major_group_code, o.major_group, o.employment, s.measure, m.measure_label, m.era, m.category, s.score
FROM exposure_scores s JOIN exposure_occupations o USING (level, code) JOIN measures m USING (measure)"""


class QueryError(Exception):
    """What a planner is told when its query cannot be run."""


def available():
    """The data sets whose files are there (the experiments always; the other two since 4 Dec 2026)."""
    return [name for name, ds in DATASETS.items() if all((DATA / f"{f}.json").exists() for f in ds["files"])]


def connect():
    con = duckdb.connect(":memory:")
    con.execute("SET threads = 2"); con.execute("SET memory_limit = '512MB'")
    load = lambda table, file: con.execute(f"CREATE TABLE {table} AS SELECT * FROM read_json_auto('{(DATA / (file + '.json')).as_posix()}', maximum_object_size = 67108864)")
    have = available()
    for t in ("estimates", "studies"):
        load(t, t)
    if "labour_market" in have:
        load("lm_findings", "lm_findings"); load("lm_papers", "lm_papers")
    if "exposure" in have:
        load("exposure_scores", "exposure_scores"); load("exposure_occupations", "exposure_occupations"); load("measures", "exposure_measures")
        load("exposure_correlations", "exposure_correlations"); load("exposure_usage_correlations", "exposure_usage_correlations")
        con.execute(EXPOSURE); con.execute("DROP TABLE exposure_scores"); con.execute("DROP TABLE exposure_occupations")
    con.execute(f"CREATE MACRO unit_direction(d) AS ({UNIT_DIRECTION})")
    con.execute("SET enable_external_access = false"); con.execute("SET lock_configuration = true")
    return con


def tables_meta():
    return json.loads((DATA / "tables.json").read_text(encoding="utf-8"))


def evidence_store():
    """Per data set, the passages behind an item: {data set: {id: [passage]}}."""
    out = {"experiments": json.loads((DATA / "evidence.json").read_text(encoding="utf-8"))}
    f = DATA / "lm_evidence.json"
    out["labour_market"] = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    return out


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


def run_query(con, where, sql, dataset="experiments"):
    """The selection and the figure query -> {columns, rows, est_ids (per row, the ids of its evidence, or None), selected
    (every evidence id of the selection), n_selected (its rows), by_source (rows per id, where an id stands for several rows),
    truncated}. Raises QueryError with a message a planner can act on."""
    ds = DATASETS[dataset]
    where = (where or "true").strip().rstrip(";")
    if ";" in where or "--" in where or "/*" in where:
        raise QueryError("`where` must be one condition, without ';' or comments")
    sql = (sql or "").strip().rstrip(";")
    _one(f"SELECT 1 FROM {ds['base']} WHERE ({where})", duckdb.StatementType.SELECT)
    _one(sql, duckdb.StatementType.SELECT)
    cur = con.cursor()
    try:
        _run(cur, f"CREATE OR REPLACE TEMP VIEW sel AS SELECT * FROM {ds['base']} WHERE ({where})")
        if dataset == "experiments":
            _run(cur, SEL_UNITS)
        counted = _run(cur, f"SELECT {ds['id']}, count(*) FROM sel GROUP BY ALL ORDER BY any_value({ds['order'].split(',')[0]}), 1").fetchall()
        selected = [r[0] for r in counted]
        if not selected:
            raise QueryError(f"the selection is empty: no row of `{ds['base']}` satisfies `where`")
        res = _run(cur, sql)
        names = [d[0] for d in res.description]
        got = res.fetchmany(MAX_ROWS + 1)
        truncated = len(got) > MAX_ROWS
        rows = [[_plain(v) for v in r] for r in got[:MAX_ROWS]]
    finally:
        cur.close()
    ids = None
    for key in ds["row_ids"]:
        if key in names:
            k = names.index(key)
            flat = lambda v: [x for y in v for x in (flat(y) if isinstance(y, list) else [y])] if isinstance(v, list) else ([v] if v else [])
            ids = [sorted(set(map(str, flat(r[k])))) for r in rows]
            if not (ds["keep"] and key == ds["row_ids"][1]):            # a measure's code is a column worth showing; an estimate's id is not
                names = names[:k] + names[k + 1:]; rows = [r[:k] + r[k + 1:] for r in rows]
            break
    known = set(selected)
    if ids is not None:
        ids = [[x for x in row if x in known] for row in ids]
    return {"columns": names, "rows": rows, "est_ids": ids, "selected": selected, "n_selected": sum(n for _, n in counted), "by_source": {str(k): n for k, n in counted}, "truncated": truncated}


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


ITEMS = {
    "labour_market": ("finding_id", """SELECT f.finding_id, f.pid, f.study, f.year, f.outcome_type_label, f.outcome, f.population, f.comparison, f.direction, f.economic_direction, f.significance,
        f.estimate, f.estimate_unit, f.uncertainty, f.horizon, f.number_held, f.career_stage, f.design, f.identification, f.document_type, p.title, p.doi, p.url
        FROM lm_findings f JOIN want USING (finding_id) LEFT JOIN lm_papers p USING (pid) ORDER BY f.study, f.finding_id"""),
    "exposure": ("measure", "SELECT m.* FROM measures m JOIN want USING (measure) ORDER BY m.era, m.year, m.measure"),
}


def items_by_id(con, dataset, ids):
    """The evidence of a result as rows: the estimates, the findings, or the measures behind it."""
    if dataset == "experiments":
        return estimates_by_id(con, ids)
    if not ids:
        return []
    key, sql = ITEMS[dataset]
    cur = con.cursor()
    try:
        cur.execute(f"CREATE OR REPLACE TEMP TABLE want AS SELECT unnest(?) AS {key}", [list(ids)])
        res = cur.execute(sql)
        names = [d[0] for d in res.description]
        return [dict(zip(names, map(_plain, r))) for r in res.fetchall()]
    finally:
        cur.close()
