# Caplin et al. (2024), The ABC's of Who Benefits from Working with AI: Ability, Beliefs, and Calibration

- **Authors:** Andrew Caplin, David J. Deming, Shangwen Li, Daniel J. Martin, Philip Marx, Ben Weidmann, Kadachi Jiada Ye
- **Year:** 2024
- **Venue / series:** NBER Working Paper No. 33021
- **Study type:** Lab-style randomized online experiment (Prolific panel), two sessions
- **Participants:** 732 (493 assigned to work with AI, 239 never-AI control)
- **Slug:** `caplin_who_benefits_2024`
- **Tasks extracted:** 1

> Page numbers throughout are **PDF-sequential** (page 1 = the NBER cover sheet).
> Source caveat: the PDF is 24 pages and ends with the reference list. The Appendix the paper
> repeatedly cites — screenshots of the decision screen with and without AI predictions, pilot
> details, summary statistics (Table 2), demographic controls (Table 3), the net-confidence
> split (Table 4), and robustness checks A.1–A.4 — is **not** in this file. No participant-facing
> instrument text therefore exists in the source; the verbatim quotes below are the paper's own
> Experimental Design sentences reporting what participants were shown and told.

---

## Task 1 — Probabilistic age classification of face photographs (over/under 21), with and without an AI confidence score

`task_id: caplin_who_benefits_2024__age_classification_probability`

### Verbatim instructions (as reported in the paper)

> "In each round of our experiment, participants were presented with an image of a human face and were asked to report the probability that the individual was over 21 years old at the time the image was taken. Participants were informed that all images were taken between 2010 and 2014, with half of the images depicting individuals who were under 21 years old and the other half depicting individuals over 21 at the time the image was taken." — p. 10

> "In half of the rounds, participants in the treatment group were also shown an “AI Assistant guess,” which was an AI prediction of whether the individual was over 21 (a percentage between 0 and 100). Participants were told that the AI Assistant guesses were more accurate than the average human, but worse than the most skilled human. See the Appendix for screenshots of choices with and without AI predictions." — p. 10

> "The rest of the experiment began with several pages of instructions, which provided an estimate of the session length (30-35 minutes), the possible bonus payments ($5 and $1), an explanation of the task they would complete in each round, the total number of rounds (160), and how the bonus payments would be awarded." — p. 11

> "Following Danz, Vesterlund and Wilson (2022), we provided few details about the scoring rule but indicated that the likelihood of receiving the bonus was maximized by truthful reporting of their belief in each round." — p. 11

> "In these rounds, participants were provided with a slider bar that ranged from 0 to 100 for reporting the probability that the person in the image was over 21 years old. To minimize anchoring effects, the slider bar did not have a starting location. Participants could click anywhere on the bar to select a probability and adjust it before clicking the submit button to record their choice and proceed to the next round. They could not go back to previous rounds once the submit button was pressed, and they were given a time limit of 60 seconds for each round." — p. 11

> "In addition to being told that the AI Assistant performs better than the average human but not as well as the best human, they were also told that the AI predictions were calibrated, and they were given the option to learn what it means for the AI to be calibrated." — p. 12

### What a participant actually did

A participant recruited on Prolific consented, passed a two-question unincentivized attention check (one attempt only), read several pages of instructions covering session length, the bonus scheme and the number of rounds, and completed four unincentivized practice rounds with no feedback. They then faced 160 incentivized rounds arranged in eight blocks of 20, with optional pauses between blocks. In each round a single photograph of a human face appeared and the participant moved an unanchored 0–100 slider to report the probability that the pictured person was over 21 years old when the photo was taken, then pressed submit. There was a 60-second per-round limit, no returning to earlier rounds, and no feedback at any point about correctness or the person's true age. Participants had been told that half the images showed people under 21 and half over 21, and that all photos were taken 2010–2014 (images came from IMDB-WIKI, restricted to ages 16–19 and 23–26; 20–22 excluded). Truthful reporting was incentivized by a binarized scoring rule applied to one randomly drawn round for a $5 bonus, described to participants only as a rule under which honest reporting maximized their chance of the bonus.

Control participants worked unaided for all 160 rounds. Treated participants were **not** told in advance that AI would appear; after block 1 they were told that an "AI Assistant guess" (a 0–100 percentage from the Caffe age-prediction model of Rothe, Timofte and Van Gool 2018) would be displayed alongside the image for the coming block, that the assistant was better than the average human but worse than the best human, and that its predictions were calibrated, with an optional explanation of calibration. The AI guess appeared in blocks 2, 3, 5 and 8 (80 of 160 rounds); the other four blocks were worked alone, which is how each person's unaided ability and confidence were measured.

After the 160 rounds all participants completed 14 Raven's Progressive Matrices items (one randomly selected item paid a $1 bonus) and a short survey on their experience and fatigue. These are covariate and debrief instruments, not the experimental task.

| Field | Value |
|---|---|
| **Who** | 732 adults from the Prolific online panel, U.S. residents aged 18+. No occupational, educational or expertise screen. $5 participation fee plus bonuses ($5 scoring-rule round, $1 Raven's round). |
| **n** | 732 (493 treated, 239 control) |
| **Time allotted** | 60 seconds per round (limit reached in 0.23% of subject-rounds, 275 of 117,120); instructions estimated 30–35 minutes; authors report ~25 minutes on average for the 160 rounds. |
| **Deliverable** | One submitted 0–100 slider probability per round that the person was over 21, for 160 rounds; afterwards 14 Raven's answers and survey responses. |
| **Graded how** | Automatically against objective ground truth — the recorded age label from IMDB-WIKI (16–19 = under 21, 23–26 = over 21; 20–22 excluded). A report counted correct if it fell on the correct side of 50% (0.5 credit at exactly 50%). Block accuracy defines "ability"; the gap between mean stated confidence, max{B, 1−B}, and mean correctness defines net confidence, and minus its absolute value defines "calibration". Payment via a binarized scoring rule on one random round. |
| **Setting** | Online panel (Prolific), remote, unsupervised |

### Results

| Outcome | Metric | Comparison | Effect | SE / CI | p | n | Headline | Source |
|---|---|---|---|---|---|---|---|---|
| Accuracy on treated-block images | pp of accuracy | AI-assisted vs never-AI control (Table 1 col. 1) | **+6.93 pp** (text: 6.9 pp, >10% over the 65.5% control mean) | 0.56 robust SE | n.r. | 732 | yes | p. 16 |
| Heterogeneity by baseline accuracy | pp per 1 SD of baseline accuracy | Accuracy × Treatment (col. 2; col. 3 = −2.16 (0.57); col. 4 = −1.83 (0.57)) | **−1.57** (text: 1.6 pp less benefit per SD) | 0.50 robust SE | <0.05 (col. 3 interactions) | 732 | yes | p. 16–17 |
| Heterogeneity by baseline calibration | pp per 1 SD of calibration | Calibration × Treatment (col. 3; col. 4 = 1.40 (0.54)) | **+1.35** (text: 1.4 pp, ~20% of the 6.9 pp total effect) | 0.54 robust SE | <0.05 | 732 | yes | p. 16–17 |
| Calibration level term | pp per 1 SD | Table 1 col. 3 (col. 4 = 0.11 (0.43)) | 0.19 | 0.44 | "economically and statistically insignificant" | 732 | no | p. 16, 18 |
| Baseline accuracy level term | pp per 1 SD | Table 1 cols. 2/3/4 | 4.05 / 3.96 / 3.60 | (0.38)/(0.45)/(0.45) | n.r. | 732 | no | p. 16 |
| Heterogeneity by IQ (14-item Raven's) | pp per 1 SD of IQ | IQ × Treatment, col. 4 (IQ level = 1.17 (0.43)) | −1.01 | 0.51 | n.r. | 732 | no | p. 16 |
| Joint ability × calibration split | pp of accuracy | Low ability + high calibration vs high accuracy + miscalibrated (projections from col. 3, Figure 2) | **~10 pp** for low-ability, well-calibrated; smallest for high-accuracy, miscalibrated | 95% CIs in Figure 2, not given numerically | n.r. | 732 | yes | p. 18 |
| Performance inequality, actual calibration | IQR of predicted accuracy | With AI vs without AI | **IQR 5.84 → 3.86, a 34% reduction** | — | — | 732 | yes | p. 20 |
| Counterfactual inequality, perfect calibration | IQR; % reduction vs baseline | Simulated perfect calibration, with vs without AI | **IQR 5.80 without AI, 2.30 with AI = 61% reduction**; +27 pp beyond the 34 pp from AI alone | — | — | 732 | yes | p. 20 |
| AI's standing and human overconfidence | percentiles / % of subjects / pp | AI vs unaided human distribution; treated subjects vs wholesale AI-following | AI in the **top 6%** of unaided humans; **68%** of treated subjects still did worse than following the AI wholesale; **79.5%** over-confident, confidence exceeding accuracy by **10.6 pp** on average | — | — | 732 | no | p. 15 |
| Copying the AI exactly | % of rounds matching AI within 1 pp | With AI vs without | 6% vs 2% | — | — | n.r. | no | p. 15 (fn. 8) |
| Miscalibration penalty by AI correctness | net-confidence spec. split by AI correctness (Appendix Table 4, absent from this PDF) | Less- vs more-confident participants | Less confident more disadvantaged where the AI is ex post incorrect; more confident more disadvantaged where the AI is ex post correct | — | — | 732 | no | p. 18 |

Supporting verbatim quotes:

> "AI improves participants’ ability to accurately identify an image by 6.9 percentage points, an increase of more than 10 percent relative to the control mean of 65.5 percent." — p. 16

> "Consistent with past work, we find that AI improves accuracy more for participants with low baseline skill – a one standard deviation increase in accuracy decreases the impact of AI assistance by 1.6 percentage points." — p. 17

> "A one standard deviation increase in calibration increase the impact of AI assistance by 1.4 percentage points, or about 20 percent of the total treatment effect of 6.9 percentage points. Both interaction terms are statistically significant at the less than five percent level." — p. 17

> "Participants with low ability but accurate beliefs benefit the most – nearly 10 percentage points – from AI assistance. By contrast, participants with high accuracy but miscalibrated beliefs benefit the least." — p. 18

> "We estimate an IQR of 5.84 when participants work without AI, compared to an IQR of 3.86 with AI, representing a 34% reduction in performance inequality from AI assistance." — p. 20

> "We estimate an IQR of 5.80 without AI. Thus, relative to the first scenario, improving calibration has no impact on accuracy when there is no AI assistance. However, with AI assistance, perfect calibration reduces the IQR to 2.30, which represents a 61% reduction in performance inequality relative to baseline (Scenario 1)." — p. 20

> "First, the AI has ability in the top 6% of human performers working alone, and working with the AI significantly improves average human performance in our task. However, there remains dispersion in human performance when working with AI, with 68% of treated subjects still performing worse than if they had followed the AI recommendations wholesale. Finally, there is sizeable dispersion in humans’ net confidence when working alone, with 79.5% of humans over-confident in their own ability, and with individual confidence exceeding accuracy by 10.6 percentage points on average." — p. 15

> "Subjects repeat the AI recommendation exactly (i.e., within a percentage point) 6% of the time with AI and 2% of the time without AI." — p. 15

> Table 1 cells, p. 16: "Treatment 6.93 6.27 6.16 6.27 (0.56) (0.47) (0.47) (0.47)"; "Accuracy × Treatment -1.57 -2.16 -1.83 (0.50) (0.57) (0.57)"; "Calibration × Treatment 1.35 1.40 (0.54) (0.54)"; "IQ × Treatment -1.01 (0.51)"; "Constant 65.46 65.96 65.99 65.88"; "Observations 732 732 732 732".

### Knowledge and education demanded

The work is visual judgment of a stranger's age from a single photograph, converted into a probability. The domain is everyday perception rather than any occupational or academic field: participants were general Prolific panel members, U.S. residents aged 18+, recruited with no schooling, occupational or expertise screen, and the authors selected the task on the grounds that it originates from a real-world setting (guessing whether someone is under or over 21, as in liquor sales) and that people judge ages in daily life. Scaffolding supplied before the incentivized rounds: several pages of written instructions describing the round structure and payment; the base-rate fact that exactly half the 160 images were of people under 21 and half over 21 and that all photos date from 2010–2014; four unincentivized practice rounds with no feedback on correctness; a two-question attention check; and, for the treated group from block 2 onward, a statement that the AI Assistant was better than the average human but not as good as the best human, that its predictions were calibrated, and an optional on-demand explanation of what calibration means. What a participant still had to bring after that scaffolding: the perceptual judgment itself, and the numeracy to express a degree of belief as a number between 0 and 100 on a slider, since the incentive scheme rewarded honest graded probabilities rather than a yes/no call. No training in probability, no worked examples of correct answers, and no detail on the binarized scoring rule were given — participants were told only that honest reporting maximized their chance of the bonus.

### Goal and path specification

The objective was stated exactly and identically in every round: report the probability that the pictured person was over 21 years old when the photo was taken. There is one objectively correct side per image, fixed by the photographed person's recorded age (only 16–19-year-olds and 23–26-year-olds were used; borderline 20–22 cases were deliberately excluded), so there is a defined right answer, though the response is a graded 0–100 probability rather than a binary choice. There is no route to discover and no method to select: no search, no intermediate steps, no plan spanning rounds. The done-state is unambiguous and externally imposed — a submitted slider value per round, 160 rounds, a 60-second cap per round, and no ability to return to a previous round. The only latitude a participant has is how far from 50 to place the slider and, in treated rounds, how much weight to give the AI Assistant's percentage relative to their own impression; the framing given to them (better than the average human, worse than the best) leaves both wholesale deference and outright dismissal available, and both are potentially costly. A participant cannot commit to a wrong route that spoils the whole session: each round is scored on its own, one round is drawn at random for payment, and an error on one image does not propagate to any other.

### Interdependence and internal structure

The work is one homogeneous unit repeated 160 times: look at a face, move a slider, submit. There are no parts of different kinds, no components that must be assembled, and no ordering constraints beyond the block structure imposed by the experimenters (eight blocks of 20, with optional pauses between blocks to limit fatigue; for the treated group the AI appeared in blocks 2, 3, 5 and 8 only). Feedback while working is essentially absent by design: no feedback about choices or true ages during the four practice rounds, none during the 160 incentivized rounds, and results pages only at the very end of the session. There is no counterpart, no collaborator, no test to rerun, and no visible intermediate output that would reveal whether a judgment was right. An early mistake therefore never surfaces during the work — someone systematically misreading apparent age, or systematically overstating their confidence, gets no signal to correct against and repeats the error across rounds. The only new information arriving mid-session is the AI Assistant's percentage in treated rounds, and that is an input to the judgment rather than a correction of it: it is shown before the participant answers and is never confirmed or disconfirmed afterwards. Each round is scored independently, and the analysis aggregates within-person accuracy and confidence across blocks.

### Resources and context

Almost nothing beyond the screen in front of the participant. Everything needed was handed to them: the photograph, the fixed 50/50 base rate, the 2010–2014 date range, the instructions, the practice rounds, and the 0–100 slider. There were no documents to search, no data sources, no codebase, no specialist software, no reference materials, and no firm-specific or study-specific background knowledge that had to be acquired elsewhere; the study ran remotely on Prolific, so nothing about a particular workplace or client mattered. Participants brought only their own everyday familiarity with how faces of teenagers and young adults look, and their own sense of how reliable that judgment is — the latter being precisely what the study measures as calibration. Internet access was not part of the design and could not help: the photographs are unlabeled crops from the IMDB-WIKI dataset, and each round was capped at 60 seconds, a limit the authors chose partly so participants would not set the study aside for other tasks. The AI Assistant's confidence score is the experimental treatment and is not counted here as a resource. Two ancillary instruments followed the main task and required nothing external either: 14 Raven's Progressive Matrices items (abstract pattern completion, $1 bonus on one randomly drawn item) used to build the IQ covariate, and a short self-report survey on experience and fatigue.

### Extraction confidence and notes

**Confidence: high.**

The PDF in this workspace is the 24-page NBER working paper and ends with the reference list; the Appendix it repeatedly points to (screenshots of the decision screen with and without AI predictions, pilot details, summary-statistics Table 2, demographic-controls Table 3, net-confidence Table 4, and the ORIV and alternative-measure robustness checks in A.1–A.4) is not included. No participant-facing instrument text therefore exists in the source: the verbatim instruction quotes are the paper's own Experimental Design sentences reporting what participants were shown and told, not screen text copied from the instrument. Figures 1, 2 and 3 are raster images with no text layer, so the Figure 2 subgroup effects are recorded only as the text's characterization ("nearly 10 percentage points") and the Figure 3 IQR values come from the body text on p. 20. Quotes were copied from the PDF text layer with encoding artifacts repaired to the characters they clearly stand for (fi/ff ligatures rendered as garbage; the multiplication sign in Table 1); no wording was changed.

Only one task record is emitted. The 14 Raven's Progressive Matrices items and the closing feedback survey are administered to everyone after the main task, carry no treatment and no reported outcome of their own (Raven's enters only as the IQ covariate in Table 1 column 4), so they are documented inside this record rather than split off.

Design note for reading the results: AI assistance was randomized between participants (493 treated, 239 control) but delivered within-participant in blocks 2, 3, 5 and 8, with untreated blocks used to estimate each person's baseline ability and calibration; skill measures are standardized within session. 275 of 117,120 subject-rounds hit the 60-second limit and were dropped, leaving 116,845 responses. Preregistration: https://aspredicted.org/pm63-gvdv.pdf (p. 1, 3).
