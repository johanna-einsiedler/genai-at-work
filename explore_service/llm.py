"""The two model calls of the Exploratory tab's service (plan a query, write the answer) and their prompts (2 Dec 2026).
One function, `generate`, speaks to the Gemini web API with the key from the environment; the prompts are files under
prompts/, the planner's filled in from the exported tables' own description (data/tables.json), so that a prompt cannot
name a column the tables do not have. A hash of prompt and schema goes into every log line."""
import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = os.environ.get("EXPLORE_MODEL", "gemini-4-hydrogen")    # answers in seconds; gemini-3.8-flash took 17 to 95 s on 1 Dec 2026
PRICE = {"gemini-4-hydrogen": (1.5, 7.5), "gemini-3.1-pro-preview": (2.0, 12.0), "gemini-3.8-flash": (0.75, 3.75)}   # $ per million tokens in, out
PLAN = {"version": "plan_sql_v4", "max_tokens": 4000, "thinking": 1024}   # v4 (2 Dec 2026): `steps`, the query read out in plain words; v3 (the task types as the default rows), v2 (follow-up questions) and v1 stay in prompts/ as the records
WRITE = {"version": "write_sql_v1", "max_tokens": 4000, "thinking": 1024}
STR = {"type": "string"}
PLAN_SCHEMA = {"type": "object", "properties": {
    "answerable": {"type": "boolean"}, "cannot": STR, "try_instead": {"type": "array", "items": STR},
    "standalone": STR, "where": STR, "sql": STR, "explanation": STR, "steps": {"type": "array", "items": STR},
    "chart": {"type": "object", "properties": {"type": {"type": "string", "enum": ["bar", "dots", "line", "table"]}, "x": STR, "y": STR, "series": STR,
                                               "y_format": {"type": "string", "enum": ["percent", "share", "count", "number"]}, "title": STR, "x_label": STR, "y_label": STR},
              "required": ["type", "x", "y", "series", "y_format", "title", "x_label", "y_label"]},
    "follow_ups": {"type": "array", "items": STR}},
    "required": ["answerable"]}       # the properties stand in the order an answer is written in (the prompt's examples keep it): the model writes them in this order and cannot return to one it passed over
WRITE_SCHEMA = {"type": "object", "properties": {"sentences": {"type": "array", "items": {"type": "object", "properties": {
    "text": STR, "cites": {"type": "array", "items": STR}, "numbers": {"type": "array", "items": STR}, "kind": {"type": "string", "enum": ["aggregate", "study", "caveat"]}},
    "required": ["text", "cites", "numbers", "kind"]}}}, "required": ["sentences"]}


def _key():
    k = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not k:
        raise RuntimeError("no GOOGLE_API_KEY in the environment")
    return k


def plan_system(meta):
    """The planner's prompt with the tables' own columns and values."""
    lines = []
    for c in meta["columns"]:
        vals = ""
        if c.get("values"):
            shown = c["values"][:16]
            vals = " Values: " + ", ".join(f"`{v['value']}`" + (f" ({v['label']}, {v['studies']})" if v.get("label") else f" ({v['studies']})") for v in shown) \
                + (f"; and {len(c['values']) - 16} rarer values" if len(c["values"]) > 16 else "") + ". The number is the studies that have the value."
        lines.append(f"- `{c['name']}`: {c['meaning']}.{vals}")
    t = (HERE / "prompts" / f"{PLAN['version']}.md").read_text(encoding="utf-8")
    return t.replace("{{N_STUDIES}}", str(meta["studies"])).replace("{{COLUMNS}}", "\n".join(lines)).replace("{{STUDY_COLUMNS}}", ", ".join(f"`{c['name']}`" for c in meta["study_columns"]))


def write_system():
    return (HERE / "prompts" / f"{WRITE['version']}.md").read_text(encoding="utf-8")


def prompt_hash(system, schema):
    return hashlib.sha256((system + json.dumps(schema, sort_keys=True)).encode()).hexdigest()[:10]


def generate(system, user, schema, *, max_tokens, thinking, model=None):
    """One JSON answer. Returns (answer | None, error | None, usage with seconds and an estimated cost)."""
    model = model or MODEL
    body = {"system_instruction": {"parts": [{"text": system}]}, "contents": [{"role": "user", "parts": [{"text": user}]}],
            "generationConfig": {"temperature": 0, "maxOutputTokens": max_tokens, "responseMimeType": "application/json", "responseJsonSchema": schema,
                                 "thinkingConfig": {"thinkingBudget": thinking}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": _key()}, method="POST")
    t0, usage = time.time(), {"model": model}
    for attempt in range(2):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=60)); break
        except urllib.error.HTTPError as e:
            if attempt or e.code not in (429, 500, 503):
                return None, f"api:{e.code}", {**usage, "seconds": round(time.time() - t0, 1)}
            time.sleep(1.5)
        except Exception as e:  # noqa: BLE001
            if attempt:
                return None, f"api:{type(e).__name__}", {**usage, "seconds": round(time.time() - t0, 1)}
            time.sleep(1.0)
    u = r.get("usageMetadata") or {}
    tin, tout = u.get("promptTokenCount", 0) or 0, (u.get("candidatesTokenCount", 0) or 0) + (u.get("thoughtsTokenCount", 0) or 0)
    pin, pout = PRICE.get(model, (2.0, 12.0))
    usage.update(input_tokens=tin, output_tokens=tout, seconds=round(time.time() - t0, 1), cost=round((tin * pin + tout * pout) / 1e6, 5))
    try:
        text = r["candidates"][0]["content"]["parts"][0]["text"]
        return json.loads(text), None, usage
    except Exception as e:  # noqa: BLE001
        return None, f"no_json:{type(e).__name__}", usage
