# Task complexity by pairwise comparison — the validation plan (noted 24 Nov 2026, to run later)

What exists: `scripts/extraction/pairwise.py` builds one card per task from the split record and the headline plan's
task evidence, has the model judge pairs of cards in both orders on the four rubric dimensions (K knowledge and
education, G goal and path, I interdependence, R resources and context; `labeling/complexity_rubric.md`), fits a
Bradley–Terry position per dimension, and draws 60 pairs for the coders; `dashboard/compare.html` collects their
judgments. Three human raters are available.

## 1. The cards must not carry the model's judgment

Today's cards (`cards()` / `card_text()`) print, under each dimension's title, the model's own descriptive field
(`knowledge_education`, `goal_path_specification`, `interdependence`, `resources_context`) with its quote. A rater who
reads "Knowledge and education: detailed product knowledge and problem solving …" is reading the model's reading of the
paper, so the human judgments are not independent of the model's. The user's decision (24 Nov 2026): **a separate
extraction pass writes the card** — the task's name, a description of what was done and by whom, and two or three
verbatim passages from the paper that a reader needs to judge the four dimensions — **with no dimension label, no
model description and no score on it.** The passages are quotes checked against the text layer (the `found` mechanism
of the headline plan's task evidence). The model's pairwise judge and the humans then read the same neutral card; the
descriptive K/G/I/R fields stay in the record for the dashboard, not on the card.

Build: a `card` pass in pairwise.py (`--cards --neutral` or a new `task_card.py`): input = the task's section of the
record (name, description, sample) and the paper's methods text; output = `{name, what_was_done, who_did_it,
passages: [{text, page}]}`, each passage located in the text layer, else dropped; the prompt names the four dimensions
only as "what a reader needs to judge how demanding the task is: the knowledge it takes, how defined the goal and the
way to it are, how the parts depend on each other, what resources and context it rests on", without asking for a
verdict. Cards are versioned like prompts; the coders' pairs refer to the card version they were judged on.

## 2. The rater loop (three raters)

- **Round 0 — 20 pairs × 4 dimensions, all three raters.** Measure rater–rater agreement first (Krippendorff's α with
  ties allowed; also pairwise κ). Where it is low on a dimension, the rubric wording or the card is the problem, not
  the prompt: fix those first. The model cannot be more reliable than the raters agree with each other, so this
  agreement is the ceiling the prompt is tuned towards.
- **Rounds 1–3 — 30 pairs each, three strata:** a third drawn at random (an unbiased estimate), a third where the
  model's Bradley–Terry gap is small, a third where its two orderings disagree or it said "same". Majority vote is the
  label; a brief adjudication of three-way splits.
- **Metrics:** model vs majority agreement per dimension against the ceiling, and Spearman's ρ between the model's
  positions and a Bradley–Terry fit on the human judgments, since the ranking is what enters the analysis.
- **Prompt edits** only against the previous round's disagreements, evaluated on the next round's fresh pairs, plus a
  **locked test set of about 40 pairs** judged early and never shown to whoever edits the prompt. Each prompt version
  is a record, as now (`labeling/prompts/`).
- **Stop** when model–majority agreement reaches the rater ceiling minus a few points on every dimension. Budget:
  4 rounds × 30 pairs × 4 dimensions ≈ 480 judgments per rater, two or three hours each; a few anchor pairs repeated
  across rounds catch rater drift.

## 3. From RLHF, and black-box prompt tuning

Pairwise preferences fitted with Bradley–Terry is the reward-model objective, so the method is already that. Keep:
active selection of uncertain pairs (but keep the random stratum), randomised order for the humans as for the model,
four to six adjudicated pairs with their reasons as examples in the prompt (the cheapest training). Black-box prompt
optimisers (DSPy's optimisers, OPRO, APE, TextGrad-style edits) would take agreement-to-majority as the metric; with
100–200 labelled pairs they overfit fast and their prompts are hard to defend in a methods section, so: two manual
rounds with the held-out discipline first, an optimiser only if stuck, and only against the locked test set.

## Order of work

1. The neutral card pass (§1): `scripts/extraction/task_card.py`, written 24 Nov 2026 (ten trial papers, then the
   paper set of the first human rounds: 30 release papers drawn with seed 20261124, `cards_neutral/draw_20261124.csv`;
   a paper whose text layer is not prose is skipped and flagged — it needs OCR first). Still to do: regenerate
   `cards.json` from the neutral cards; check a few cards by hand against the PDFs.
2. Re-run the model's judge on the neutral cards (`--judge`, ~$ as before) and `--fit`.
3. Round 0 with the three raters: built 24 Nov 2026 by `scripts/extraction/pairwise_round.py --round 0` — 48 neutral cards,
   20 pairs (`round0/pairs.json`), one self-contained page per coder (`round0/coder1.html` … `coder3.html`, opened from
   the file, A/B and order randomised per coder, answers exported as JSON); exports go to `round0/exports/`, then
   `--round 0 --collect` prints the agreement (Krippendorff's α per dimension); rubric fixes.
4. Rounds 1–3.
