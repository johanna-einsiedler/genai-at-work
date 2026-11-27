# Trial of the final definitions in the pipeline (20 papers, 26 Nov 2026)

The task types and labels of [task_labels.md](../task_labels.md) were put into the extraction pipeline on 26 Nov 2026 and
run on 20 papers of release `dashboard-pilot-51b31f24-v3` (47 entries): 10 chosen for the note's open cases (the platform
posts, the bundles, general work, Zhang & Yu's traffic task, Choi & Xie's six entries), then 10 drawn at random from the
other 105 papers (seed "task-label trial 2026-11-26"). Cost $1.75 (97 calls; the script first printed $0.61 because it left the thinking tokens out, corrected 27 Nov 2026); a full run over the 211 entries would cost about $8, half that in batch mode.

**What changed in the pipeline.** The taxonomy's `task_label` now has the twelve labels (`scripts/extraction/taxonomy.py`,
`TASK_LABELS`; the sheet's 18 stay in `base.csv` as version 1), and `entry_type` has the three task types `single_task`,
`bundle`, `general_work` in place of `assigned_task`, `everyday_work`, `bundle`, with the six kinds of entry that are no
task unchanged. Only a single task gets a label; a bundle or general work lists the labels of its parts in
`task_label_components`; a non-task has neither. The old codes are accepted in the existing records as "retired" until
the full run. The task-label call (`scripts/extraction/task_label.py`, prompt hash 943335941d) decides in the note's order
— is it work the participants did; which task type; then the label or the parts — from the same card as before plus
the names of the paper's other entries. Two runs, a third when they disagree on the type or the label; the majority is
adopted. The design pass (pass d) will draw the same labels on its next run (design hash 39de88808b); its value is kept
as `task_label_d`, the card's decision is the record's. Nothing has been written into the records: the trial's files sit
outside the repository, and `--annotate` is not run.

## Agreement with the three-model test

The test ([task_labels_test_models.md](task_labels_test_models.md)) coded the same entries from short cards with three
Claude models; here the pipeline's Gemini call reads a longer card (the complexity notes and the paper's other entries
added). Of the 47 entries, 44 were settled by two runs, 2 by a third, 1 not at all (Song 2026 T4, Stack Overflow: single
task, general work and bundle in three runs).

| | entries |
|---|--:|
| with a majority in the three-model test | 44 |
| same task type (single task, bundle, general work, not a task) | 39 |
| same type and same first label | 35 |
| same type and the same label list | 33 |
| single task in both | 16, the same label in 15 |

The task type agrees in 39 of 44; where it differs, the pipeline reads regular work as general work (Hoffmann 2024 T1,
Zhang 2026 Weibo T2) or a survey as no task (Choi & Xie T1) where the test saw a single task or general work, and it
reads Zhang & Yu's traffic task as a bundle of adjudicating accidents (analytical problem solving) and processing
violations (evaluating & classifying) where the test said a single task (Other or analytical problem solving). The
labels of a bundle's or general work's parts are the least stable element: the first part agrees, the second or third
often differs between runs and against the test (Yu 2026 T1, Appel 2026 T1, Dillon 2025 T1, Rhee 2026 T1), and a third
run is not triggered by a difference in the parts alone.

Against the current records, 12 of the 17 single tasks keep their category under the new name; five change: Baum 2024
T1 (writing → Other, "intake administration"), Bjerkan-Wade 2025 T2 (problem solving → finding information), Borwankar
2026 T1 (programming → analytical problem solving), Choi & Xie T3 (other → evaluating & classifying), Song 2026 T3
(writing → thinking creatively, a romance story). The 15 non-task entries, the 7 bundles and the 7 general work entries
had a label before (mostly `other` or a part's label) and have none now.

**Open points the trial leaves to the team.** The platform posts stay unsettled: Borwankar T1 is a single task of
analytical problem solving in two runs (the test had no majority), Song T4 gets three different types, Zhang's Weibo
influencers become general work only on a third run; the note's open question (does voluntary posting count as work)
is not something the prompt can decide. Hoffmann 2024 T1 (time allocation between coding and project management) is
general work for the pipeline and a single programming task for two of the three test models: the note's rule that the
number of activities decides, not the outcome measured, cuts both ways there. Zhang & Yu's traffic task as a bundle
rests on the two experimental tasks being scored together; if each arm did a different task, they are two entries.


## The same trial on Gemini 4 Neon (27 Nov 2026)

The 20 papers were run again with `gemini-4-neon`, thinking on, through the Batch API (half the standard price; $2.48
for 106 answers plus one live call, 14 answers of a first job lost to a too small answer cap and resubmitted). Neon
reads the same prompt and cards; only the model differs.

| | Pro (3.1) | Neon (4) |
|---|--:|--:|
| settled by two runs / a third run / not at all | 44 / 2 / 1 | 46 / 1 / 0 |
| same task type as the three-model majority (of 44) | 39 | 38 |
| same type and first label | 35 | 34 |
| same full label list | 33 | 31 |

Pro and Neon give the same task type on 44 of the 47 entries and the same full label list on 34. Where they differ, Neon
reads the Stack Overflow entries as writing (Borwankar T1) or as a population outcome and no task (Song T4), Appel's
four lesson-preparation pieces as one writing task, and the parts of general work and bundles with a different second
or third label. Neither model is clearly closer to the test; the parts of bundles remain the unstable element under
both. Full table below, the entries where the two models differ first.

| Study | Entry | Pro (3.1) | Neon (4) | Three-model majority |
|---|---|---|---|---|
| Appel et al. (2026) T1 | Lesson preparation tasks | Bundle: Writing & editing; Analytical problem solving | Single task: Writing & editing | no majority |
| Baum et al. (2024) T1 | Intake Administration | Single task: Other* | General work: Finding information; Writing & editing | Single task: Other |
| Borwankar et al. (2026) T1 | Posting programming questions and answers | Single task: Analytical problem solving | Single task: Writing & editing* | no majority |
| Choi & Xie (2026) T2 | Partner Firm Internal Accountant Productivity | General work: Evaluating & classifying; Data analysis; Writing & editing | General work: Evaluating & classifying; Data analysis | Single task: Evaluating & classifying |
| Dillon et al. (2025) T1 | Routine knowledge work in Microsoft Office applications | General work: Writing & editing; Finding information | General work: Writing & editing | General work: Writing & editing |
| Glave et al. (2026) T2 | Time allocation on professional tasks | General work: Planning; Evaluating & classifying; Writing & editing | General work: Planning; Writing & editing; Evaluating & classifying | General work: Planning; Evaluating & classifying; Writing & editing |
| Maisch et al. (2026) T1 | Two HR-related work tasks | Bundle: Analytical problem solving; Writing & editing | Bundle: Evaluating & classifying; Writing & editing | Bundle: Analytical problem solving; Writing & editing |
| Rhee (2026) T1 | Implementing ideas into products, services, or processes | General work: Analytical problem solving; Writing & editing; Thinking creatively | General work: Writing & editing; Thinking creatively | General work: Thinking creatively |
| Song (2026) T4 | Stack Overflow Participation | unsettled* | Not a task | no majority |
| Yu et al. (2026) T1 | Simple Cognitive Tasks | Bundle: Analytical problem solving; Writing & editing; Evaluating & classifying | Bundle: Analytical problem solving; Writing & editing; Finding information | Bundle: Finding information; Writing & editing; Analytical problem solving |
| Yu et al. (2026) T1 | Workplace application use | General work: Writing & editing; Data analysis | General work | General work: Writing & editing |
| Yu et al. (2026) T2 | Exposure and Subsequent Choice | Bundle: Analytical problem solving; Evaluating & classifying | Bundle | Bundle: Finding information; Writing & editing; Analytical problem solving |
| Zhang & Yu (2025) T1 | Traffic management task | Bundle: Analytical problem solving; Evaluating & classifying | Bundle: Evaluating & classifying; Analytical problem solving | Single task: Other |
| Baum et al. (2024) T2 | Community-Based Early Intervention | Not a task | Not a task | Not a task |
| Baum et al. (2024) T3 | Quality Metric Improvement | Not a task | Not a task | Not a task |
| Baum et al. (2024) T4 | Patient Outreach and Engagement | Not a task | Not a task | Not a task |
| Bjerkan-Wade (2025) T1 | Professional Tasks Experiment | Bundle: Writing & editing; Thinking creatively; Data analysis | Bundle: Writing & editing; Thinking creatively; Data analysis | Bundle: Writing & editing; Thinking creatively; Data analysis |
| Bjerkan-Wade (2025) T2 | Cross-Border Comprehension Experiment | Single task: Finding information | Single task: Finding information | Single task: Finding information |
| Borwankar et al. (2026) T2 | Posting and commenting on national subreddits | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| Borwankar et al. (2026) T3 | Answering a question on a Q&A forum in a scenario | Not a task | Not a task | Not a task |
| Choi & Xie (2026) T1 | Survey on GenAI Adoption and Perceptions | Not a task | Not a task | General work: Data analysis |
| Choi & Xie (2026) T3 | SME Client Financial Reporting | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Other |
| Choi & Xie (2026) T4 | Transaction-Level Human-AI Interaction | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| Choi & Xie (2026) T5 | Task-Level AI Utilization | Not a task | Not a task | Not a task |
| Choi & Xie (2026) T6 | Framed Field Experiment | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| Cui et al. (2026) T1 | building a wide range of software | Single task: Programming | Single task: Programming | Single task: Programming |
| Cui et al. (2026) T2 | resolving client issues and providing support | Single task: Programming | Single task: Programming | Single task: Programming |
| Cui et al. (2026) T3 | writing firmware and factory automation software | Single task: Programming | Single task: Programming | Single task: Programming |
| Cui et al. (2026) T4 | software development tasks | Not a task | Not a task | Not a task |
| Cui et al. (2026) T5 | resolving client issues and providing support | Single task: Programming | Single task: Programming | Single task: Programming |
| Dell’Acqua et al. (2026) T1 | conceptualizing a footwear idea for niche markets and deline | Bundle: Thinking creatively; Analytical problem solving; Writing & editing | Bundle: Thinking creatively; Analytical problem solving; Writing & editing | Bundle: Thinking creatively; Analytical problem solving; Writing & editing |
| Dell’Acqua et al. (2026) T2 | business problem-solving tasks using quantitative data, cust | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| Glave et al. (2026) T1 | AI adoption and usage | Not a task | Not a task | Not a task |
| Glave et al. (2026) T3 | Beliefs about AI equity | Not a task | Not a task | Not a task |
| Glave et al. (2026) T4 | Endline survey prompt skills test | Not a task | Not a task | Not a task |
| Hoffmann et al. (2024) T1 | Open source software development | General work: Programming; Planning | General work: Programming; Planning | Single task: Programming |
| Hoffmann et al. (2024) T2 | Student open source software development | Single task: Programming | Single task: Programming | Single task: Programming |
| Huang et al. (2026) T1 | Product-design task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| Ragkhitwetsagul et al. (2025) T1 | Software development on GitHub | Single task: Programming | Single task: Programming | Single task: Programming |
| Song (2026) T1 | Forecasting the outcome of prediction markets | Not a task | Not a task | Not a task |
| Song (2026) T2 | Forecasting with single vs ensemble context snapshots | Not a task | Not a task | Not a task |
| Song (2026) T3 | Writing a short romance story | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| Zhang (2025) T1 | Academic writing task | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| Zhang et al. (2026) T1 | commenting on posts from the same influencer | Not a task | Not a task | Not a task |
| Zhang et al. (2026) T2 | content creation and posting on Weibo | General work: Thinking creatively; Writing & editing; Customer interaction* | General work: Thinking creatively; Writing & editing; Customer interaction | Single task: Writing & editing |
| Zhang et al. (2026) T3 | commenting on posts from the same influencer | Not a task | Not a task | Not a task |
| Zhang et al. (2026) T4 | commenting on posts from the same influencer | Not a task | Not a task | Not a task |


## The same trial on Gemini 3.8 Flash (27 Nov 2026)

A third run of the 20 papers with `gemini-3.8-flash`, thinking on, through the Batch API: 95 answers, all valid, $0.74
(Neon cost $2.48 for the same job, Pro $1.75 live, about $0.88 in batch).

| | Pro 3.1 | Neon 4 | Flash 3.8 |
|---|--:|--:|--:|
| settled by two runs / a third run / not at all | 44 / 2 / 1 | 46 / 1 / 0 | 46 / 1 / 0 |
| same task type as the three-model majority (of 44) | 39 | 38 | 37 |
| same type and first label | 35 | 34 | 33 |
| same full label list | 33 | 31 | 31 |

Pairwise agreement between the models (of 47 entries): pro–neon same type 44, same label list 34; pro–flash same type 39, same label list 33; neon–flash same type 38, same label list 32.
All three give the same type and label list on 29 entries.

Flash is the most willing of the three to call an entry no task: the Stack Overflow and Reddit entries of Borwankar
(population-level shifts, and a placebo check), Choi & Xie's firm-month accounting outcomes and Yu's AI-choice entry. It
also reads Hoffmann's GitHub developers as a single programming task (citing the note's own example) and Huang's
product-design task as a bundle of its three timed stages. Each of these is a reading the note leaves room for rather
than a misreading; on the clear cases the three models agree, and none is clearly closer to the test than the others.
The table lists the entries where the three differ first.

| Study | Entry | Pro 3.1 | Neon 4 | Flash 3.8 | Three-model majority |
|---|---|---|---|---|---|
| Appel et al. (2026) T1 | Lesson preparation tasks | Bundle: Writing & editing; Analytical problem solving | Single task: Writing & editing | Bundle: Writing & editing; Thinking creatively | no majority |
| Baum et al. (2024) T1 | Intake Administration | Single task: Other* | General work: Finding information; Writing & editing | Single task: Other | Single task: Other |
| Borwankar et al. (2026) T1 | Posting programming questions and answers | Single task: Analytical problem solving | Single task: Writing & editing* | Not a task | no majority |
| Borwankar et al. (2026) T2 | Posting and commenting on national subreddits | Single task: Writing & editing | Single task: Writing & editing | Not a task | Single task: Writing & editing |
| Choi & Xie (2026) T2 | Partner Firm Internal Accountant Productivity | General work: Evaluating & classifying; Data analysis; Writing & editing | General work: Evaluating & classifying; Data analysis | General work: Evaluating & classifying; Data analysis | Single task: Evaluating & classifying |
| Choi & Xie (2026) T3 | SME Client Financial Reporting | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Not a task | Single task: Other |
| Dillon et al. (2025) T1 | Routine knowledge work in Microsoft Office applications | General work: Writing & editing; Finding information | General work: Writing & editing | General work: Writing & editing; Finding information; Planning | General work: Writing & editing |
| Glave et al. (2026) T2 | Time allocation on professional tasks | General work: Planning; Evaluating & classifying; Writing & editing | General work: Planning; Writing & editing; Evaluating & classifying | General work: Planning; Evaluating & classifying; Writing & editing | General work: Planning; Evaluating & classifying; Writing & editing |
| Hoffmann et al. (2024) T1 | Open source software development | General work: Programming; Planning | General work: Programming; Planning | Single task: Programming | Single task: Programming |
| Huang et al. (2026) T1 | Product-design task | Single task: Thinking creatively | Single task: Thinking creatively | Bundle: Thinking creatively; Evaluating & classifying; Writing & editing | Single task: Thinking creatively |
| Maisch et al. (2026) T1 | Two HR-related work tasks | Bundle: Analytical problem solving; Writing & editing | Bundle: Evaluating & classifying; Writing & editing | Bundle: Writing & editing; Evaluating & classifying | Bundle: Analytical problem solving; Writing & editing |
| Rhee (2026) T1 | Implementing ideas into products, services, or processes | General work: Analytical problem solving; Writing & editing; Thinking creatively | General work: Writing & editing; Thinking creatively | General work: Writing & editing; Analytical problem solving; Thinking creatively | General work: Thinking creatively |
| Song (2026) T4 | Stack Overflow Participation | unsettled* | Not a task | Not a task | no majority |
| Yu et al. (2026) T1 | Simple Cognitive Tasks | Bundle: Analytical problem solving; Writing & editing; Evaluating & classifying | Bundle: Analytical problem solving; Writing & editing; Finding information | Bundle: Analytical problem solving; Writing & editing; Evaluating & classifying | Bundle: Finding information; Writing & editing; Analytical problem solving |
| Yu et al. (2026) T1 | Workplace application use | General work: Writing & editing; Data analysis | General work | General work: Writing & editing; Data analysis | General work: Writing & editing |
| Yu et al. (2026) T2 | Exposure and Subsequent Choice | Bundle: Analytical problem solving; Evaluating & classifying | Bundle | Not a task | Bundle: Finding information; Writing & editing; Analytical problem solving |
| Zhang & Yu (2025) T1 | Traffic management task | Bundle: Analytical problem solving; Evaluating & classifying | Bundle: Evaluating & classifying; Analytical problem solving | Bundle: Evaluating & classifying; Analytical problem solving | Single task: Other |
| Zhang et al. (2026) T2 | content creation and posting on Weibo | General work: Thinking creatively; Writing & editing; Customer interaction* | General work: Thinking creatively; Writing & editing; Customer interaction | Single task: Thinking creatively | Single task: Writing & editing |
| Baum et al. (2024) T2 | Community-Based Early Intervention | Not a task | Not a task | Not a task | Not a task |
| Baum et al. (2024) T3 | Quality Metric Improvement | Not a task | Not a task | Not a task | Not a task |
| Baum et al. (2024) T4 | Patient Outreach and Engagement | Not a task | Not a task | Not a task | Not a task |
| Bjerkan-Wade (2025) T1 | Professional Tasks Experiment | Bundle: Writing & editing; Thinking creatively; Data analysis | Bundle: Writing & editing; Thinking creatively; Data analysis | Bundle: Writing & editing; Thinking creatively; Data analysis | Bundle: Writing & editing; Thinking creatively; Data analysis |
| Bjerkan-Wade (2025) T2 | Cross-Border Comprehension Experiment | Single task: Finding information | Single task: Finding information | Single task: Finding information | Single task: Finding information |
| Borwankar et al. (2026) T3 | Answering a question on a Q&A forum in a scenario | Not a task | Not a task | Not a task | Not a task |
| Choi & Xie (2026) T1 | Survey on GenAI Adoption and Perceptions | Not a task | Not a task | Not a task | General work: Data analysis |
| Choi & Xie (2026) T4 | Transaction-Level Human-AI Interaction | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| Choi & Xie (2026) T5 | Task-Level AI Utilization | Not a task | Not a task | Not a task | Not a task |
| Choi & Xie (2026) T6 | Framed Field Experiment | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| Cui et al. (2026) T1 | building a wide range of software | Single task: Programming | Single task: Programming | Single task: Programming | Single task: Programming |
| Cui et al. (2026) T2 | resolving client issues and providing support | Single task: Programming | Single task: Programming | Single task: Programming | Single task: Programming |
| Cui et al. (2026) T3 | writing firmware and factory automation software | Single task: Programming | Single task: Programming | Single task: Programming | Single task: Programming |
| Cui et al. (2026) T4 | software development tasks | Not a task | Not a task | Not a task | Not a task |
| Cui et al. (2026) T5 | resolving client issues and providing support | Single task: Programming | Single task: Programming | Single task: Programming | Single task: Programming |
| Dell’Acqua et al. (2026) T1 | conceptualizing a footwear idea for niche markets and deline | Bundle: Thinking creatively; Analytical problem solving; Writing & editing | Bundle: Thinking creatively; Analytical problem solving; Writing & editing | Bundle: Thinking creatively; Analytical problem solving; Writing & editing | Bundle: Thinking creatively; Analytical problem solving; Writing & editing |
| Dell’Acqua et al. (2026) T2 | business problem-solving tasks using quantitative data, cust | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| Glave et al. (2026) T1 | AI adoption and usage | Not a task | Not a task | Not a task | Not a task |
| Glave et al. (2026) T3 | Beliefs about AI equity | Not a task | Not a task | Not a task | Not a task |
| Glave et al. (2026) T4 | Endline survey prompt skills test | Not a task | Not a task | Not a task | Not a task |
| Hoffmann et al. (2024) T2 | Student open source software development | Single task: Programming | Single task: Programming | Single task: Programming* | Single task: Programming |
| Ragkhitwetsagul et al. (2025) T1 | Software development on GitHub | Single task: Programming | Single task: Programming | Single task: Programming | Single task: Programming |
| Song (2026) T1 | Forecasting the outcome of prediction markets | Not a task | Not a task | Not a task | Not a task |
| Song (2026) T2 | Forecasting with single vs ensemble context snapshots | Not a task | Not a task | Not a task | Not a task |
| Song (2026) T3 | Writing a short romance story | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| Zhang (2025) T1 | Academic writing task | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| Zhang et al. (2026) T1 | commenting on posts from the same influencer | Not a task | Not a task | Not a task | Not a task |
| Zhang et al. (2026) T3 | commenting on posts from the same influencer | Not a task | Not a task | Not a task | Not a task |
| Zhang et al. (2026) T4 | commenting on posts from the same influencer | Not a task | Not a task | Not a task | Not a task |

## All 47 entries

An asterisk marks an entry settled by a third run or not at all; the paper's own term follows `Other` in brackets.
Disagreements with the test's majority first.

| Study | Entry | Current label (record) | Trial | Three-model test (Sonnet / Opus / Fable) | Same as the test's majority |
|---|---|---|---|---|---|
| Appel et al. (2026) T1 | Lesson preparation tasks | writing | Bundle: Writing & editing; Analytical problem solving | Bundle: Writing & editing; Planning / Bundle: Writing & editing; Thinking creatively / Single task: Writing & editing | no majority |
| Borwankar et al. (2026) T1 | Posting programming questions and answers | programming | Single task: Analytical problem solving | Bundle: Analytical problem solving; Finding information / Single task: Programming / Single task: Analytical problem solving | no majority |
| Choi & Xie (2026) T1 | Survey on GenAI Adoption and Perceptions | other | Not a task | General work: Data analysis; Writing & editing / General work: Data analysis / General work: Data analysis | no |
| Choi & Xie (2026) T2 | Partner Firm Internal Accountant Productivity | other | General work: Evaluating & classifying; Data analysis; Writing & editing | Single task: Evaluating & classifying / Single task: Evaluating & classifying / General work: Evaluating & classifying | no |
| Choi & Xie (2026) T3 | SME Client Financial Reporting | other | Single task: Evaluating & classifying | Single task: Other / Single task: Other / Single task: Other | no |
| Dillon et al. (2025) T1 | Routine knowledge work in Microsoft Office applications | other | General work: Writing & editing; Finding information | General work: Writing & editing / General work: Writing & editing / General work: Writing & editing | no |
| Hoffmann et al. (2024) T1 | Open source software development | programming | General work: Programming; Planning | Single task: Programming / General work: Programming; Planning / Single task: Programming | no |
| Rhee (2026) T1 | Implementing ideas into products, services, or processes | persuasion_negotiation | General work: Analytical problem solving; Writing & editing; Thinking creatively | General work: Thinking creatively / Single task: Thinking creatively / General work: Thinking creatively | no |
| Song (2026) T4 | Stack Overflow Participation | other | unsettled* | Bundle: Analytical problem solving; Finding information / Single task: Programming / Single task: Analytical problem solving | no majority |
| Yu et al. (2026) T1 | Simple Cognitive Tasks | other | Bundle: Analytical problem solving; Writing & editing; Evaluating & classifying | Bundle: Finding information; Writing & editing; Analytical problem solving / Bundle: Finding information; Writing & editing; Analytical problem solving / Bundle: Finding information; Writing & editing; Analytical problem solving | no |
| Yu et al. (2026) T1 | Workplace application use | other | General work: Writing & editing; Data analysis | General work: Writing & editing / General work: Writing & editing; Data analysis / General work: Writing & editing | no |
| Yu et al. (2026) T2 | Exposure and Subsequent Choice | other | Bundle: Analytical problem solving; Evaluating & classifying | Bundle: Finding information; Writing & editing; Analytical problem solving / Not a task / Bundle: Finding information; Writing & editing; Analytical problem solving | no |
| Zhang & Yu (2025) T1 | Traffic management task | problem_solving_reasoning | Bundle: Analytical problem solving; Evaluating & classifying | Single task: Other / Single task: Analytical problem solving / Single task: Other | no |
| Zhang et al. (2026) T2 | content creation and posting on Weibo | writing | General work: Thinking creatively; Writing & editing; Customer interaction* | Single task: Writing & editing / Single task: Writing & editing / Single task: Writing & editing | no |
| Baum et al. (2024) T1 | Intake Administration | writing | Single task: Other (intake administration)* | Single task: Other / Single task: Other / Single task: Other | yes |
| Baum et al. (2024) T2 | Community-Based Early Intervention | advising_recommending | Not a task | Not a task / Not a task / Not a task | yes |
| Baum et al. (2024) T3 | Quality Metric Improvement | other | Not a task | Not a task / Not a task / Not a task | yes |
| Baum et al. (2024) T4 | Patient Outreach and Engagement | persuasion_negotiation | Not a task | Not a task / Not a task / Not a task | yes |
| Bjerkan-Wade (2025) T1 | Professional Tasks Experiment | other | Bundle: Writing & editing; Thinking creatively; Data analysis | Bundle: Writing & editing; Thinking creatively; Data analysis / Bundle: Writing & editing; Thinking creatively; Data analysis / Bundle: Writing & editing; Thinking creatively; Data analysis | yes |
| Bjerkan-Wade (2025) T2 | Cross-Border Comprehension Experiment | problem_solving_reasoning | Single task: Finding information | Bundle: Finding information; Analytical problem solving / Single task: Finding information / Single task: Finding information | yes |
| Borwankar et al. (2026) T2 | Posting and commenting on national subreddits | writing | Single task: Writing & editing | Single task: Writing & editing / Single task: Writing & editing / Single task: Writing & editing | yes |
| Borwankar et al. (2026) T3 | Answering a question on a Q&A forum in a scenario | writing | Not a task | Not a task / Not a task / Not a task | yes |
| Choi & Xie (2026) T4 | Transaction-Level Human-AI Interaction | classification_detection | Single task: Evaluating & classifying | Single task: Evaluating & classifying / Single task: Evaluating & classifying / Single task: Evaluating & classifying | yes |
| Choi & Xie (2026) T5 | Task-Level AI Utilization | other | Not a task | Not a task / Not a task / Not a task | yes |
| Choi & Xie (2026) T6 | Framed Field Experiment | classification_detection | Single task: Evaluating & classifying | Single task: Evaluating & classifying / Single task: Evaluating & classifying / Single task: Evaluating & classifying | yes |
| Cui et al. (2026) T1 | building a wide range of software | programming | Single task: Programming | Single task: Programming / Single task: Programming / Single task: Programming | yes |
| Cui et al. (2026) T2 | resolving client issues and providing support | programming | Single task: Programming | Single task: Programming / Single task: Programming / Single task: Programming | yes |
| Cui et al. (2026) T3 | writing firmware and factory automation software | programming | Single task: Programming | Single task: Programming / Single task: Programming / Single task: Programming | yes |
| Cui et al. (2026) T4 | software development tasks | programming | Not a task | Not a task / Not a task / Not a task | yes |
| Cui et al. (2026) T5 | resolving client issues and providing support | programming | Single task: Programming | Single task: Programming / Single task: Programming / Single task: Programming | yes |
| Dell’Acqua et al. (2026) T1 | conceptualizing a footwear idea for niche markets and deline | ideation | Bundle: Thinking creatively; Analytical problem solving; Writing & editing | Bundle: Thinking creatively; Writing & editing; Analytical problem solving / Bundle: Thinking creatively; Analytical problem solving; Writing & editing / Bundle: Thinking creatively; Analytical problem solving; Writing & editing | yes |
| Dell’Acqua et al. (2026) T2 | business problem-solving tasks using quantitative data, cust | problem_solving_reasoning | Single task: Analytical problem solving | Bundle: Analytical problem solving; Writing & editing; Data analysis / Single task: Analytical problem solving / Single task: Analytical problem solving | yes |
| Glave et al. (2026) T1 | AI adoption and usage | other | Not a task | Not a task / Not a task / Not a task | yes |
| Glave et al. (2026) T2 | Time allocation on professional tasks | other | General work: Planning; Evaluating & classifying; Writing & editing | General work: Planning; Evaluating & classifying; Writing & editing / General work: Planning; Writing & editing; Evaluating & classifying / General work: Planning; Evaluating & classifying; Writing & editing | yes |
| Glave et al. (2026) T3 | Beliefs about AI equity | other | Not a task | Not a task / Not a task / Not a task | yes |
| Glave et al. (2026) T4 | Endline survey prompt skills test | writing | Not a task | Not a task / Not a task / Not a task | yes |
| Hoffmann et al. (2024) T2 | Student open source software development | programming | Single task: Programming | Single task: Programming / General work: Programming; Planning / Single task: Programming | yes |
| Huang et al. (2026) T1 | Product-design task | ideation | Single task: Thinking creatively | Single task: Thinking creatively / Single task: Thinking creatively / Single task: Thinking creatively | yes |
| Maisch et al. (2026) T1 | Two HR-related work tasks | evaluation_selection | Bundle: Analytical problem solving; Writing & editing | Bundle: Analytical problem solving; Writing & editing / Bundle: Analytical problem solving; Writing & editing / Bundle: Analytical problem solving; Writing & editing | yes |
| Ragkhitwetsagul et al. (2025) T1 | Software development on GitHub | programming | Single task: Programming | Single task: Programming / Single task: Programming / Single task: Programming | yes |
| Song (2026) T1 | Forecasting the outcome of prediction markets | forecasting | Not a task | Not a task / Not a task / Not a task | yes |
| Song (2026) T2 | Forecasting with single vs ensemble context snapshots | forecasting | Not a task | Not a task / Not a task / Not a task | yes |
| Song (2026) T3 | Writing a short romance story | writing | Single task: Thinking creatively | Single task: Thinking creatively / Single task: Thinking creatively / Single task: Thinking creatively | yes |
| Zhang (2025) T1 | Academic writing task | writing | Single task: Writing & editing | Single task: Writing & editing / Single task: Writing & editing / Single task: Writing & editing | yes |
| Zhang et al. (2026) T1 | commenting on posts from the same influencer | other | Not a task | Not a task / Not a task / Not a task | yes |
| Zhang et al. (2026) T3 | commenting on posts from the same influencer | other | Not a task | Not a task / Not a task / Not a task | yes |
| Zhang et al. (2026) T4 | commenting on posts from the same influencer | other | Not a task | Not a task / Not a task / Not a task | yes |
