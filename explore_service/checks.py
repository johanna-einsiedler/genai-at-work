"""What the service checks of a model-written answer before returning it (the Exploratory tab, 2 Dec 2026).

Two checks, for two kinds of error.
  1. Numbers, in code: every number a sentence states must be a number of the result table or of the estimates shown to
     the writer, as written there or rounded to the decimals the sentence uses. The rule and the tokenizer are those of the
     section overviews (scripts/analysis/section_summary.py check, scripts/extraction/claims.py numbers_in), copied here
     because the service ships on its own.
  2. Meaning, by Google's Check Grounding API (Vertex AI Search): each sentence against a set of facts written from the
     same inputs (the result table in words, row by row; what the figure cannot show; the estimates behind it). It returns,
     per sentence, a support score from 0 to 1 and the facts that back it. A sentence that explains or claims what the
     facts do not say scores low. Tried on 2 Dec 2026: true sentences 0.72 to 0.99, an invented mechanism 0.00, swapped
     numbers 0.04; a sentence that joins two rows needs a fact that holds both, hence the table in words as one fact.
A sentence that fails either check is returned with the reason and shown marked, not removed (the user, 1 Dec 2026).
"""
import json
import os
import re
import urllib.error
import urllib.request

NUMTOK = re.compile(r"(?<![A-Za-z\d.])[-−–]?\d[\d,]*(?:\.\d+)?%?")
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
         "half": 0.5, "twice": 2, "double": 2, "doubled": 2, "doubles": 2, "triple": 3, "tripled": 3, "thrice": 3, "quarter": 0.25}
COUNTS = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"}
MODEL_NAME = re.compile(r"\b[A-Za-z]+[-‑]\d[\w.]*")      # GPT-4, Claude-3.5: a name, not a quantity
RID = re.compile(r"^(?:[0-9a-f]{12}|nd[0-9a-f]{10})$")              # a paper of the widened search has an id that starts with nd
# a sentence scoring below it is marked. Provisional (2 Dec 2026, a dozen answers): sentences that restate the table scored
# 0.58 to 0.97, true sentences that join several rows 0.31 to 0.44, false or invented ones 0.00 to 0.23; to be set on the test questions
THRESHOLD = float(os.environ.get("GROUNDING_THRESHOLD", "0.3"))
PROJECT = os.environ.get("GOOGLE_CLOUD_PROJECT") or os.environ.get("GROUNDING_PROJECT") or ""
CAVEATS = ("What this figure can and cannot show: the medians are medians of the estimates as the papers report them, not pooled effects, and nothing is weighted. "
           "A count of significant results is not an effect size. The groups are mostly different studies, so a difference between groups is a difference between kinds of studies, "
           "not a contrast within one sample, and with few studies in a group it may be chance. The figure does not show why a difference exists. "
           "Estimates without a test are not counted among the better or worse ones. The figure summarises reported estimates and is not a causal comparison of the groups. "
           "The figure reports no statistical test of the difference between groups or between years. Counts are of study and task-type units or of studies, not of individual people, "
           "and they do not show how large an effect is. A group that rests on one, two or three studies says little. Estimates come from different tasks, measures and settings.")
# the same for the two other data sets (4 Dec 2026); the experiments' text stays the default
CAVEATS_OF = {
    "experiments": CAVEATS,
    "labour_market": ("What this figure can and cannot show: it counts findings and studies; a count is not an effect size, and nothing is pooled or weighted. "
                      "A study has several findings and can stand under several directions, so the studies of the rows do not add up to the studies in the selection. "
                      "The findings are about different outcomes, countries, data sources and methods. Many of the studies have no design that identifies a cause: "
                      "the figure shows what studies find or report, not that AI caused a change, and it does not show why. "
                      "The findings were read from the papers by a language model and are not yet audited by a person. A group that rests on one, two or three studies says little. "
                      "The figure reports no statistical test of a difference between groups. A finding of no clear change is a finding too."),
    "exposure": ("What this figure can and cannot show: a score says how exposed an occupation is according to one measure, which rates or models what AI could do in the occupation's tasks. "
                 "It is not a forecast of job loss and not a record of what happened to jobs. Scores of different measures are on different scales and are not comparable as numbers. "
                 "A composite is the site's mean of an occupation's percentile ranks on several indices. A correlation is computed over occupations: it says how alike two rankings are, "
                 "nothing about a cause. The scores of a major group are employment-weighted means of its occupations, with United States employment as the weight. "
                 "The measures were built at different times, from different sources, and before or after generative AI."),
}


def numbers_in(text, years=False):
    out = []
    for m in NUMTOK.finditer(text or ""):
        tok = m.group(0).replace(",", "").rstrip("%").lstrip("-−–")
        try:
            v = float(tok)
        except ValueError:
            continue
        if not years and v.is_integer() and 1950 <= v <= 2049:
            continue
        out.append((m.group(0), v, len(tok.split(".")[1]) if "." in tok else 0))
    for w in re.findall(r"[A-Za-z]+", (text or "").lower()):
        if w in WORDS:
            out.append((w, float(WORDS[w]), 2 if WORDS[w] != int(WORDS[w]) else 0))
    return out


def found_in(v, d, pool):
    return any(abs(x - v) < 1e-9 or abs(round(x, d) - v) < 1e-9 for x in pool)


def check_numbers(sentences, inputs_text, scope):
    """inputs_text: everything the writer saw; scope: the ids it may cite. Returns the sentences with `numbers` and `flags`."""
    seen = {v for _, v, _ in numbers_in(inputs_text, years=True)}
    out = []
    for s in sentences:
        text = " ".join(str(s.get("text") or "").split())
        cites = [str(c).strip().strip("`[]") for c in (s.get("cites") or []) if str(c).strip()]
        flags = []
        bad = [c for c in cites if c not in scope]
        if not cites:
            flags.append("it cites nothing")
        elif bad:
            flags.append("it cites what the result does not hold")
        nums = [{"number": tok, "ok": found_in(v, d, seen)} for tok, v, d in numbers_in(MODEL_NAME.sub("", text)) if tok.lower() not in COUNTS]
        missing = [n["number"] for n in nums if not n["ok"]]
        if missing:
            flags.append(f"{'the number' if len(missing) == 1 else 'the numbers'} {', '.join(missing)} {'is' if len(missing) == 1 else 'are'} not in the result")
        out.append({"text": text, "cites": [c for c in cites if c in scope], "kind": s.get("kind") if s.get("kind") in ("aggregate", "study", "caveat") else "aggregate", "numbers": nums, "flags": flags})
    return out


def _token():
    """An access token of the service's own identity (on Cloud Run its service account; on a developer's machine the
    gcloud login). Returns (token, quota project header or None)."""
    import google.auth
    from google.auth.transport.requests import Request
    creds, proj = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    creds.refresh(Request())
    return creds.token, PROJECT or proj


def check_grounding(sentences, facts):
    """Scores each sentence against the facts. Returns (scores per sentence | None, note). A sentence the API splits into
    several claims takes its lowest score; None when the check could not be run."""
    answer = " ".join(s["text"] for s in sentences)
    if not answer.strip() or not facts:
        return None, "nothing to check"
    try:
        token, project = _token()
        if not project:
            return None, "no Google Cloud project is configured for the grounding check"
        body = {"answerCandidate": answer[:12000], "facts": [{"factText": f[:9000], "attributes": {"n": str(i)}} for i, f in enumerate(facts[:190])],
                "groundingSpec": {"citationThreshold": THRESHOLD, "enableClaimLevelScore": True}}
        req = urllib.request.Request(f"https://discoveryengine.googleapis.com/v1/projects/{project}/locations/global/groundingConfigs/default_grounding_config:check",
                                     data=json.dumps(body).encode(), headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "x-goog-user-project": project}, method="POST")
        r = json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return None, f"the grounding check answered {e.code}"
    except Exception as e:  # noqa: BLE001
        return None, f"the grounding check could not be reached ({type(e).__name__})"
    # a claim is a sentence of the answer, with its character span; a sentence takes the lowest score of the claims inside it
    spans, at = [], 0
    for s in sentences:
        i = answer.find(s["text"], at); spans.append((i, i + len(s["text"]))); at = i + len(s["text"])
    scores = [None] * len(sentences)
    for c in r.get("claims") or []:
        a, b = int(c.get("startPos") or 0), int(c.get("endPos") or 0)
        sc = c.get("score")
        if sc is None and c.get("groundingCheckRequired") is False:
            continue
        k = max(range(len(spans)), key=lambda j: min(b, spans[j][1]) - max(a, spans[j][0]))
        v = float(sc) if sc is not None else (1.0 if c.get("citationIndices") else 0.0)
        scores[k] = v if scores[k] is None else min(scores[k], v)
    return scores, f"overall support {float(r.get('supportScore') or 0):.2f}"
