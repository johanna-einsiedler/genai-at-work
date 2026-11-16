#!/usr/bin/env python3
"""The coders' guide to the staged extraction in Metalens, as a PDF with screenshots.

    python3 scripts/extraction/coder_guide.py --url http://127.0.0.1:8775 --doc <document id> [--out labeling/coder_guide.pdf]

Opens the given paper (one coded through the six stages, so the pictures show a real record),
fills in a few cells where they are empty, photographs every stage and the panes, writes the
guide as HTML next to the pictures in a working folder and prints it to the PDF with the same
headless browser. Needs the system python with playwright installed.
"""
import argparse
import html
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def shoot(url, doc, session, out_dir):
    from playwright.sync_api import sync_playwright
    shots = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1440, "height": 920}, device_scale_factor=2)
        ctx.add_init_script(f"localStorage.setItem('paperlens_sid', {session!r}); localStorage.setItem('metalens_stage_pdf', 'open');")
        page = ctx.new_page()
        page.on("dialog", lambda d: d.accept("1"))

        def open_stage(name):
            page.goto(f"{url}/workspace?doc={doc}"); page.wait_for_selector(".stg-bar", timeout=30000); page.wait_for_timeout(700)
            tabs = page.locator(".stg-tab"); labels = tabs.all_inner_texts()
            tabs.nth(next(i for i, l in enumerate(labels) if name.lower() in l.lower())).click(); page.wait_for_timeout(900)

        def fill(selector, text):
            cell = page.locator(selector).first
            if cell.count() and cell.inner_text().strip() == "":
                cell.click(); cell.fill(text); page.keyboard.press("Tab"); page.wait_for_timeout(700)

        def shot(name, locator=None, clip=None, max_h=None):
            path = str(out_dir / f"{name}.jpg")                       # JPEG keeps the guide small enough to mail
            kw = {"path": path, "type": "jpeg", "quality": 88}
            if locator is not None and max_h:                        # a tall block: its top, as far as the window shows
                locator.scroll_into_view_if_needed(); page.wait_for_timeout(200)
                bb = locator.bounding_box()
                vh = page.viewport_size["height"]
                clip = {"x": bb["x"], "y": max(0, bb["y"]), "width": bb["width"], "height": min(max_h, bb["height"], vh - max(0, bb["y"]))}
                locator = None
            if locator is not None:
                locator.screenshot(**kw)
            elif clip:
                page.screenshot(clip=clip, **kw)
            else:
                page.screenshot(**kw)
            shots[name] = path

        # a few cells filled so the pictures read as a real record
        open_stage("Define")
        card = page.locator(".stg-cells .stg-entry").first
        if card.count():
            fill('.stg-cells .stg-entry .rv-decl[data-field="task_name"] .rv-editable', "Occupation-specific writing tasks")
            fill('.stg-cells .stg-entry .rv-decl[data-field="arms"] .rv-childrow [data-path$="[1].arm_label"]', "ChatGPT")
            fill('.stg-cells .stg-entry .rv-decl[data-field="arms"] .rv-childrow [data-path$="[0].arm_description"]', "told to register for the LaTeX editor Overleaf")
            fill('.stg-cells .stg-entry .rv-decl[data-field="arms"] .rv-childrow [data-path$="[1].arm_description"]', "told to register for ChatGPT and allowed to use it on the second task")
            fill('.stg-cells .stg-entry .rv-decl[data-field="arms"] .rv-childrow [data-path$="[1].ai_model"]', "ChatGPT (GPT-3.5)")
            fill('.stg-cells .stg-entry .rv-decl[data-field="outcomes"] .rv-childrow [data-path$="[0].outcome_name"]', "Time taken")
            fill('.stg-cells .stg-entry .rv-decl[data-field="outcomes"] .rv-childrow [data-path$="[0].how_measured"]', "self-reported minutes on the second task")
            fill('.stg-cells .stg-entry .rv-decl[data-field="outcomes"] .rv-childrow [data-path$="[0].outcome_unit"]', "minutes")
        open_stage("Study design")
        shot("overview")
        shot("stage_bar", page.locator(".stg-bar"))
        shot("right_column", page.locator("#pagespane"))
        shot("foot", page.locator(".stg-foot"))
        shot("design_fields", page.locator(".stg-cells"))
        open_stage("Define")
        shot("define")
        card = page.locator(".stg-cells .stg-entry").first
        if card.count():
            shot("define_card", card)
        open_stage("Label")
        shot("label")
        card = page.locator(".stg-cells .stg-entry").first
        if card.count():
            shot("label_card", card)
        open_stage("Match")
        shot("match")
        page.evaluate("() => { const w = document.querySelector('.stg-cells .rv-decl[data-field=\"model_estimands\"] .rv-tablewrap'); if (w) w.scrollLeft = w.scrollWidth; }")
        page.wait_for_timeout(300)                                     # the matching columns sit at the table's right end
        shot("match_table", page.locator(".stg-cells"), max_h=720)
        open_stage("Verify")
        shot("verify")
        shot("verify_table", page.locator('.stg-cells .rv-decl[data-field="model_estimates"]'), max_h=620)
        open_stage("Summary")
        shot("check")
        b.close()
    return shots


def guide_html(shots):
    img = lambda name, cap, wide=False: (f'<figure{" class=wide" if wide else ""}><img src="{html.escape(Path(shots[name]).name)}"/><figcaption>{html.escape(cap)}</figcaption></figure>'
                                         if name in shots else "")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"/>
<title>Coding a paper in Metalens</title>
<style>
  @page {{ size: A4; margin: 18mm 16mm; }}
  body {{ font: 11pt/1.45 -apple-system, "Helvetica Neue", Arial, sans-serif; color: #1b1f24; max-width: 100%; }}
  h1 {{ font-size: 22pt; margin: 0 0 4pt; }} h2 {{ font-size: 15pt; margin: 18pt 0 6pt; border-bottom: 1px solid #c9ced6; padding-bottom: 3pt; page-break-after: avoid; }}
  h3 {{ font-size: 12pt; margin: 12pt 0 4pt; page-break-after: avoid; }}
  p {{ margin: 0 0 7pt; }} ul, ol {{ margin: 0 0 7pt 18pt; padding: 0; }} li {{ margin: 0 0 3pt; }}
  .lead {{ color: #4b5563; margin-bottom: 12pt; }}
  figure {{ margin: 8pt 0 12pt; page-break-inside: avoid; text-align: center; }}
  figure img {{ max-width: 100%; max-height: 150mm; width: auto; border: 1px solid #c9ced6; border-radius: 4px; }}
  figure.wide img {{ width: 100%; }}
  figcaption {{ font-size: 9.5pt; color: #4b5563; margin-top: 3pt; }}
  .rule {{ background: #f3f5f8; border-left: 3px solid #5b6b86; padding: 6pt 9pt; margin: 6pt 0 9pt; }}
  kbd {{ font: 9.5pt ui-monospace, Menlo, monospace; background: #eef0f3; border: 1px solid #c9ced6; border-radius: 3px; padding: 0 3pt; }}
  code {{ font: 9.5pt ui-monospace, Menlo, monospace; }}
  table.check {{ border-collapse: collapse; width: 100%; font-size: 10pt; }} table.check td, table.check th {{ border: 1px solid #c9ced6; padding: 3pt 6pt; vertical-align: top; text-align: left; }}
  .pb {{ page-break-before: auto; }}
</style></head><body>
<h1>Coding a paper in Metalens</h1>
<p class="lead">The data extraction of the review of generative AI at work, trial version (preset v14, October 2026). One paper takes about an hour the first time and less afterwards.</p>

<h2>What you are doing</h2>
<p>For each paper you build its record in the order a paper is read:</p>
<ol>
  <li>the study as a whole,</li>
  <li>the units it reports on (tasks, arms, outcomes),</li>
  <li>the labels of those units,</li>
  <li>the numbers.</li>
</ol>
<p>The model has read the paper already. Its reading is shown as evidence from the start, but what it concluded about the units and the numbers is shown only from stage D on, after you have made your own list. That is on purpose: the comparison between your list and the model's is how we measure what the model misses or invents.</p>

<h2>The screen</h2>
{img("overview", "The workspace: the paper strip at the far left, the fields of the current stage in the left panel, the evidence of the stage in the upper right pane and the PDF below it.", True)}
<ul>
  <li><b>The paper strip</b> at the left edge lists the papers of your dataset as PDF icons; hover for the file name, click to open one. The number in the corner is the count of tasks you have created.</li>
  <li><b>The left panel</b> holds what you fill in. Its stage bar names the six stages, A to F; the active stage is marked. The bar's <b>✓ done with this paper</b> is pressed once at the end.</li>
  <li><b>The evidence pane</b> (upper right) lists, for the current stage, the sentences and tables the model found relevant to it, each with its page tag. Click an item to show it in the PDF; <kbd>→</kbd> and <kbd>←</kbd> walk through the items; "other evidence" folds the rest of the paper's items. Your own marks are listed under the items.</li>
  <li><b>The PDF pane</b> (lower right) follows the current item. Its control shows "item k of n", the <b>✎ mark</b> button (or <kbd>h</kbd>) turns marking mode on, and <b>▸</b> folds the pane to a strip when you want more room. The splitter between the columns and the bar between the panes can be dragged; zoom with the − and + buttons.</li>
  <li><b>The foot</b> of the left panel moves to the next stage (<kbd>]</kbd> and <kbd>[</kbd> do the same).</li>
</ul>
{img("right_column", "The right column: the stage's evidence over the PDF, the current item highlighted in both.")}

<h2 class="pb">A · Study design</h2>
{img("design_fields", "Stage A: the study-level fields, coded once per paper.")}
<p>Code the paper as a whole from the evidence of this stage:</p>
<ul>
  <li>its scale;</li>
  <li>the research design: the setting and the identification design in one field (lab, online or field RCT, pre/post with one group, staggered rollout, natural experiment, regression discontinuity, instrumental variable, observational comparison, descriptive);</li>
  <li>whether the same people worked with and without the AI or different people did;</li>
  <li>the unit the estimates are computed on;</li>
  <li>the data sources;</li>
  <li>when the data begin and end: the year always, the month when the paper gives it;</li>
  <li>the number of human subjects in the analytic sample;</li>
  <li>whether the study was preregistered, and whether pay or grades depended on performance;</li>
  <li>from the title page, whether an author is affiliated with, or the study funded by, the provider of the AI;</li>
  <li>the focus topics and the perspective the findings take.</li>
</ul>
<p>A paper whose tasks differ in design takes the design of its main comparison here; note the others in the task notes later.</p>

<h2>B · Define the units</h2>
<div class="rule">The unit of analysis is a combination of (1) a task (participants had to write an essay, say), (2) an arm or sample (the control group, the treatment group, possibly further treatment groups or different samples) and (3) an outcome (the time taken to complete the task, say). In this stage you list the tasks, the arms and the outcomes the paper reports; the units follow from them.</div>
{img("define", "Stage B: the task card with its arms and its outcomes, names only. The evidence pane lists the sentences that establish them.", True)}
<p>Name what the paper did, from the evidence, and nothing more yet. Press <b>＋ add Task</b> once per task; its id is allotted (T1, T2 …). Give the task a short, descriptive name from the paper's own account.</p>
<div class="rule">A task is one distinct piece of work done by one distinct sample. The same work given to two samples is two tasks; two kinds of work given to one sample are two tasks; one piece of work scored on several measures is one task. A pre-treatment round, a later round of the same work or a follow-up survey is an occasion of the same task, never a task of its own.</div>
{img("define_card", "A task card in stage B: the arms (the first one starts as the control and reference arm) and the outcomes under it.")}
<p><b>Arms.</b> Press <b>＋</b> under Arms once per condition. The first arm is created as the control and marked as the reference arm, the arm the others are compared with; then add one arm per AI condition, in the paper's order (ids C, T1, T2 …). For each arm give its label, what it got, and the AI model and the role the AI took in the work. When a task has several reference arms, a treatment arm picks the one it is compared with in <b>Compared with</b>; otherwise leave that blank.</p>
<p><b>Outcomes.</b> Press <b>＋</b> under Outcomes once per measure the paper reports for this task with a contrast between arms: work performance, time, quality, behaviour, use of the tool, self-reports, learning, labour-market outcomes, every one. Name it as the paper names it, say how it was measured (who or what produced the number and against what standard), its unit, which side is better, and its classes. Ids are allotted (O1, O2 …).</p>

<h2 class="pb">C · Label the units</h2>
{img("label", "Stage C: the same task card, now with the classifications of the task and of each arm.", True)}
<p>Classify the task: its category (what the output is judged on, not the domain), the occupation the work belongs to, its structure and embodiment, and the four complexity scores from the rubric. Score the complexity from the paper, and while you do, mark the sentences each score rests on: press <b>✎ mark</b> (or <kbd>h</kbd>) and click a sentence in the PDF; it is painted and listed under "Your marks"; a second click removes it.</p>
<p>For each arm: the control type on the reference arm (what the reference arm is: a concurrent no-AI group, the same people before access, a placebo tool, another AI, an expert benchmark …), who the arm's people are, their population type, expertise and representativeness, their countries and how many did the task in this arm; whether the AI was agentic and how AI enters the study for the arm.</p>
{img("label_card", "The arms in stage C, with the sample fields and the copy buttons.")}
<div class="rule">In a randomized split the sample fields are the same for every arm: fill them on the reference arm and press <b>same as C</b> on the others. In a comparison across populations (unassisted experts against assisted novices, adopters against non-adopters, two firms) each arm describes its own. When the paper's tasks share their arms, <b>copy arms from task …</b> carries them over.</div>

<h2 class="pb">D · Match</h2>
{img("match", "Stage D: your units listed over the model's estimands; each row is matched to your task, arm and outcome.", True)}
<p>Here you see for the first time what the model made of the paper: its list of what the paper estimates, one row per task, arm against reference arm, outcome, subgroup and horizon. The sentence each row rests on is behind the row's page tag; click the row to see it in the PDF. Your own units are listed above the table.</p>
<p>For each row pick, from the selects, the task, the arm and the outcome of yours it belongs to, and set <b>Match</b>:</p>
<ul>
  <li><b>matched</b> — it is one of your units (the usual case).</li>
  <li><b>model only, keep</b> — the model found a unit you missed and the paper does report it. Go back to stage B, add the unit, come back and match the row to it.</li>
  <li><b>model only, drop</b> — the paper does not estimate this; the model invented or misread it. Say why in the note.</li>
  <li><b>unsure</b> — with a note.</li>
</ul>
{img("match_table", "The matching table: the selects are fed by your own units; under the table, the units none of the model's rows points to.")}
<p>Under the table, "Not matched by the model" lists the units of yours no row points to. Those are the model's misses; nothing to do here, the numbers for them are added by hand in stage E.</p>

<h2 class="pb">E · Verify the estimates</h2>
{img("verify", "Stage E: the model's estimates grouped under their estimand and your matched unit, each with the cell it was read from.", True)}
<p>The model's estimates come grouped under their estimand, each group headed by the unit of yours it was matched to in stage D. Each estimate carries the exhibit, panel, column and row it was read from and its numbers as printed; a reference-arm row carries the reference arm's printed statistics, a treatment row the effect against the reference arm. Click a row to see its cell in the PDF.</p>
{img("verify_table", "An estimate group: ＋ row accepts an estimate into your task; the verdict column takes wrong, duplicate, not an estimate or unsure.")}
<ol>
  <li>Check the numbers against the highlighted cell.</li>
  <li>If they are right and the row belongs where it is matched, press <b>＋ row</b>: the estimate becomes a result row under your task, with your outcome's id and the estimate's id on it, and the row is marked accepted (✓ row). The measure and its classes are left empty on the row on purpose: your outcome carries them.</li>
  <li>Otherwise set the verdict: <b>wrong</b> (a number or its placing is wrong: say what in the note), <b>duplicate</b> (the same estimate as another row), <b>not an estimate</b> (not an estimate of a with-versus-without-AI contrast), or <b>unsure</b> with a note.</li>
  <li>Then add by hand, under the task, any estimate the paper reports and the model missed: press <b>＋ Result</b> and fill the row, numbers exactly as printed, the source named ("Table 2, column 3").</li>
</ol>
<div class="rule">Numbers are copied as printed, never rescaled, rounded or converted. A percentage stays a percentage. When the paper prints only an inequality or stars for a p-value, the number stays empty and the printed form goes in "p printed". The specification the results section leads with is the main one (is_main); robustness checks and other specifications are rows of their own.</div>

<h2>F · Summary and check</h2>
{img("check", "Stage F: the model's summary (empty in this trial), the study notes, and done.", True)}
<p>Write in the study notes what a later reader must know about the paper as a whole, then press <b>✓ done with this paper</b>. You can reopen a paper at any time; nothing is locked.</p>

<h2>Checklist before "done"</h2>
<table class="check">
<tr><th>Stage</th><th>Done when</th></tr>
<tr><td>A</td><td>Every study field has a value, or is empty because the paper does not say.</td></tr>
<tr><td>B</td><td>Every task the paper reports exists, with its reference arm and every AI arm, and every outcome measured with a contrast.</td></tr>
<tr><td>C</td><td>The task's labels and complexity scores are set and the sentences marked; every arm has its control type (reference arm) or its sample fields.</td></tr>
<tr><td>D</td><td>Every model row has a match verdict; matched rows name your task, arm and outcome.</td></tr>
<tr><td>E</td><td>Every estimate is accepted or has a verdict with a note; every estimate the model missed is a row under the task.</td></tr>
<tr><td>F</td><td>Study notes written; "done with this paper" pressed.</td></tr>
</table>
<p>When something does not fit the rules, choose unsure or "Other…", write a note, and carry on. We read every note.</p>
<p>After you export, a script checks your record (a reference arm per task, its control type, the match of every model row, a verdict on every estimate, the numbers of added rows on their page) and sends back a short fix list per paper; the paper counts as done when the list is empty.</p>
</body></html>"""


def render_pdf(html_path, pdf_path):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); page = b.new_page()
        page.goto(html_path.resolve().as_uri()); page.wait_for_timeout(800)
        page.pdf(path=str(pdf_path), format="A4", print_background=True, margin={"top": "16mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
        b.close()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", default="http://127.0.0.1:8775")
    ap.add_argument("--doc", required=True)
    ap.add_argument("--session", default="check")
    ap.add_argument("--out", default=str(ROOT / "labeling" / "coder_guide.pdf"))
    ap.add_argument("--work", default=None, help="the folder for the pictures and the HTML (a temporary one by default)")
    a = ap.parse_args()
    work = Path(a.work) if a.work else Path(tempfile.mkdtemp(prefix="coder_guide_"))
    work.mkdir(parents=True, exist_ok=True)
    shots = shoot(a.url, a.doc, a.session, work)
    html_path = work / "coder_guide.html"
    html_path.write_text(guide_html(shots), encoding="utf-8")
    render_pdf(html_path, Path(a.out))
    print(f"{len(shots)} pictures, guide -> {a.out} (source in {work})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
