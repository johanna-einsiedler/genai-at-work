#!/usr/bin/env python3
"""An audit of the repository's source code by a language model, one bundle of related files at a time.

    python3 -m scripts.code_audit --plan                 # the bundles and the cost estimate, no call
    python3 -m scripts.code_audit --run [--yes]          # one call per bundle (cached), then the report
    python3 -m scripts.code_audit --report               # the report again from the cache

What is audited: the hand-written source under version control — every .py under scripts/, labeling/ and screening/,
the dashboard's JavaScript (dashboard/js/) and its hand-written pages, the Pages workflow. Left out: generated pages
(dashboard/papers/, dashboard/taxonomy.html), data, third-party libraries, the Metalens dev kit (dashboard/lib/), and
final/, which is a built copy of the scripts.

Each call sees a map of the repository (a line per file), the signatures of the project modules the bundle imports, and
the bundle's files in full with line numbers. Email addresses and anything shaped like a key are masked before a file
is sent. The model returns findings with the line and the code they rest on; a finding whose quoted code is not in the
file is marked and listed apart. A model's audit is a list of leads: each finding still has to be checked against the
code before anything is changed.

Writes team_notes/code_audit/findings.json and report.md; calls are cached under labeling/llm/code_audit_<hash>_<model>/.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    __package__ = "scripts"

from .extraction.llm import RETRY_ON, client as make_client, cost  # noqa: E402
from .screening.fulltext_judge import Cache  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "team_notes" / "code_audit"
MODEL = "gemini-4-neon"
LARGE, PACK = 14_000, 16_000                  # tokens: a file above LARGE is a bundle of its own; smaller ones are packed up to PACK
GENERATED = {"dashboard/taxonomy.html"}
# files that implement one thing together are read together
TOGETHER = [
    ["scripts/dashboard/estimates.py"],
    ["scripts/analysis/meta.py"],
    ["dashboard/js/derive.js", "dashboard/js/load.js"],
    ["dashboard/js/calc/common.js", "dashboard/js/calc/direction.js", "dashboard/js/calc/percent.js",
     "dashboard/js/calc/over-time.js", "dashboard/js/calc/who-benefits.js", "dashboard/js/calc/corpus.js", "dashboard/js/calc/complexity.js"],
    ["scripts/extraction/pass_checks.py#1/2"],
    ["scripts/extraction/pass_checks.py#2/2"],
    ["scripts/extraction/split.py#1/3"],
    ["scripts/extraction/split.py#2/3"],
    ["scripts/extraction/split.py#3/3"],
    ["dashboard/js/main.js", "dashboard/js/charts/shared.js", "dashboard/js/charts/direction.js", "dashboard/js/charts/percent.js", "dashboard/js/charts/forest.js"],
    ["dashboard/js/charts/who-benefits.js", "dashboard/js/charts/over-time.js", "dashboard/js/charts/corpus.js", "dashboard/js/charts/complexity.js"],
    ["dashboard/js/charts/pooled.js", "dashboard/js/charts/belief.js", "dashboard/js/charts/other-comparisons.js", "dashboard/js/synthesis.js"],
]
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
KEYLIKE = re.compile(r"AIza[0-9A-Za-z_\-]{20,}|gh[pousr]_[0-9A-Za-z]{20,}|olp_[0-9A-Za-z]{20,}|(?<=://)[^/\s:@]+:[^@\s/]+(?=@)")

SYSTEM = """You are auditing the source code of a research project: a living systematic review of experiments on
generative AI at work. The pipeline searches the literature, screens abstracts and full texts with language models and
human checks, extracts the papers' estimates with a model, checks them in code, and builds a public dashboard with
counts, percent changes and pooled estimates. Wrong code here means wrong published numbers, so the audit looks for
errors of substance, not of style.

You are given (1) a map of the repository, one line per file; (2) the signatures of the project modules this bundle
imports; (3) the bundle's files in full, each line prefixed with its number.

Report, most serious first:
- bug: code that does not do what its docstring, its comments or its evident purpose says — a wrong condition, a wrong
  variable, an off-by-one, a sign error, a mistake with shared or mutable state, an exception on an input that will
  occur, a regular expression that matches more or less than intended;
- methods: a statistical or methodological error — a formula, a variance, a unit or sign convention, a selection or
  de-duplication rule that biases a count or an estimate, a comparison of unlike things;
- inconsistency: two places that implement one rule differently (inside the bundle, or against a signature given), or a
  docstring or a text shown to readers that states a rule the code does not follow;
- data-safety: silent loss or overwriting of data, a cache key that leaves out something the answer depends on,
  non-determinism where the result should be reproducible, a model cost that can run away;
- privacy: a secret, a personal detail or an unsafe operation in the code;
- dead-code: unreachable or unused code worth deleting.

Rules. Every finding quotes the code it rests on in `quote`, copied character for character from the file (one to three
lines, without the line-number prefix), and gives the number of its first line in `line`. Say concretely what goes wrong,
for which input, and what the fix is. Do not report style, naming, missing type hints, missing tests, long lines, or
general advice such as "add error handling". Do not report anything you cannot point to. Where you cannot tell whether
it is a bug without a file you were not given, say what would settle it and give a confidence below 0.5. A bundle with
nothing wrong gets an empty list: do not pad. At most 12 findings per bundle.

`severity`: high when it makes a published number, a screening decision or stored data wrong; medium when it is wrong in
a case that can occur but has limited reach, or misleads a reader; low for cleanup. `category`: one of bug, methods,
inconsistency, data-safety, privacy, dead-code. `confidence`: 0 to 1, that the finding is real."""

SCHEMA = {"type": "object", "properties": {
    "summary": {"type": "string"},
    "findings": {"type": "array", "items": {"type": "object", "properties": {
        "file": {"type": "string"}, "line": {"type": "integer"}, "severity": {"type": "string"}, "category": {"type": "string"},
        "title": {"type": "string"}, "quote": {"type": "string"}, "problem": {"type": "string"}, "fix": {"type": "string"},
        "confidence": {"type": "number"}},
        "required": ["file", "line", "severity", "category", "title", "quote", "problem", "fix", "confidence"]}}},
    "required": ["summary", "findings"]}


def sources():
    files = subprocess.run(["git", "ls-files"], capture_output=True, text=True, cwd=ROOT).stdout.splitlines()

    def keep(f):
        if f.startswith(("final/", "data/", "dashboard/papers/", "dashboard/data/", "overleaf/")):
            return False
        if f.endswith(".py"):
            return f.startswith(("scripts/", "labeling/", "screening/"))
        if f.endswith(".js"):
            return f.startswith("dashboard/js/")
        if f.endswith(".html"):
            return f.startswith("dashboard/") and f.count("/") == 1 and f not in GENERATED
        return f.endswith((".yml", ".yaml")) and f.startswith(".github/")
    return sorted(f for f in files if keep(f) and (ROOT / f).exists() and (ROOT / f).stat().st_size > 0)


def text_of(f):
    """The file as it is sent: emails and key-like strings masked."""
    t = (ROOT / f).read_text(encoding="utf-8", errors="replace")
    return KEYLIKE.sub("***", EMAIL.sub("***@***", t))


def tokens(s):
    return len(s) // 3


def first_line(f, t):
    """What the file says it is: the first line of its docstring or leading comment."""
    m = re.search(r'^\s*(?:#!.*\n)?\s*(?:"""|\'\'\')\s*(.+)', t) if f.endswith(".py") else re.search(r"^\s*(?://|<!--|#)\s*(.+)", t, re.M)
    return re.sub(r"\s+", " ", m.group(1)).strip(' "\'-')[:150] if m else ""


def signatures(f, t):
    """The functions a file offers, each with the first line of its docstring or the comment above it."""
    out = []
    if f.endswith(".py"):
        for m in re.finditer(r'^(def|class) (\w+)(\([^)]*\))?[^\n]*\n(\s+"""([^\n"]*))?', t, re.M):
            if not m.group(2).startswith("_"):
                out.append(f"  {m.group(1)} {m.group(2)}{(m.group(3) or '')[:110]}" + (f"  — {m.group(5).strip()[:130]}" if m.group(5) else ""))
    else:
        for m in re.finditer(r"^export (?:async )?(?:function|const|let) (\w+)([^\n{=]*)", t, re.M):
            out.append(f"  export {m.group(1)}{m.group(2).strip()[:110]}")
    return out[:40]


def imports_of(f, t, all_files):
    """The project files a file imports."""
    got = set()
    if f.endswith(".py"):
        pkg = Path(f).parent
        for m in re.finditer(r"^\s*from (\.+)([\w.]*) import ([^\n]+)", t, re.M):
            base = pkg
            for _ in range(len(m.group(1)) - 1):
                base = base.parent
            mod = base / Path(*m.group(2).split(".")) if m.group(2) else base
            for cand in [f"{mod}.py"] + [f"{mod}/{n.strip().split(' as ')[0]}.py" for n in m.group(3).strip("() ").split(",")]:
                if cand in all_files:
                    got.add(cand)
    else:
        for m in re.finditer(r"""from\s+["'](\.{1,2}/[^"']+)["']""", t):
            cand = str((Path(f).parent / m.group(1)).as_posix())
            parts = []
            for p in cand.split("/"):
                if p == "..":
                    parts.pop()
                elif p != ".":
                    parts.append(p)
            if "/".join(parts) in all_files:
                got.add("/".join(parts))
    return got


def bundles(files, texts):
    """Related files together: the declared groups (a file too long for one call as "path#k/n", its k-th part), then each large
    file alone, then the rest packed by folder."""
    used, out = set(), []
    for g in TOGETHER:
        g = [f for f in g if f.split("#")[0] in texts]
        if g:
            out.append(g); used |= {f.split("#")[0] for f in g}
    by_dir = defaultdict(list)
    for f in files:
        if f in used:
            continue
        if tokens(texts[f]) > LARGE:
            out.append([f])
        else:
            by_dir[str(Path(f).parent)].append(f)
    for d in sorted(by_dir):
        cur, n = [], 0
        for f in by_dir[d]:
            k = tokens(texts[f])
            if cur and n + k > PACK:
                out.append(cur); cur, n = [], 0
            cur.append(f); n += k
        if cur:
            out.append(cur)
    return out


def user_text(bundle, texts, repo_map, all_files):
    inside = {f.split("#")[0] for f in bundle}
    needed = sorted({i for f in inside for i in imports_of(f, texts[f], all_files)} - inside)
    ctx = []
    for i in needed:
        sig = signatures(i, texts[i])
        if sig:
            ctx.append(f"{i}\n" + "\n".join(sig))
    body = []
    for unit in bundle:
        f, _, part = unit.partition("#")
        lines = texts[f].split("\n")
        lo, hi, note = 0, len(lines), ""
        if part:                                                   # the k-th of n parts, cut at line boundaries, numbered as in the file
            k, n = (int(x) for x in part.split("/"))
            lo, hi = (k - 1) * len(lines) // n, k * len(lines) // n
            note = f"; this is part {k} of {n}, lines {lo + 1} to {hi}: the rest of the file is audited in another call, so do not report what you cannot see as missing"
        body.append(f"===== FILE {f} ({len(lines)} lines{note}) =====\n" + "\n".join(f"{i + 1}| {lines[i]}" for i in range(lo, hi)))
    return ("# 1. The repository, one line per file\n" + "\n".join(repo_map)
            + "\n\n# 2. Signatures of the project modules this bundle imports\n" + ("\n\n".join(ctx) if ctx else "(none)")
            + "\n\n# 3. The bundle\n" + "\n\n".join(body))


def ask(cl, user, max_tokens=48000, tries=5):
    """One call: (answer | None, error | None, usage). The model's thinking counts against max_tokens and grows with it (26k to
    45k thinking tokens at 48k, 55k and more at 64k, a thinking budget notwithstanding), so the way to an answer that fits is
    a smaller bundle, not a larger cap."""
    from google.genai import types
    cfg = types.GenerateContentConfig(system_instruction=SYSTEM, response_mime_type="application/json", response_json_schema=SCHEMA,
                                      max_output_tokens=max_tokens)
    for attempt in range(tries):
        try:
            r = cl.models.generate_content(model=MODEL, contents=user, config=cfg)
            u = r.usage_metadata
            usage = {"input_tokens": getattr(u, "prompt_token_count", 0) or 0, "output_tokens": getattr(u, "candidates_token_count", 0) or 0,
                     "thinking_tokens": getattr(u, "thoughts_token_count", 0) or 0}
            if "MAX_TOKENS" in str(getattr(r.candidates[0], "finish_reason", "") or ""):
                return None, "truncated", usage
            return (json.loads(r.text), None, usage) if r.text else (None, "no text", usage)
        except json.JSONDecodeError as e:
            return None, f"bad json: {e}", {}
        except Exception as e:                                        # noqa: BLE001
            if attempt == tries - 1 or not any(x in str(e) for x in RETRY_ON):
                raise
            time.sleep(min(60, 5 * 2 ** attempt))


def prompt_hash():
    return hashlib.sha256(json.dumps([SYSTEM, SCHEMA, MODEL, LARGE, PACK], sort_keys=True).encode()).hexdigest()[:10]


def plan():
    files = sources()
    texts = {f: text_of(f) for f in files}
    repo_map = [f"{f} — {first_line(f, texts[f])}" for f in files]
    bs = bundles(files, texts)
    users = [user_text(b, texts, repo_map, set(files)) for b in bs]
    return files, texts, bs, users


def locate(quote, text, line):
    """Whether the quoted code is in the file, and on which line: the quote's first line, whitespace collapsed."""
    norm = lambda s: re.sub(r"\s+", " ", s).strip()
    first = norm(re.sub(r"^\s*\d+\|\s?", "", (quote or "").strip().split("\n")[0]))
    if len(first) < 6:
        return False, line
    hits = [k + 1 for k, ln in enumerate(text.split("\n")) if first in norm(ln)]
    if not hits:
        return False, line
    return True, min(hits, key=lambda k: abs(k - (line or 0)))


def collect(bs, texts, cache):
    """Every stored answer's findings: an answer stays in the report when later edits change how the files are packed."""
    findings, summaries, usage = [], [], Counter()
    named = {"bundle:" + hashlib.sha256("|".join(b).encode()).hexdigest()[:12]: b for b in bs}
    for key, hit in cache.calls.items():
        b = [f.split("#")[0] for f in (hit.get("files") or named.get(key) or [])] or sorted({x.get("file") for x in hit["answer"].get("findings") or [] if x.get("file") in texts})
        if not b:
            continue
        u = hit.get("usage") or {}
        usage["input"] += u.get("input_tokens", 0); usage["output"] += u.get("output_tokens", 0) + u.get("thinking_tokens", 0); usage["calls"] += 1
        ans = hit["answer"]
        summaries.append({"files": b, "summary": ans.get("summary")})
        for x in ans.get("findings") or []:
            f = x.get("file") or ""
            f = f if f in texts else next((c for c in b if c.endswith(f) or f.endswith(c)), b[0])
            found, line = locate(x.get("quote"), texts[f], x.get("line"))
            sev = str(x.get("severity") or "").lower()
            findings.append({**x, "file": f, "line": line, "severity": sev if sev in ("high", "medium", "low") else "low", "quote_found": found})
    seen, uniq = set(), []                                           # a file read in two bundles: the same finding once
    for x in findings:
        k = (x["file"], x["line"], re.sub(r"\W+", " ", x.get("title") or "").lower()[:50])
        if k not in seen:
            seen.add(k); uniq.append(x)
    findings = uniq
    order = {"high": 0, "medium": 1, "low": 2}
    findings.sort(key=lambda x: (order[x["severity"]], not x["quote_found"], -(x.get("confidence") or 0), x["file"], x["line"] or 0))
    return findings, summaries, usage


def report(bs, texts, cache):
    findings, summaries, usage = collect(bs, texts, cache)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "findings.json").write_text(json.dumps({"model": MODEL, "prompt": prompt_hash(), "at": time.strftime("%Y-%m-%d"), "bundles": summaries,
                                                   "findings": findings}, indent=1, ensure_ascii=False), encoding="utf-8")
    n = Counter(x["severity"] for x in findings)
    # the verdicts of the check against the code and the data (verdicts.json, written on 30 Nov 2026), by file and title
    vf = OUT / "verdicts.json"
    checked = {(v["file"], v["title"]): v for v in json.loads(vf.read_text(encoding="utf-8")).get("verdicts", [])} if vf.exists() else {}
    WORD = {"affects_results": "real, a stored result is affected", "real_latent": "real, nothing stored is affected", "not_a_defect": "no defect",
            "already_fixed": "already fixed", "cannot_tell": "cannot be told"}

    def verdict_lines(x):
        v = checked.get((x["file"], x["title"]))
        if not v:
            return []
        return [f"**Checked:** {WORD.get(v['verdict'], v['verdict'])}" + (f" ({v['affected']})" if v.get("affected") else "") + (f". **Status:** {v['status']}" if v.get("status") else "") + ".", "",
                f"{v.get('evidence', '').strip()}", ""]
    out = [f"# Code audit by {MODEL}", "",
           f"{len(findings)} findings over {usage['calls']} bundles of {sum(len(b) for b in bs)} files ({time.strftime('%d %b %Y')}; prompt {prompt_hash()}): "
           f"{n['high']} high, {n['medium']} medium, {n['low']} low. {sum(1 for x in findings if not x['quote_found'])} quote code that is not in the file and are listed last.",
           "", "These are a model's leads, not established defects: each has to be checked against the code. `scripts/code_audit.py` wrote this file.", ""]
    if checked:
        cv = Counter(v["verdict"] for v in checked.values())
        out += [f"Checked against the code and the stored data so far: {len(checked)} of the high findings ({cv['affects_results']} change a stored result, {cv['real_latent']} are real and "
                f"touch nothing stored, {cv['not_a_defect']} are no defect, {cv['cannot_tell']} cannot be told); each carries its verdict below. `verdicts.json` holds them, with a review of "
                "`scripts/dashboard/estimates.py`, `js/derive.js` and `js/load.js`, which the audit did not cover.", ""]
    for sev in ("high", "medium", "low"):
        rows = [x for x in findings if x["severity"] == sev and x["quote_found"]]
        if not rows:
            continue
        out += [f"## {sev.capitalize()} ({len(rows)})", ""]
        for x in rows:
            out += [f"### {x['title']}", "", f"`{x['file']}:{x['line']}` · {x['category']} · confidence {x.get('confidence', 0):.2f}", "",
                    "```", (x.get("quote") or "").strip()[:400], "```", "", x.get("problem", "").strip(), "", f"**Fix:** {x.get('fix', '').strip()}", ""] + verdict_lines(x)
    lost = [x for x in findings if not x["quote_found"]]
    if lost:
        def short(x):                                                  # a finding whose code was changed since (a fix among them) keeps its verdict here
            v = checked.get((x["file"], x["title"]))
            return f" — checked: {WORD.get(v['verdict'], v['verdict'])}" + (f"; {v['status']}" if v.get("status") else "") if v else ""
        out += [f"## Quoted code not found in the file ({len(lost)})", ""] + [f"- `{x['file']}:{x['line']}` ({x['severity']}) {x['title']}{short(x)}" for x in lost] + [""]
    (OUT / "report.md").write_text("\n".join(out), encoding="utf-8")
    spent = cost(usage["input"], usage["output"], MODEL)
    print(f"{len(findings)} findings ({n['high']} high, {n['medium']} medium, {n['low']} low) from {usage['calls']} of {len(bs)} bundles; "
          f"{usage['input']:,} input and {usage['output']:,} output tokens, ${spent:.2f} -> {(OUT / 'report.md').relative_to(ROOT)}")
    return findings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--only", help="run only the bundles with a file whose path contains this (comma-separated alternatives)")
    a = ap.parse_args()
    files, texts, bs, users = plan()
    tin = sum(tokens(SYSTEM) + tokens(u) for u in users)
    est = cost(tin, 14_000 * len(bs), MODEL)
    print(f"{len(files)} files in {len(bs)} bundles; about {tin:,} input tokens; roughly ${est:.0f} on {MODEL} at 14k output and thinking tokens a bundle (prompt {prompt_hash()})")
    if a.plan:
        for b, u in zip(bs, users):
            print(f"  {tokens(u):>7,}  {len(b):2d} files  {b[0]}" + (f" … {b[-1].split('/')[-1]}" if len(b) > 1 else ""))
        return 0
    cache_dir = ROOT / "labeling" / "llm" / f"code_audit_{prompt_hash()}_{MODEL}"
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache = Cache(cache_dir / "calls.jsonl")
    if a.run:
        if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
            return 1
        cl = make_client()

        def one(job):
            b, u = job
            key = "bundle:" + hashlib.sha256("|".join(b).encode()).hexdigest()[:12]
            if cache.get(key):
                return None
            try:
                ans, err, usage = ask(cl, u)
            except Exception as e:                                    # noqa: BLE001
                return f"{b[0]}: {str(e)[:160]}"
            if ans is None:
                return f"{b[0]}: {err}"
            cache.put(key, {"key": key, "files": b, "answer": ans, "usage": usage, "model": MODEL, "at": time.strftime("%Y-%m-%dT%H:%M:%S")})
            return None
        jobs = [(b, u) for b, u in zip(bs, users) if not a.only or any(w in f for w in a.only.split(",") for f in b)]
        with ThreadPoolExecutor(max_workers=a.workers) as pool:
            failed = [r for r in pool.map(one, jobs) if r]
        for f in failed:
            print("  failed:", f)
    if a.run or a.report:
        report(bs, texts, cache)
        return 0
    ap.error("--plan, --run or --report")


if __name__ == "__main__":
    sys.exit(main())
