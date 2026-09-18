# Task Classification Rubric

This is the single source of truth for how task complexity is scored in this
project. It is read by:
- Humans (this file)
- The `/task-classification` Claude skill (`.claude/commands/task-classification.md`, which points here)
- `scripts/task_classification.py` (loads this file's text directly into the Gemini prompt)

If the rubric needs to change, edit **only this file** — both the skill and the script pick it up automatically.

Each task is classified on four binary (Yes/No) dimensions, scored from the
evidence in the task extraction — never from the paper's own framing of the
task. A task is **Complex** if it scores **Yes on at least three of the four**
dimensions; otherwise it is **Simple**.

---

### Dimension 1: Knowledge and Education
**Yes** — the task requires second-year undergraduate knowledge or above. That is at least some degree of specialization within knowledge domain.
**No** — high-school or first-year undergraduate knowledge suffices, including basic undergraduate concepts.

Score from the **Knowledge & education** field of the extraction. If scaffolding substantially lowered the bar (e.g. worked examples, cheat-sheets, procedure-recall tools), score based on what participants actually had to bring *after* the scaffolding.

**Programming note:** it is the *depth* of programming knowledge that matters, not the language name. Intro courses teach Python, Java, or C — but professional uses often require more than basics to use these languages effectively. Do not score Python (or any language) as first-year simply because it appears in introductory curricula.

### Dimension 2: Goal Definition and Path Specification
The question is **how easily a solver can infer how to proceed** — not whether the instruction spelled out the steps, and not whether the outcome is measurable.

**Yes** — the path to completion is hard to infer: it is not obvious how to proceed from the stated objective, OR there are many valid approaches / no single right answer, so it is easy to get lost or commit to a wrong route. Importantly, in getting lost there should be a mistake that makes the task fail. This includes tasks whose end-state and metric are perfectly clear but whose route is undiscovered and tasks where it is hard to identify what the objective even is. For example "improve firm profit," "get rich," "win the game", are all tasks whose route is hard to discover and the wrong path would cause a failure (e.g. company default or losing the game).

**No** — how to proceed is easy to infer, even if the instruction does not spell it out: a determinate done-state with an obvious or readily-found route and little risk of getting lost (a defined deliverable against a key or rubric, a specific problem with a specified target).

Score from the **Goal & path specification** field. Subjective or holistic grading is *evidence* of openness but is not sufficient on its own — a concrete problem whose route is easy to infer, rated holistically (e.g. "resolve this customer's issue," scored by CSAT), is still **No**. A clean outcome metric (e.g. correct/incorrect) does not make a task closed if the route to it is hard to infer.

### Dimension 3: Task Interdependence
**Yes** — the task combines genuinely *different* kinds of subtask, AND an error in an early or upstream component is *hard to catch as the work proceeds* and *likely to propagate or be costly to fix* — often forcing a partial restart rather than a local patch. The heart of the dimension is that mistakes are hard to detect mid-task and expensive to unwind, not that recovery is strictly impossible.

**No** — the work is either (a) a stream of independent or repeated homogeneous units (one chat after another, paragraph after paragraph), where an error stays local; or (b) coupled but where errors are *easy to catch and cheap to fix as you go* — a counterpart redirects you, you rerun a test, you see intermediate output and revise before completion.

Score from the **Interdependence** field. Three rules:
- **Trivial decomposition is not interdependence.** "You must do A before B" holds almost everywhere and is not the target. Score Yes only when the parts are of *different nature* and an early error is genuinely hard to spot and costly to undo.
- **Easy, timely correction defeats coupling.** Fast, reliable feedback — a counterpart who corrects you, a test you can rerun, visible intermediate results — makes errors cheap to catch and fix; score No. Slow, noisy, or confounded feedback (a market signal weeks later) does not count.
- **Programming tasks: distinguish compile-time from deployment feedback.** Compilers, test suites, and error logs catch syntax and unit-level errors quickly — but for multi-day or multi-week projects, the relevant feedback is at integration or deployment, which is slow and noisy. Particularly when one likely needs feedback from outside world/deployment. A 1-hour task with a rerunnable test suite scores No; an ongoing project where errors surface at launch or in downstream systems scores Yes.
- **Do not score from the grading structure.** A conjunctive grade ("pass all 12") or a single holistic score is a measurement property, not task structure; ignore it.

### Dimension 4: Resources and Context
**Yes** — the task requires substantial resources beyond what is handed to the participant: extensive materials to search or synthesise across a large context (e.g. a corpus of documents, multiple studies to browse, a large codebase, browsing the internet for at least an hour), specialist data sources or tools, or substantial context-specific knowledge — whether firm-specific (e.g. tacit knowledge), study-specific, procedural, or otherwise — that the participant must bring or that would need to be supplied to a model.
**No** — the task is self-contained: a few materials sitting directly in front of the participant suffice, and it draws only on general knowledge or basic everyday tacit knowledge.

Score from the **Resources & context** field. Do **not** count the AI tool being studied as a resource — it is the treatment.
