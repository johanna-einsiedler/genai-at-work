#!/usr/bin/env python3
"""Pictures for a presentation (16:9), drawn from the files behind the Methods page.

- flow_experiments, flow_labor_market: the flow of records of a review, as a funnel. Every band is a count of records, all
  on one linear scale (the width of the first band is the number of records found), so the picture shows where the records
  leave; beside each narrowing stand the step, the number that left and the main reasons.
- search_terms: the experiments' search on one slide: where we searched, the rule (a term of every category), the terms
  category by category (rows joined by AND, terms in a row by OR), the widened search's additions marked.
- screening_steps: the experiments' screening step by step: what the model asks at each step, its answers with their counts,
  the check by a person, and what is routed to a person.
- extraction: one paper (Noy and Zhang 2023) and the three kinds of record taken from it: design, units, estimates.

    python3 -m scripts.dashboard.slide_figures               # team_notes/slides/*.html, *.png (3840 x 2160) and *.pdf
    python3 -m scripts.dashboard.slide_figures --no-render   # the HTML only (no browser needed)

The numbers are read from dashboard/data/screening.json and screening_t3.json (scripts.dashboard.screening_flow writes
them; run it first after a build), the widened search's extra terms from scripts/search/blocks.json. Nothing is typed in
here but the words: the short forms of the reasons (SHORT), the names of the steps and of the counts between them.
The PNG and the PDF are rendered with Playwright's Chromium; the fonts (Inter, Newsreader) come from Google Fonts, so the
rendering needs a connection, and falls back to the system's fonts without one.
"""
import html
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..paths import ROOT  # noqa: E402

OUT = ROOT / "team_notes" / "slides"
DATA = ROOT / "dashboard" / "data"
BLOCKS = ROOT / "scripts" / "search" / "blocks.json"

W, H, PAD = 1920, 1080, 72
INK, MUTED, STROKE, LEADER = "#1f1f1f", "#5f6368", "#4a4a4a", "#9aa0a6"
REVIEWS = {
    "t1": {"file": "screening.json", "name": "Experiments", "colour": "#68bbff", "tint": "#e6f3ff", "slug": "flow_experiments"},
    "t3": {"file": "screening_t3.json", "name": "Labor market studies", "colour": "#dbb76f", "tint": "#f8f0df", "slug": "flow_labor_market"},
}

# the step between two counts, as the slide names it
STEP = {"search": "Duplicates and unusable records", "abstract": "Abstract screening", "retrieval": "Full-text retrieval",
        "document": "Document check", "gate": "Sample size", "criteria": "Criteria at full text",
        "record": "Check after extraction", "studies": "One entry per study"}
# what a count is called once a step is passed (the first count is "records found")
AFTER = {
    "t1": {"search": "abstracts screened", "abstract": "kept at the abstract", "retrieval": "full texts retrieved",
           "document": "passed the document check", "gate": "passed the sample-size rule", "criteria": "meet every criterion",
           "record": "reports included", "studies": "studies included"},
    "t3": {"search": "abstracts screened", "abstract": "kept at the abstract", "retrieval": "full texts read so far",
           "criteria": "meet every criterion, on generative AI", "record": "kept after the check", "studies": "studies included"},
}
# the word for the records that do not go on, where "excluded" would be wrong
WORD = {"t1": {"search": "removed", "retrieval": "not retrieved", "studies": "counted with their study"},
        "t3": {"search": "removed", "retrieval": "not read yet (not excluded)", "record": "left out",
               "studies": "counted with their study"}}
# (how a reason starts in the file, its words on the slide); reasons with the same words on the slide are added up
SHORT = [
    ("duplicate records", "duplicates across the sources"),
    ("outside the search terms", "outside the terms once the abstract was filled in"),
    ("200 people or fewer, or no count", "200 people or fewer, or no count"),
    ("no experimental or quasi-experimental comparison", "no (quasi-)experimental comparison"),
    ("the file read was another paper's", "the file was another paper's"),
    ("statistics per recipient", "counted per recipient or document"),
    ("no abstract retrievable", "no abstract"),
    ("200 people or fewer stated in the abstract", "200 people or fewer"),
    ("inaccessible", "behind a human check, a paywall or a login"),
    ("no paper exists", "no paper exists (a registration, a data deposit, a poster)"),
    ("the site or the link fails", "the link fails or holds no PDF"),
    ("a thesis", "theses"),
    ("an abstract, a poster or slides", "abstracts, posters or slides"),
    ("the file is not the paper", "not the paper's file"),
    ("no results:", "registrations, protocols or proposals"),
    ("not a paper:", "news, editorials or front matter"),
    ("another report of an included study", "further reports of a study already included"),
    ("a scan without a readable text", "scans that wait for a reader"),
    ("the record's own label says the paper does not fit", "do not fit by the record's own label"),
    ("left out by a person in a review of scope", "out of scope, by a person"),
    ("not a primary empirical study", "reviews or essays"),
    ("a rule: no result", "no result, a thesis, or 200 or fewer"),
    ("the record's label of the role of AI", "AI as a hiring tool, or adoption only"),
    ("an earlier version of an included study", "earlier versions of a study already included"),
    ("not about generative AI: AI and machine learning", "on AI in general, not generative AI"),
    ("not about generative AI: automation", "on automation or robots"),
    ("not about generative AI: another kind", "another kind of AI"),
]
MONTHS = "January February March April May June July August September October November December".split()

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">')
BASE_CSS = f"""
@page {{ size: {W}px {H}px; margin: 0; }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; }}
body {{ width: {W}px; height: {H}px; position: relative; overflow: hidden; background: #ffffff; color: {INK};
  font-family: Inter, "Helvetica Neue", Arial, sans-serif; font-variant-numeric: lining-nums tabular-nums;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
h1 {{ position: absolute; left: {PAD}px; top: 46px; margin: 0; font: 500 52px/1.1 Newsreader, Georgia, serif; letter-spacing: -0.01em; }}
.sw {{ display: inline-block; border: 1.5px solid {STROKE}; }}
h1 .sw {{ width: 26px; height: 26px; border-radius: 6px; margin-right: 18px; vertical-align: 2px; }}
.sub {{ position: absolute; left: {PAD}px; top: 116px; width: {W - 2 * PAD}px; margin: 0; font-size: 22px; line-height: 1.35; color: {MUTED}; }}
.foot {{ position: absolute; left: {PAD}px; bottom: 28px; width: {W - 2 * PAD}px; margin: 0; font-size: 17px; line-height: 1.4; color: {MUTED}; }}
.foot b {{ color: {INK}; font-weight: 600; }}
"""


def esc(s):
    return html.escape(str(s), quote=True)


def fmt(n):
    return f"{n:,}"


def day(iso):
    y, m, d = (int(x) for x in iso[:10].split("-"))
    return f"{d} {MONTHS[m - 1]} {y}"


def short(reason):
    for start, words in SHORT:
        if reason.startswith(start):
            return words
    return reason


def reasons(stage, most=4):
    """The reasons of a step in the slide's words, largest first; beyond `most` entries the smallest are added up as 'other'."""
    total = {}
    for o in stage["out"]:
        total[short(o["reason"])] = total.get(short(o["reason"]), 0) + o["n"]
    rows = sorted(total.items(), key=lambda kv: -kv[1])
    if len(rows) > most:
        rows = rows[:most - 1] + [("other", sum(n for _, n in rows[most - 1:]))]
    return rows


def sources_line(search):
    """The sources in words, from the file: the indexes and the hand-searched databases by name, the series as a group."""
    by = {}
    for s in search["sources"]:
        by.setdefault(s["group"], []).append(s["name"])
    series = [n for n in by.get("Working-paper series", []) if n != "SSRN"]
    named = by.get("General indexes", []) + (["SSRN"] if "SSRN" in by.get("Working-paper series", []) else []) + by.get("Searched by hand", [])
    line = ", ".join(named)
    if series:
        line += f" and the working-paper series of {', '.join(series[:-1])} and {series[-1]}" if len(series) > 1 else f" and the {series[0]} working-paper series"
    return line, "Citation search" in by


# ── the flow of records ───────────────────────────────────────────────────────────────────────────────────────────────

def flow(key):
    r = REVIEWS[key]
    d = json.loads((DATA / r["file"]).read_text(encoding="utf-8"))
    stages, counts, search = d["stages"], d.get("counts", {}), d["search"]
    states = [(stages[0]["in"], "records found")] + [(s["kept"], AFTER[key].get(s["id"], s["name"].lower())) for s in stages]
    n = len(states)
    # the experiments' slide is the brief one (the user, 5 Dec 2026): the step and its count only, no reasons, no footnote,
    # and the sources on the search-terms slide; the labour-market slide keeps its reasons and notes
    brief = key == "t1"
    # geometry: the label of a count at the left, the funnel in the middle, the step (and its reasons) at the right
    y0, y1, hb = (182, 1030, 40) if brief else (206, 952, 38)
    pitch = (y1 - hb - y0) / (n - 1)
    fx, fw = 420, 520
    cx = fx + fw / 2
    rx = fx + fw + 64
    rw = W - PAD - rx
    width = [max(6.0, fw * c / states[0][0]) for c, _ in states]
    top = [y0 + i * pitch for i in range(n)]
    shapes, labels = [], []
    for i in range(n - 1):                                        # the narrowing between two counts, and its leader to the text
        a, b, ya, yb = width[i], width[i + 1], top[i] + hb, top[i + 1]
        shapes.append(f'<polygon points="{cx - a / 2:.1f},{ya:.1f} {cx + a / 2:.1f},{ya:.1f} {cx + b / 2:.1f},{yb:.1f} {cx - b / 2:.1f},{yb:.1f}" fill="{r["colour"]}" fill-opacity="0.28"/>')
        ym, xe = (ya + yb) / 2, cx + (a + b) / 4
        shapes.append(f'<line x1="{xe + 8:.1f}" y1="{ym:.1f}" x2="{rx - 18}" y2="{ym:.1f}" stroke="{LEADER}" stroke-width="1.5" stroke-dasharray="2 5" stroke-linecap="round"/>')
        shapes.append(f'<circle cx="{rx - 18}" cy="{ym:.1f}" r="3.2" fill="{LEADER}"/>')
        s = stages[i]
        out = s["in"] - s["kept"]
        word = WORD[key].get(s["id"], s.get("out_word", "excluded"))
        rows = reasons(s)
        why = rows[0][0] if len(rows) == 1 else " · ".join(f"<b>{fmt(k)}</b> {esc(t)}" for t, k in rows)
        checked = CHECK_LINE.get(s["id"]) if brief else None          # the check by people, one line (the user, 5 Dec 2026)
        labels.append(f'<div class="step" style="left:{rx}px; top:{ym - pitch / 2:.1f}px; width:{rw}px; height:{pitch:.1f}px">'
                      f'<p class="what"><b>{esc(STEP.get(s["id"], s["name"]))}</b><span class="dot">·</span>{fmt(out)} {esc(word)}</p>'
                      + ("" if brief else f'<p class="why">{why if len(rows) > 1 else esc(why)}</p>')
                      + (f'<p class="checked"><span class="tick">✓</span><span>{checked}</span></p>' if checked else "") + '</div>')
    for i, (c, name) in enumerate(states):                        # the counts, drawn over the narrowings
        x = cx - width[i] / 2
        shapes.append(f'<rect x="{x:.1f}" y="{top[i]:.1f}" width="{width[i]:.1f}" height="{hb}" rx="{min(5, width[i] / 2):.1f}" fill="{r["colour"]}" stroke="{STROKE}" stroke-width="1.25"/>')
        last = " last" if i == n - 1 else ""
        labels.append(f'<div class="state{last}" style="left:{PAD}px; top:{top[i] + hb / 2 - 45:.1f}px; width:{fx - 30 - PAD}px; height:90px">'
                      f'<b>{fmt(c)}</b><span>{esc(name)}</span></div>')
    found, final = states[0][0], states[-1][0]
    named, citation = sources_line(search)
    window = f"published from {day(search['window'][0])} to {day(search['window'][1])}"
    if brief:
        sub = "A language model screens and extracts; people check samples of its decisions."
        foot = ""
    else:
        page = counts.get("page", {})
        sub = (f"Searched: {named}; {window}. A language model screens and extracts. "
               f"Preliminary: the full-text step is not finished and the later steps are not yet audited by a person.")
        foot = (f"<b>{fmt(page.get('n_findings', 0))} main findings</b> in the {fmt(final)} studies. "
                f"The {fmt(page.get('n_missing_pdf', 0))} records without a full text are read as the files arrive. Widths to scale. As of {day(d['built'])}.")
    css = BASE_CSS + f"""
svg {{ position: absolute; left: 0; top: 0; }}
.state {{ position: absolute; display: flex; flex-direction: column; justify-content: center; align-items: flex-end; text-align: right; }}
.state b {{ font-size: 34px; line-height: 1.05; font-weight: 700; letter-spacing: -0.01em; }}
.state span {{ font-size: 20px; line-height: 1.25; color: {MUTED}; }}
.state.last b {{ font-size: 44px; }} .state.last span {{ color: {INK}; font-weight: 600; }}
.step {{ position: absolute; display: flex; flex-direction: column; justify-content: center; }}
.step p {{ margin: 0; }}
.what {{ font-size: {26 if brief else 21}px; line-height: 1.28; }} .what b {{ font-weight: 700; }} .what .dot {{ margin: 0 9px; color: {LEADER}; }}
.why {{ font-size: 18px; line-height: 1.3; color: {MUTED}; margin-top: 2px !important; }} .why b {{ color: {INK}; font-weight: 600; }}
.checked {{ display: flex; align-items: flex-start; gap: 10px; font-size: 19px; line-height: 1.3; color: {MUTED}; margin-top: 6px !important; }}
.checked b {{ color: {INK}; font-weight: 600; }}
.tick {{ flex: none; margin-top: 1px; width: 24px; height: 24px; border-radius: 50%; background: {INK}; color: #ffffff; display: grid; place-items: center; font-size: 14px; font-weight: 700; }}
"""
    title = f"{r['name']}: from {fmt(found)} records to {fmt(final)} studies"
    body = (f'<h1><span class="sw" style="background:{r["colour"]}"></span>{esc(title)}</h1><p class="sub">{esc(sub)}</p>'
            f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{"".join(shapes)}</svg>'
            f'{"".join(labels)}' + (f'<p class="foot">{foot}</p>' if foot else ""))
    return r["slug"], title, css, body


# ── the search terms ──────────────────────────────────────────────────────────────────────────────────────────────────

def terms_html(terms):
    # the separator stays with the term before it, so that no line starts with a dot
    return " ".join(f'<span class="t">{esc(x)}{"" if i == len(terms) - 1 else "<span class=sep> ·</span>"}</span>' for i, x in enumerate(terms))


# three examples a category (the user, 5 Dec 2026: no full lists on the slide); each must be one of the category's terms
EXAMPLES = {"GenAI": ["generative AI", "ChatGPT", "GitHub Copilot"], "Population": ["employees", "freelancers", "software developers"],
            "Outcome": ["productivity", "output quality", "time savings"],
            "Design": ["randomized controlled trial", "field experiment", "difference-in-differences"]}


def search_terms():
    """The experiments' search on one slide (the user, 5 Dec 2026): where we searched, large, then the rule (a title or
    abstract needs a term from each category) with each category's number of terms and three examples."""
    t1 = json.loads((DATA / "screening.json").read_text(encoding="utf-8"))["search"]
    blocks = json.loads(BLOCKS.read_text(encoding="utf-8"))["blocks"]
    rows = t1["terms"]
    by = {r["role"]: r["terms"] for r in rows if r["group"] > 0}
    cats = [("GenAI", [x for r in rows if r["group"] == 0 for x in r["terms"]], 0),
            ("Population", by["Population"], len(blocks["T1_B_population_more"]["terms"])),
            ("Outcome", by["Outcome"], 0), ("Design", by["Design"], len(blocks["T1_D_design_wide"]["terms"]))]
    for name, terms, _ in cats:
        assert all(e in terms for e in EXAMPLES[name]), (name, EXAMPLES[name])
    groups = {}
    for s in t1["sources"]:
        g = {"General indexes": "Literature databases", "Searched by hand": "Literature databases", "Working-paper series": "Working-paper series"}.get(s["group"], s["group"])
        groups.setdefault(g, []).append("Works citing or cited by the included reports" if g == "Citation search" else s["name"])
    where = "".join(f'<div class="grp"><h3>{esc(g)}</h3>{"".join(f"<p class=src>{esc(n)}</p>" for n in names)}</div>' for g, names in groups.items())
    window = f"Papers published from {day(t1['window'][0])} to {day(t1['window'][1])} (the widened search of 1 December 2026 runs to that day)"
    cards = '<span class="and">AND</span>'.join(
        f'<div class="cat"><h3>{esc(name)}</h3><p class="n">{len(terms)} terms{f" (+{more} widened)" if more else ""}, for example</p>'
        + "".join(f'<p class="ex">{esc(e)}</p>' for e in EXAMPLES[name]) + '</div>' for name, terms, more in cats)
    blue, tint = REVIEWS["t1"]["colour"], REVIEWS["t1"]["tint"]
    css = BASE_CSS + f"""
.where {{ position: absolute; left: {PAD}px; top: 132px; width: {W - 2 * PAD}px; }}
.where h2 {{ margin: 0; font-size: 30px; font-weight: 700; }} .where .win {{ margin: 6px 0 0; font-size: 21px; color: {MUTED}; }}
.groups {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 22px; margin-top: 20px; }}
.grp {{ border-radius: 16px; background: {tint}; padding: 18px 24px 20px; }}
.grp h3 {{ margin: 0 0 10px; font-size: 16px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: {MUTED}; }}
.src {{ margin: 0; font-size: 34px; line-height: 1.32; font-weight: 600; }}
.grp:last-child .src {{ font-size: 30px; line-height: 1.25; }}
.rule {{ position: absolute; left: {PAD}px; top: 662px; width: {W - 2 * PAD}px; margin: 0; font-size: 28px; line-height: 1.3; }}
.rule b {{ font-weight: 700; }}
.cats {{ position: absolute; left: {PAD}px; top: 724px; width: {W - 2 * PAD}px; display: flex; align-items: stretch; gap: 14px; }}
.cat {{ flex: 1 1 0; min-width: 0; border: 1.5px solid {STROKE}; border-radius: 16px; padding: 18px 22px 20px; background: #ffffff; }}
.cat h3 {{ display: inline-block; margin: 0; font-size: 28px; font-weight: 700; background: {blue}; border: 1.5px solid {STROKE}; border-radius: 10px; padding: 2px 14px; }}
.cat .n {{ margin: 12px 0 6px; font-size: 17px; color: {MUTED}; }}
.cat .ex {{ margin: 4px 0 0; font-size: 25px; line-height: 1.25; }}
.and {{ flex: none; align-self: center; font: 700 15px Inter, sans-serif; letter-spacing: 0.09em; color: #ffffff; background: {STROKE}; border-radius: 999px; padding: 5px 11px; }}
"""
    title = "Search: experiments"
    body = (f'<h1><span class="sw" style="background:{blue}"></span>{esc(title)}</h1>'
            f'<div class="where"><h2>Where we searched</h2><p class="win">{esc(window)}</p><div class="groups">{where}</div></div>'
            f'<p class="rule">A title or abstract must contain <b>at least one term from each category:</b></p><div class="cats">{cards}</div>')
    return "search_terms", title, css, body



# ── the screening step by step (experiments) ──────────────────────────────────────────────────────────────────────────

# the checks by a person, as the Methods page gives them (dashboard/methods.html, the templates data-review="t1"; typed by
# hand there too): what was read, the headline number and what it means
CHECKS = {
    "abstract": ("Two coders labelled a random sample of 200 records; one author read 150 exclusions blind", "90%", "recall",
                 "of the relevant records kept, both checks pooled (95% CI 73 to 97%)"),
    "document": None,
    "gate": ("One author read a stratified random sample of 90 exclusions blind", "0 of 90", "",
             "had more than 200 people: at most 5.9% of the exclusions wrong (one-sided 95% bound)"),
    "criteria": ("One author read the 44 exclusions outside the calibration set blind", "41 of 44", "confirmed",
                 "2 of the other 3 meet every criterion and are now included"),
}
FLAGGED_READ = 23    # papers whose record flagged a criterion, read by one author, all excluded (Methods page, step 7)
# the same checks in one line each, under the steps of the experiments' funnel (the user, 5 Dec 2026: the abstract screening
# and the criteria at full text)
CHECK_LINE = {
    "abstract": "<b>Checked by people:</b> 200 random records coded by the three authors (two per record) and 150 exclusions read blind: 90% recall",
    "criteria": "<b>Checked by people:</b> one author read the 44 exclusions blind: 41 confirmed",
}


def screening_steps():
    d = json.loads((DATA / "screening.json").read_text(encoding="utf-8"))
    st, counts = {s["id"]: s for s in d["stages"]}, d.get("counts", {})
    a, b, c, j = st["abstract"], st["document"], st["gate"], st["criteria"]
    by = j["by"]                     # who excluded at step 4: the model's cut, a person's count of the open sample sizes, the authors' full reads
    judged_out, reader, full_read = by["model"], by["sample_size_read"], by["full_read"]
    fl = counts.get("flagged", {})
    blue, tint = REVIEWS["t1"]["colour"], REVIEWS["t1"]["tint"]

    def chip(kind, answer, then, n):
        return (f'<div class="chip"><span class="swc {kind}"></span><div><b>{esc(answer)}</b><span>{esc(then)}</span></div>'
                f'<strong>{fmt(n)}</strong></div>')

    def check(key):
        ch = CHECKS.get(key)
        if not ch:
            return '<div class="chk none"><p class="eye">Checked by a person</p><p class="who">Not yet: the step was added on 3 December 2026.</p></div>'
        who, big, unit, what = ch
        return (f'<div class="chk"><p class="eye">Checked by a person</p><p class="who">{esc(who)}</p>'
                f'<p class="big">{esc(big)}{f" <small>{esc(unit)}</small>" if unit else ""}</p><p class="what">{esc(what)}</p></div>')

    cols = [
        ("Abstract screening", f"{fmt(a['in'])} titles and abstracts", "Could the paper meet the review's criteria?",
         "Five readings of the title and abstract. Excluded only when every reading finds a criterion not met.",
         [chip("on", "Yes, or unclear", "goes on to the full text", a["kept"]), chip("out", "No, in every reading", "excluded", a["in"] - a["kept"])], "abstract"),
        ("Document check", f"{fmt(b['in'])} full texts", "Is it a full article?",
         "Two readings of the start and the end of the file: in English, with results, not a thesis, an abstract, a poster or slides.",
         [chip("on", "Yes", "goes on", b["kept"]), chip("out", "No, in both readings", "excluded", b["in"] - b["kept"])], "document"),
        ("Sample size", f"{fmt(c['in'])} papers", "More than 200 participants?",
         "Two readings count the people doing the work in every study of the paper.",
         [chip("on", "Yes, in both readings", "goes on", c["passed"]), chip("out", "No, in both readings", "excluded", c["in"] - c["kept"]),
          chip("person", "Readings differ, or no count", "to a person (step 5)", c["open"])], "gate"),
        ("Criteria at full text", f"{fmt(j['in'])} papers", "Probability below 0.05 for any criterion?",
         "Five readings give the probability that the paper meets each criterion: the design, generative AI, a work outcome.",
         [chip("out", "Yes", "excluded", judged_out), chip("on", "No", "goes on", j["in"] - judged_out)], "criteria"),
    ]
    head = "".join(f'<div class="hd" style="grid-column:{i + 1}; grid-row:1"><span class="k">{i + 1}</span><div><b>{esc(name)}</b><span>{esc(n)}</span></div></div>'
                   for i, (name, n, *_rest) in enumerate(cols))
    head += '<div class="hd person" style="grid-column:5; grid-row:1"><span class="k">5</span><div><b>Human review</b><span>what the model leaves open or flags</span></div></div>'
    body = "".join(f'<div class="q" style="grid-column:{i + 1}; grid-row:2"><p class="eye">The model asks</p><p class="ask">{esc(q)}</p><p class="how">{esc(how)}</p></div>'
                   f'<div class="ans" style="grid-column:{i + 1}; grid-row:3">{"".join(chips)}</div>'
                   f'<div style="grid-column:{i + 1}; grid-row:4">{check(key)}</div>'
                   for i, (_n, _c, q, how, chips, key) in enumerate(cols))
    items = [(c["open"], "Sample size left open at step 3", f"A person counts the participants from the full text: {reader} excluded."),
             (fl.get("judge", 0), "Kept at step 4 with a doubt", "The model kept the paper but flagged it: it stays in until a reader has seen it."),
             (fl.get("headline", 0), "A headline number that may be mis-extracted", "Found by the check of the extracted record: waits for a reader."),
             (fl.get("no_text", 0), "A file whose text cannot be read", "Waits for a reader.")]
    lis = "".join(f'<li><strong>{fmt(n)}</strong><div><b>{esc(t1)}</b><span>{esc(t2)}</span></div></li>' for n, t1, t2 in items if n)
    body += (f'<div class="hr" style="grid-column:5; grid-row:2 / 5"><p class="eye">A person decides</p><ul>{lis}</ul>'
             f'<p class="rule"><b>A record that flags a criterion</b> after extraction leaves by rule: one author read the first {FLAGGED_READ} such papers and excluded every one.</p>'
             f'<p class="note">The waiting papers are counted over both searches (the first and the widened one).</p></div>')
    # the arrows: between the steps, and down each column from the question to the answers and to the check
    x0, gap, top = PAD, 40, 186
    colw = (W - 2 * PAD - 4 * gap) / 5
    rows, rgap = [96, 178, 206, 216], 26
    ys = [top]
    for h in rows[:-1]:
        ys.append(ys[-1] + h + rgap)
    svg = []
    for i in range(4):
        xa, xb, y = x0 + (i + 1) * colw + i * gap + 6, x0 + (i + 1) * (colw + gap) - 8, top + rows[0] / 2
        svg.append(f'<line x1="{xa:.1f}" y1="{y}" x2="{xb - 6:.1f}" y2="{y}" stroke="{STROKE}" stroke-width="2.5"/>'
                   f'<path d="M {xb - 10:.1f} {y - 7} L {xb:.1f} {y} L {xb - 10:.1f} {y + 7} z" fill="{STROKE}"/>')
    for i in range(5):
        x = x0 + i * (colw + gap) + colw / 2
        for k in ((0,) if i == 4 else (0, 1, 2)):
            y1, y2 = ys[k] + rows[k] + 3, ys[k + 1] - 3
            dash = ' stroke-dasharray="3 5"' if k == 2 else ""
            svg.append(f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2 - 7:.1f}" stroke="{STROKE}" stroke-width="2"{dash}/>'
                       f'<path d="M {x - 6:.1f} {y2 - 9:.1f} L {x:.1f} {y2:.1f} L {x + 6:.1f} {y2 - 9:.1f} z" fill="{STROKE}"/>')
    rec, stu = st["record"], st["studies"]
    legend = (f'<p class="legend"><span class="lg"><span class="swc on"></span>goes on</span><span class="lg"><span class="swc out"></span>excluded</span>'
              f'<span class="lg"><span class="swc person"></span>to a person</span></p>')
    foot = (f'Of the {fmt(j["in"] - judged_out)} that go on at step 4, a person excludes {fmt(reader)} on the count of participants and the authors\' own full reads '
            f'{fmt(full_read)} more: {fmt(j["kept"])} papers are extracted into a record. After extraction {fmt(rec["in"] - rec["kept"])} more leave and '
            f'{fmt(stu["in"] - stu["kept"])} further reports count with their study: <b>{fmt(stu["kept"])} studies</b>. First search; as of {day(d["built"])}.')
    css = BASE_CSS + f"""
.grid {{ position: absolute; left: {x0}px; top: {top}px; width: {W - 2 * PAD}px; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr));
  grid-template-rows: {" ".join(f"{h}px" for h in rows)}; gap: {rgap}px {gap}px; }}
.grid > * {{ min-width: 0; min-height: 0; }}
svg {{ position: absolute; left: 0; top: 0; }}
.eye {{ margin: 0 0 6px; font-size: 13px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: {MUTED}; }}
.hd {{ display: flex; align-items: center; gap: 14px; padding: 0 18px; border-radius: 14px; background: {blue}; border: 1.5px solid {STROKE}; }}
.hd .k {{ flex: none; width: 40px; height: 40px; border-radius: 50%; background: #ffffff; border: 1.5px solid {STROKE}; display: grid; place-items: center; font: 700 21px Inter, sans-serif; }}
.hd b {{ display: block; font-size: 24px; line-height: 1.15; }} .hd span {{ display: block; font-size: 17px; margin-top: 3px; }}
.hd.person {{ background: {INK}; color: #ffffff; }} .hd.person .k {{ color: {INK}; }}
.q {{ border: 1.5px solid #dadce0; border-radius: 14px; padding: 14px 18px; background: #ffffff; }}
.ask {{ margin: 0; font: 500 27px/1.15 Newsreader, Georgia, serif; }}
.how {{ margin: 8px 0 0; font-size: 15.5px; line-height: 1.38; color: {MUTED}; }}
.ans {{ display: flex; flex-direction: column; gap: 8px; }}
.chip {{ display: grid; grid-template-columns: 20px minmax(0, 1fr) auto; gap: 12px; align-items: center; padding: 8px 14px; border-radius: 12px; background: {tint}; }}
.chip b {{ display: block; font-size: 17px; line-height: 1.2; }} .chip span {{ display: block; font-size: 15px; color: {MUTED}; margin-top: 1px; }}
.chip strong {{ font-size: 28px; font-weight: 700; letter-spacing: -0.01em; }}
.swc {{ display: inline-block; width: 20px; height: 20px; border-radius: 5px; border: 1.5px solid {STROKE}; }}
.swc.on {{ background: {blue}; }} .swc.out {{ background: repeating-linear-gradient(135deg, #bdbdbd 0 3px, #ffffff 3px 6px); }}
.swc.person {{ background: {INK}; }}
.chk {{ height: 100%; border-radius: 14px; background: #f1f3f4; padding: 14px 18px; }}
.chk .who {{ margin: 0; font-size: 15.5px; line-height: 1.36; }}
.chk .big {{ margin: 8px 0 0; font: 500 44px/1 Newsreader, Georgia, serif; }} .chk .big small {{ font: 600 18px Inter, sans-serif; color: {MUTED}; margin-left: 4px; }}
.chk .what {{ margin: 6px 0 0; font-size: 15px; line-height: 1.36; color: {MUTED}; }}
.chk.none .who {{ color: {MUTED}; }}
.hr {{ border: 2px solid {INK}; border-radius: 14px; padding: 14px 18px; background: #ffffff; display: flex; flex-direction: column; }}
.hr ul {{ list-style: none; margin: 4px 0 0; padding: 0; display: grid; gap: 14px; }}
.hr li {{ display: grid; grid-template-columns: 54px minmax(0, 1fr); gap: 10px; align-items: start; }}
.hr li strong {{ font: 500 38px/0.95 Newsreader, Georgia, serif; text-align: right; }}
.hr li b {{ display: block; font-size: 17px; line-height: 1.25; }} .hr li span {{ display: block; font-size: 15px; line-height: 1.36; color: {MUTED}; margin-top: 3px; }}
.hr .rule {{ margin: 18px 0 0; padding-top: 14px; border-top: 1.5px dashed #c4c7c5; font-size: 15.5px; line-height: 1.38; color: {MUTED}; }} .hr .rule b {{ color: {INK}; }}
.hr .note {{ margin: auto 0 0; font-size: 13.5px; line-height: 1.35; color: {MUTED}; }}
.legend {{ position: absolute; right: {PAD}px; top: 120px; margin: 0; font-size: 19px; display: flex; gap: 22px; }}
.lg {{ display: inline-flex; align-items: center; gap: 8px; }} .lg .swc {{ width: 18px; height: 18px; border-radius: 4px; }}
"""
    title = "How the model screens, and where people come in"
    sub = "Experiments. Gemini 3.1 Pro applies fixed rules; people check samples of its decisions and settle what it leaves open."
    html_body = (f'<h1>{esc(title)}</h1><p class="sub">{esc(sub)}</p>'
                 f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{"".join(svg)}</svg>'
                 f'{legend}<div class="grid">{head}{body}</div><p class="foot">{foot}</p>')
    return "screening_steps", title, css, html_body

# ── extraction: one paper, three kinds of record ──────────────────────────────────────────────────────────────────────

SPLIT = ROOT / "labeling" / "split"
EXAMPLE = {"rid": "7c28763e769d", "cite": "Noy and Zhang (2023), Science", "estimate": "E3_2", "main": "E3_1"}
KINDS = [("Design", "what kind of study", "#68bbff", "#c1e2ff"), ("Units", "what is compared, no numbers yet", "#dbb76f", "#f4e5c8"),
         ("Estimates", "every number, under its unit", "#e77c9c", "#edbdc9")]   # blue, ochre, rose: OKLab x100 17.6 normal, 11.8 or more under CVD
WORDS = {"online_rct": "online RCT", "random_assignment": "random", "writing_editing": "writing & editing", "open_ended_assistance": "open-ended assistance",
         "placebo_tool": "placebo tool", "expert": "experts", "down": "lower is better", "up": "higher is better"}


def minus(x, digits):
    """A signed number with a true minus sign."""
    return f"{float(x):+.{digits}f}".replace("-", "−")


def word(v):
    return WORDS.get(str(v), str(v).replace("_", " "))


def marked(text, parts, k):
    """The passage as printed, with the parts the record took from it highlighted in the colour of its kind."""
    out = esc(text)
    for s in parts:
        e = esc(s)
        assert e in out, (s, text[:80])
        out = out.replace(e, f'<mark class="k{k}">{e}</mark>', 1)
    return out


def extraction():
    """One paper, the three kinds of record the model extracts from it (the user, 5 Dec 2026): the design, the units
    (estimands, no numbers) and the estimates, each beside the passage it was taken from. Every passage and value is read
    from the paper's record in labeling/split/<rid>/ (the quotes as the model gave them; shortened with an ellipsis)."""
    rid = EXAMPLE["rid"]
    rec = {f: json.loads((SPLIT / rid / f"{f}.json").read_text(encoding="utf-8")) for f in ("design", "estimands", "estimates")}
    study, task = rec["design"]["study"], rec["design"]["tasks"][0]
    arm_t = [a for a in task["arms"] if a["is_baseline"] in (False, "False")][0]
    arm_c = [a for a in task["arms"] if a["is_baseline"] in (True, "True")][0]
    em = rec["estimands"]
    est = {e["estimate_id"]: e for e in rec["estimates"]["estimates"]}
    e, e_main = est[EXAMPLE["estimate"]], est[EXAMPLE["main"]]
    m = [x for x in em["estimands"] if x["estimand_id"] == e["estimand_id"]][0]
    o = [x for x in em["outcomes"] if x["outcome_id"] == m["outcome_id"]][0]
    arms = {a["arm_id"]: a for a in em["arms"]}
    a_t, a_c = arms[m["arm_id"]], arms[m["vs_arm_id"]]
    v = lambda x: x["value"] if isinstance(x, dict) else x
    counts = json.loads((DATA / "screening.json").read_text(encoding="utf-8"))["counts"]["extraction"]

    # the passages in the paper (left), with what the record took from them marked
    rd = study["research_design"]["quote"].split("... ")
    left = [
        f'<p class="pg">p. {study["research_design"]["page"]}</p><p class="q">{marked(rd[0], ["preregistered online experiment", "453 experienced, college-educated professionals"], 0)}</p>'
        f'<p class="q">{marked(study["identification_strategy"]["quote"], ["randomly assigned"], 0)} … '
        f'{marked(arm_t["ai_model"]["quote"], ["GPT-3.5"], 0)}</p>',
        f'<p class="pg">p. {a_t["page"]}</p><p class="q">{marked(a_t["quote"].split(" between")[0], ["register for ChatGPT"], 1)} …</p>'
        f'<p class="q">{marked(a_c["quote"].split(" in an attempt")[0], ["register for the LaTeX editor Overleaf"], 1)} …</p>'
        f'<p class="q">… {marked(o["quote"].split(" and took")[0], ["time spent on the tasks"], 1)} …</p>',
        f'<p class="pg">Fig. {e["source"]["exhibit"].split()[-1]}, panel {e["source"]["panel"]}, p. {e["source"]["page"]}</p>'
        f'<div class="bars"><div><span>Control</span><i style="width:{100 * float(e["mean_ref"]) / 30:.0f}%"></i><b>{e["mean_ref"]}</b></div>'
        f'<div><span>ChatGPT</span><i style="width:{100 * float(e["mean_treat"]) / 30:.0f}%"></i><b>{e["mean_treat"]}</b></div><p>minutes on the second task, group means</p></div>'
        f'<p class="pg">p. {m["page"]}</p><p class="q">{marked(m["quote"], ["dropped by 11 min (0.75 SDs)"], 2)}, who took an average of <mark class="k2">27 min</mark> (P &lt; 0.001).</p>',
    ]
    chip = lambda k, val: f'<span class="kv"><small>{esc(k)}</small>{esc(val)}</span>'
    right = [
        "".join([chip("Design", word(v(study["research_design"]))), chip("Assignment", word(v(study["identification_strategy"]))),
                 chip("Preregistered", v(study["preregistered"])), chip("Incentivized", v(study["incentivized"])),
                 chip("Participants", f'{v(study["sample_size"])}, {word(v(arm_t["sample_expertise"]))}'),
                 chip("Task type", word(v(task["task_label"]))), chip("AI", f'{v(arm_t["ai_model"])}, {word(v(arm_t["ai_role"]))}'),
                 chip("AI use", word(v(arm_t["ai_use_required"]))), chip("Control", word(v(arm_c["control_type"])))])
        + '<p class="nt">The study, task and arm variables of the codebook, each with its quote; read three times, the majority counts.</p>',
        '<div class="formula">' + chip("Task", em["tasks"][0]["name"].lower()) + '<span class="op">×</span>'
        + chip("Arm", f'ChatGPT (n = {a_t["n"]})') + '<span class="op">vs</span>' + chip("Reference", f'Overleaf, a placebo tool (n = {a_c["n"]})')
        + '<span class="op">×</span>' + chip("Outcome", f'{o["measure"]}, {o["unit"]}, {word(o["direction"])}')
        + '<span class="op">×</span>' + chip("Subgroup", m["subgroup"]) + '</div>'
        + f'<p class="st">“{esc(m["statement"])}”</p>'
        + f'<p class="nt">One estimand per task × arm pair × outcome × subgroup × horizon: {len(em["estimands"])} in this paper '
          f'({len(em["tasks"])} task, {len(em["arms"])} arms, {len(em["outcomes"])} outcomes).</p>',
        f'<div class="nums"><div><p class="big">{e["mean_ref"]} <span>→</span> {e["mean_treat"]} <small>min</small></p><p class="lbl">control mean → ChatGPT mean</p></div>'
        f'<div><p class="big">{minus(e["effect_value"], 0)} <small>min</small></p><p class="lbl">effect; {minus(e_main["effect_value"], 2)} SD in the paper\'s main form, p {esc(e["p_reported"].replace("<", "< "))}</p></div></div>'
        f'<p class="meta">Source: Fig. {e["source"]["exhibit"].split()[-1]}, panel {e["source"]["panel"]}, p. {e["source"]["page"]}, and the text on p. {m["page"]} · '
        f'role: {e["role"]} · intention to treat</p>'
        f'<p class="nt">{len(rec["estimates"]["estimates"])} estimates in this paper, each with its table cell or figure, its role and its quote.</p>',
    ]
    rows = "".join(
        f'<div class="lft k{k}">{left[k]}</div><div class="arr"><svg width="56" height="24" viewBox="0 0 56 24"><line x1="2" y1="12" x2="42" y2="12" stroke="{STROKE}" stroke-width="3"/>'
        f'<path d="M 40 4 L 54 12 L 40 20 z" fill="{STROKE}"/></svg></div>'
        f'<div class="rgt k{k}"><h3><span class="badge">{k + 1}</span>{esc(name)}<span class="what">{esc(what)}</span></h3>{right[k]}</div>'
        for k, (name, what, _c, _t) in enumerate(KINDS))
    css = BASE_CSS + "".join(f".k{k} {{ --kc: {c}; --kt: {tn}; }} " for k, (_n, _w, c, tn) in enumerate(KINDS)) + f"""
.heads {{ position: absolute; left: {PAD}px; top: 172px; width: {W - 2 * PAD}px; display: grid; grid-template-columns: 690px 76px 1fr; }}
.heads p {{ margin: 0; font-size: 15px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: {MUTED}; }}
.heads p:last-child {{ grid-column: 3; }}
.grid {{ position: absolute; left: {PAD}px; top: 202px; width: {W - 2 * PAD}px; display: grid; grid-template-columns: 690px 76px minmax(0, 1fr);
  grid-template-rows: 228px 228px 262px; row-gap: 16px; }}
.grid > * {{ min-width: 0; min-height: 0; }}
.lft {{ border: 1.5px solid #dadce0; border-radius: 12px; padding: 12px 18px; background: #ffffff; font-family: Newsreader, Georgia, serif; }}
.lft .pg {{ margin: 0 0 3px; font: 600 13px Inter, sans-serif; letter-spacing: 0.06em; text-transform: uppercase; color: {MUTED}; }}
.lft .pg ~ .pg {{ margin-top: 8px; }}
.lft .q {{ margin: 0 0 5px; font-size: 19px; line-height: 1.36; }}
mark {{ background: var(--kt); color: {INK}; border-radius: 3px; padding: 0 2px; box-shadow: inset 0 -2px 0 var(--kc); }}
.bars {{ font-family: Inter, sans-serif; margin: 2px 0 0; }}
.bars div {{ display: grid; grid-template-columns: 86px 1fr 38px; align-items: center; gap: 10px; margin: 3px 0; font-size: 16px; }}
.bars i {{ display: block; height: 18px; background: var(--kt); border: 1.5px solid {STROKE}; border-radius: 0 4px 4px 0; }}
.bars div:nth-child(2) i {{ background: var(--kc); }}
.bars b {{ font-size: 17px; }} .bars p {{ margin: 0 0 0 96px; font-size: 13.5px; color: {MUTED}; }}
.arr {{ display: grid; place-items: center; }}
.rgt {{ border-radius: 12px; padding: 12px 20px; background: #ffffff; border: 1.5px solid {STROKE}; box-shadow: inset 8px 0 0 var(--kc); padding-left: 28px; }}
.rgt h3 {{ display: flex; align-items: baseline; gap: 12px; margin: 0 0 10px; font-size: 26px; font-weight: 700; }}
.rgt h3 .what {{ font-size: 18px; font-weight: 500; color: {MUTED}; }}
.badge {{ align-self: center; flex: none; width: 32px; height: 32px; border-radius: 50%; background: var(--kc); border: 1.5px solid {STROKE}; display: grid; place-items: center; font-size: 17px; }}
.kv {{ display: inline-flex; align-items: baseline; gap: 7px; margin: 0 8px 8px 0; padding: 4px 12px; border-radius: 9px; background: var(--kt); font-size: 18px; font-weight: 600; }}
.kv small {{ font-size: 13px; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; color: {MUTED}; }}
.formula {{ display: flex; flex-wrap: wrap; align-items: baseline; }} .formula .kv {{ margin-right: 6px; }}
.op {{ margin: 0 8px 0 2px; font-size: 20px; font-weight: 700; color: {MUTED}; }}
.st {{ margin: 0; font: italic 18px/1.35 Newsreader, Georgia, serif; }}
.nt {{ margin: 6px 0 0; font-size: 15.5px; line-height: 1.35; color: {MUTED}; }}
.nums {{ display: flex; gap: 48px; }}
.big {{ margin: 0; font: 500 50px/1 Newsreader, Georgia, serif; }} .big span {{ color: {MUTED}; }} .big small {{ font: 600 20px Inter, sans-serif; color: {MUTED}; }}
.lbl {{ margin: 6px 0 0; font-size: 16px; color: {MUTED}; }}
.meta {{ margin: 12px 0 0; font-size: 17px; }}
.ribbon {{ position: absolute; left: {PAD}px; bottom: 26px; width: {W - 2 * PAD}px; margin: 0; border-radius: 12px; background: #f1f3f4; padding: 12px 20px; font-size: 18px; line-height: 1.4; }}
"""
    title = "Extraction: from the paper to a record"
    sub = (f"Example: {EXAMPLE['cite']}. The model reads the full text page by page and writes three kinds of record, "
           f"every value with the passage it came from.")
    ribbon = (f"<b>Then code checks every record:</b> each quote is on its page, each number in its quote and its cell, intervals and p-values agree "
              f"with the effect, percent against proportion. <b>Across the {fmt(counts['papers'])} papers:</b> {fmt(counts['tasks'])} tasks, "
              f"{fmt(counts['arms'])} arms, {fmt(counts['estimands'])} estimands, {fmt(counts['estimates'])} estimates; "
              f"{counts['quotes_found_pct']}% of the {fmt(counts['quotes'])} quotes are found in the paper's text.")
    body = (f'<h1><span class="sw" style="background:{REVIEWS["t1"]["colour"]}"></span>{esc(title)}</h1><p class="sub">{esc(sub)}</p>'
            f'<div class="heads"><p>In the paper</p><p>In the record</p></div><div class="grid">{rows}</div><p class="ribbon">{ribbon}</p>')
    return "extraction", title, css, body


def page(title, css, body):
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{esc(title)}</title>\n{FONTS}\n'
            f'<style>{css}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n')


def main():
    render = "--no-render" not in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    slides = [flow("t1"), flow("t3"), search_terms(), screening_steps(), extraction()]
    for slug, title, css, body in slides:
        (OUT / f"{slug}.html").write_text(page(title, css, body), encoding="utf-8")
    if render:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            pg = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
            for slug, *_ in slides:
                pg.goto((OUT / f"{slug}.html").as_uri())
                pg.evaluate("() => document.fonts.ready")
                pg.wait_for_timeout(400)
                over = pg.evaluate("() => [...document.querySelectorAll('.grid, .foot, .step, .state, .q, .ans, .chk, .hr, .cell, .where, .rule, .cats, .lft, .rgt, .ribbon')].filter(e => e.scrollHeight > e.clientHeight + 1 || e.getBoundingClientRect().bottom > innerHeight).length")
                pg.screenshot(path=str(OUT / f"{slug}.png"))
                pg.pdf(path=str(OUT / f"{slug}.pdf"), width=f"{W}px", height=f"{H}px", print_background=True)
                print(f"{slug}: png, pdf" + (f"  !! {over} element(s) run over their space" if over else ""))
            browser.close()
    print(f"written to {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
