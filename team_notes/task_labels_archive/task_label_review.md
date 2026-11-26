# Task label review

Release `dashboard-pilot-51b31f24-v3`, reviewed 24 Nov 2026. Draft for discussion; no labels have been changed.

## Summary

| Label | Tasks | Papers | Yes | Partly | No | Cannot tell |
|---|--:|--:|--:|--:|--:|--:|
| Writing | 38 | 30 | 18 | 12 | 8 | 0 |
| Ideation | 31 | 22 | 19 | 9 | 2 | 1 |
| Programming | 28 | 18 | 20 | 7 | 1 | 0 |
| Problem solving & reasoning | 20 | 14 | 13 | 7 | 0 | 0 |
| 14 smaller labels | 54 | 38 | 35 | 9 | 10 | 0 |
| **All labelled tasks** | **171** | **–** | **105** | **44** | **21** | **1** |
| Other (grouped, see "Other") | 40 | 28 | | | | |

Headline estimates by rating:

| Label | Yes | Partly | No | Cannot tell | Total |
|---|--:|--:|--:|--:|--:|
| Writing | 98 | 48 | 14 | 0 | 160 |
| Ideation | 141 | 34 | 2 | 7 | 184 |
| Programming | 69 | 29 | 1 | 0 | 99 |
| Problem solving & reasoning | 40 | 23 | 0 | 0 | 63 |
| 14 smaller labels | 253 | 34 | 23 | 0 | 310 |
| **All labelled tasks** | **601** | **168** | **40** | **7** | **816** |

- **Writing is the weaker label.** 20 of 38 tasks fit only partly or not at all. Text is involved, but the study often measures something else (time, billing, bids, post counts).
- **Ideation is cleaner.** 19 of 31 tasks fit, but the number overstates the evidence: 6 of them come from one re-analysis paper (Nave) and 2 are the same experiment (Huang).
- **Programming is the cleanest label.** 20 of 28 tasks fit, but the count is inflated too: Cui (2024) is the earlier report of two experiments in Cui (2026), and Cui (2026) T4 is a pooled average of its own T1-T3.
- **Problem solving overlaps with Advising.** 9 of 20 tasks have an Advising vote, and one physician trial is labelled both ways. 9 of the 20 tasks come from just two experiments (7 physician vignettes, 2 traffic bureau).
- **The smaller labels are mostly sound.** 35 of 54 tasks fit. Most misfits are entries that are not tasks, not wrong labels.
- **About 1 in 8 entries is not a separate work task:** 16 of the 171 labelled tasks plus 11 of the 40 in Other, so 27 of 211. 20 are clear and 7 are debatable (see "What not a task means").
- **Other is mainly a missing label.** 18 of its 40 tasks are everyday work or bundles of tasks and carry 65% of its headline estimates (117 of 180); only 5 fit an existing label.
- **Seven papers appear to repeat an experiment already in the dataset** (see "Repeated experiments").
- **Lai (2025) carries 100 of the 996 headline estimates without any no-AI comparison** and may not meet the inclusion criteria (see "Lai (2025) and AI-only comparisons").
- **The line between Writing and Ideation is not applied consistently.** Mei's "Creative writing task" is Ideation, while Atzori's "Creative writing task" is Writing. Metaphors (Dong & Yakura) are Ideation, while story titles (Beaty & DiStefano) are Writing.
- **Some entries are not work tasks:** skills or creativity tests, imagined tasks, and AI output without a human task.

## Overall assessment

**Other is a symptom.** The scheme expects one assigned task with one core activity, and many newer studies do not have that. Of 211 tasks, 105 fit their label (50%). The rest are mainly problems of what counts as a task and how labels are defined; 18 tasks (9%) clearly belong under another existing label (see "Causes over all 211 tasks").

The team's view was that the labels worked for the smaller original set and break down with more diverse studies, especially field and natural experiments. The data mostly support this:

- **Growth.** Other was 5% and 9% in two earlier 37-paper releases and is 19% with 115 papers. Which papers were in the original review was not established.
- **Design.** 57% of tasks fit in lab and online experiments, 39% in field experiments and 41% in natural and observational studies.
- **First extraction round (17 papers).** Both Dillon papers were recorded as "No task was assigned" (`labeling/archive/initial_set/results/summary.md`). That category was lost and both are now in Other.

Three qualifications:

1. **A level is missing before label definition and label quality: what counts as a task?** No label set can fix the non-tasks and most of the mixed work.
2. **Design is only part of it.** Lab and online experiments still account for 43 of the 106 problem tasks, mostly bundles and unclear boundaries.
3. **LLM label quality looks like the smaller problem.** Repeat runs gave the same label for about 90% of tasks, though the release may already follow their majority. The task-card check agreed on 36 of 47 (77%). The ratings in this file are also an LLM's reading of the same extractions, so only human coding can measure accuracy.

**O\*NET.** All 211 entries already have O\*NET generalized work activities (`labeling/split/<rid>/onet.json`). Suggestion: a second layer, not a replacement.

- For: there is no Other, and 30 of 31 Ideation tasks fall under "Thinking Creatively".
- Against: they blur the main labels. "Thinking Creatively" also takes 16 of 38 Writing tasks, and "Working with Computers" holds 24 of 28 Programming tasks but also VPN use.
- They hide the question of what is a task: every non-task got an activity too.
- To check: 93 of the 211 task names differ from the release, so some assignments may be out of date.

**Suggested order of work**

1. Add an entry type: assigned task, everyday work, or not a task. Show label figures for assigned tasks only.
2. Write short rules for the edge cases: creative texts, AI scribes, clinical vignettes, forums and reading comprehension.
3. Allow a second label for bundles. The task-card check already suggests alternatives.
4. Have two people code about 50 tasks, sampled across labels and designs, before relabelling everything.

## At what level is the label assigned?

One label per task, not per study. A task is a distinct piece of work done by a distinct sample (`labeling/rules.md`, Units). Estimates inherit the label of their task; arms and outcomes have no label of their own. "Task" also covers observed work in natural experiments, not only experimental tasks.

- 115 papers have 211 tasks. 68 papers have one task and 47 have several.
- 29 papers carry more than one task label (Other counted once), so paper counts per label add up to more than 115.
- The split into tasks is not applied evenly: the same physician trial is 3 tasks in one paper, 4 in another and 1 in a third.

## How to read the tables

- **Fits?** is judged against the taxonomy definition. *Writing*: "Producing new prose text from scratch", only when the text itself is the product. *Ideation*: "Generating new ideas or concepts." *Programming*: "Writing, modifying, debugging or testing code." *Problem solving*: "Solving problems through reasoning. E.g., math problems, logic puzzles, exam questions."
- **Better fit** is a suggestion to check, not a decision. "Mixed work" and "Not a task" are not current labels.
- **Other vote** is a different label from a repeat extraction run or the task-card check.
- **Headline estimates** is the number of headline estimates the task carries in the release. Only 594 of the 996 compare AI with no AI, so the column does not count AI effects (see "Lai (2025) and AI-only comparisons").
- **Basis:** the extracted descriptions, quotes and outcomes. The papers' full texts were not read. One reviewer (Claude), not double-coded.

## Writing (38 tasks)

| # | Study | Task | Fits? | Short assessment | Better fit | Other vote | Headline estimates |
|--:|---|---|---|---|---|---|--:|
| 1 | [Atzori et al. (2026)](../../dashboard/papers/221ab826bf01.html) T1 | Creative writing task | **Yes** | 150-word text, rated for creativity | – | – | 16 |
| 2 | [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T3 | Sample 2 Personal writing | **Yes** | Posts, reviews and pitches; everyone used AI | – | – | 3 |
| 3 | [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T4 | Sample 3 Personal writing | **Yes** | Same as T3, with Gemini | – | – | 3 |
| 4 | [Dong et al. (2025)](../../dashboard/papers/d102af05d91f.html) T1 | Write an application letter | **Yes** | Letter is rated; human vs AI letters | – | – | 1 |
| 5 | [Dong et al. (2025)](../../dashboard/papers/d102af05d91f.html) T2 | Mini-job application task | **Yes** | Letter is rated; AI adoption also measured | – | – | 3 |
| 6 | [Dong et al. (2025)](../../dashboard/papers/d102af05d91f.html) T3 | Mini-job application task | **Yes** | Same as T2, different treatment | – | – | 5 |
| 7 | [Hao (2026)](../../dashboard/papers/b735897a5d58.html) T1 | Professional English writing course tasks | **Yes** | Students write; the tool corrects their text | – | – | 8 |
| 8 | [Koo (2025)](../../dashboard/papers/529b03f6941d.html) T2 | Writing emails to address business issues | **Yes** | Emails are written and rated | – | – | 2 |
| 9 | [Lai et al. (2026)](../../dashboard/papers/409d732b51ea.html) T2 | Creative Short Story Task | **Yes** | Story co-written sentence by sentence | – | – | 4 |
| 10 | [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T1 | Writing weekly discussion posts | **Yes** | Posts written; text and reader engagement measured | – | – | 5 |
| 11 | [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T2 | Drafting a discussion post on data storytelling | **Yes** | Text itself is measured | – | – | 3 |
| 12 | [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T4 | Drafting a discussion post on digital marketing | **Yes** | Text itself is measured | – | – | 4 |
| 13 | [Noy & Zhang (2023)](../../dashboard/papers/7c28763e769d.html) T1 | Occupation-specific writing tasks and follow-ups | **Yes** | Clear professional writing task | – | – | 6 |
| 14 | [Sethy (2026)](../../dashboard/papers/c3dd2c565d1b.html) T1 | Academic writing task | **Yes** | Writing quality is graded | – | – | 4 |
| 15 | [Song (2026)](../../dashboard/papers/edd6c12fc0b7.html) T3 | Writing a short romance story | **Yes** | Story is rated; some arms revise or select an AI draft | – | – | 18 |
| 16 | [Tseng et al. (2025)](../../dashboard/papers/1876d49d7eef.html) T2 | Case report writing | **Yes** | Report is graded; also involves clinical reasoning | – | – | 2 |
| 17 | [Yang et al. (2026)](../../dashboard/papers/e71a3b81e5de.html) T1 | Medical record writing | **Yes** | Records are scored, partly on diagnostic content | – | – | 5 |
| 18 | [Zhang (2025)](../../dashboard/papers/2e959fec8acd.html) T1 | Academic writing task | **Yes** | Essay quality is graded | – | – | 6 |
| 19 | [Appel et al. (2026)](../../dashboard/papers/a57bcd6a998d.html) T1 | Lesson preparation tasks | **Partly** | Only the course mail is clearly prose; the rest is quiz and exercises | Mixed work | – | 7 |
| 20 | [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T1 | Sample 1 Title generation | **Partly** | A few words, judged on creativity | Ideation | – | 4 |
| 21 | [Borwankar et al. (2026)](../../dashboard/papers/9dcb74e22d4e.html) T2 | Posting and commenting on national subreddits | **Partly** | Text is measured, but so is forum activity | Unclear | – | 3 |
| 22 | [Britten (2024)](../../dashboard/papers/c73ea9ccc547.html) T1 | Creative tasks | **Partly** | Brainstorming plus persuasive writing; a "News" item | Mixed work | – | 2 |
| 23 | [Gürlek & Diwas Singh (2026)](../../dashboard/papers/b27d8359b676.html) T1 | Outpatient clinical documentation | **Partly** | AI scribe; outcomes are note time and billing, not text | Needs a rule (scribes) | – | 2 |
| 24 | [Kim & Moon (2025)](../../dashboard/papers/7d14a7044844.html) T1 | Reading and writing task | **Partly** | Comprehension questions plus a formal email | Mixed work | – | 2 |
| 25 | [Logg et al. (2026)](../../dashboard/papers/973b1a36d094.html) T1 | Podcast Pitch Generation | **Partly** | 200-250 words, but the product is an idea | Ideation or Persuasion | Persuasion | 4 |
| 26 | [Lukac et al. (2025)](../../dashboard/papers/9c6cbe69fcb0.html) T1 | Clinical Practice with Ambient AI Scribes | **Partly** | AI scribe; physician edits the draft; note time and burnout measured | Needs a rule (scribes) | Summarizing | 10 |
| 27 | [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T1 | Vignette 1 - The SALUTE report | **Partly** | Report from given facts, scored for accuracy | Summarizing | – | 4 |
| 28 | [Pearlman et al. (2025)](../../dashboard/papers/4b2d880d5b57.html) T1 | Ambulatory clinical encounters and EHR documentation | **Partly** | AI scribe; only time and visit counts measured | Needs a rule (scribes) | Summarizing | 3 |
| 29 | [Waken et al. (2026)](../../dashboard/papers/7bded40500ba.html) T1 | Primary care patient encounters documentation | **Partly** | AI scribe; time, note length and billing measured | Needs a rule (scribes) | – | 2 |
| 30 | [Zhang et al. (2024)](../../dashboard/papers/35833df7f49b.html) T1 | Video title generation | **Partly** | Very short text; many outcomes are views and sharing | Summarizing? | Summarizing | 5 |
| 31 | [Baum et al. (2024)](../../dashboard/papers/edb4f164dc5c.html) T1 | Intake Administration | **No** | Matching services and filling forms; only time measured | Unclear (admin work) | Other | 1 |
| 32 | [Borwankar et al. (2026)](../../dashboard/papers/9dcb74e22d4e.html) T3 | Answering a question on a Q&A forum in a scenario | **No** | Participants only imagine answering; intentions measured | Not a task | Other | 1 |
| 33 | [Glave et al. (2026)](../../dashboard/papers/eac6d9001211.html) T4 | Endline survey prompt skills test | **No** | Skills test without AI; no outcomes listed | Not a task | Editing | 0 |
| 34 | [Koo (2025)](../../dashboard/papers/529b03f6941d.html) T1 | Generating responses to business issues | **No** | The AI writes and people only rate; no human task | Not a task | – | 0 |
| 35 | [Purcell et al. (2025)](../../dashboard/papers/fac6e429222c.html) T3 | Linguistic Analysis | **No** | Text analysis of the trust-game messages from T1 and T2 | Persuasion | Persuasion | 3 |
| 36 | [Yu et al. (2025)](../../dashboard/papers/14a74f8e91de.html) T1 | Upwork freelance work | **No** | Writing-related jobs, but outcomes are bids, hires and earnings | Unclear (job search) | – | 5 |
| 37 | [Zhang et al. (2026)](../../dashboard/papers/0127d35cdad2.html) T2 | Content creation and posting on Weibo | **No** | Counts posts, including videos | Unclear (content creation) | Other | 1 |
| 38 | [Zhou et al. (2026)](../../dashboard/papers/72702679e38c.html) T1 | Academic publications | **No** | Whole research output: number, quality and similarity of papers | Unclear (research) | – | 3 |

### Findings

- **AI scribes need a rule.** Four studies (Gürlek, Lukac, Pearlman, Waken) are Writing because `labeling/rules.md` says writing a medical note is writing. The definition says "from scratch", and scribes condense a conversation into a draft.
- **The label often follows the setting.** Upwork, Weibo and academic publishing involve text, but the outcomes are bids and earnings, post counts, and publications.
- **Four entries are not tasks or not separate tasks:** imagined answers (Borwankar T3), a skills test (Glave T4), AI-only output (Koo T1) and a text analysis of another task (Purcell T3).
- **Other votes are a useful warning sign.** All 9 tasks with one are Partly or No. They miss the other 11 weak cases.
- **Double count.** Britten (2024) is a news item on the consultant study of Dell’Acqua et al. (2026); see "Repeated experiments".

## Ideation (31 tasks)

| # | Study | Task | Fits? | Short assessment | Better fit | Other vote | Headline estimates |
|--:|---|---|---|---|---|---|--:|
| 1 | [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T2 | Sample 1 Design solutions | **Yes** | Design solution for stair access, rated for creativity | – | – | 2 |
| 2 | [Benke et al. (2023)](../../dashboard/papers/2859377fc5f7.html) T1 | Travel case idea generation | **Yes** | Product ideas for travel cases; quality and number measured | – | – | 9 |
| 3 | [Dai & Swol (2026)](../../dashboard/papers/f4bc4448815e.html) T1 | SOAR Brainstorming Task | **Yes** | Brainstorming; number, originality and feasibility measured | – | – | 8 |
| 4 | [Dell’Acqua et al. (2026)](../../dashboard/papers/d6cd15e311eb.html) T1 | New product development workshop | **Yes** | New product ideas, then one selected and developed | – | – | 11 |
| 5 | [Huang et al. (2026)](../../dashboard/papers/a2b5575a20df.html) T1 | Product-design task | **Yes** | Idea search, selection and review; same experiment as the other Huang paper | – | – | 32 |
| 6 | [Huang et al. (2026)](../../dashboard/papers/b63d14fecce9.html) T1 | 40-minute online product-design task | **Yes** | Idea search, selection and review; same experiment as the other Huang paper | – | – | 19 |
| 7 | [Lai et al. (2026)](../../dashboard/papers/409d732b51ea.html) T1 | Alternate Uses Task (AUT) | **Yes** | New uses for everyday objects | – | – | 4 |
| 8 | [Maier et al. (2026)](../../dashboard/papers/21a66e7a8bf8.html) T1 | Alternative Uses Test (AUT) | **Yes** | New uses for vehicle features | – | – | 17 |
| 9 | [Maier et al. (2026)](../../dashboard/papers/21a66e7a8bf8.html) T2 | Product ideation task | **Yes** | Product ideas for students | – | – | 17 |
| 10 | [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T1 | Generating ideas for using paper clips, water bottles, and… | **Yes** | Idea generation; re-analysis, only idea diversity measured | – | – | 1 |
| 11 | [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T2 | Repurposing a tennis racket and garden hose | **Yes** | Same re-analysis | – | – | 2 |
| 12 | [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T3 | Creating a toy for a 7-year-old child using a paper bag, a… | **Yes** | Same re-analysis | – | – | 2 |
| 13 | [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T4 | Generating creative designs for a dining table | **Yes** | Same re-analysis | – | – | 1 |
| 14 | [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T5 | Generating creative gifts for a teenage girl | **Yes** | Same re-analysis | – | – | 2 |
| 15 | [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T6 | Repurposing a flashlight and hair spray | **Yes** | Same re-analysis | – | – | 2 |
| 16 | [Park (2026)](../../dashboard/papers/2302b8237300.html) T1 | Open-ended innovation challenge | **Yes** | Open innovation challenge; novelty and feasibility rated | – | – | 4 |
| 17 | [Zhou et al. (2026)](../../dashboard/papers/72702679e38c.html) T2 | Alternative Uses Task (AUT) | **Yes** | New uses for everyday objects | – | – | 2 |
| 18 | [Zhou et al. (2026)](../../dashboard/papers/72702679e38c.html) T3 | Problem-solving tasks | **Yes** | Novel solutions (e.g. SmartBike features), rated for creativity | – | Problem solving | 2 |
| 19 | [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T1 | Creative picture generation tasks | **Yes** | Idea for a picture, graded for creativity | – | – | 4 |
| 20 | [Camuffo et al. (2026)](../../dashboard/papers/ce7647cb221f.html) T1 | Food waste strategy challenge | **Partly** | Develops and refines a startup strategy; theory quality rated | Problem solving? | – | 5 |
| 21 | [Catta-Preta et al. (2025)](../../dashboard/papers/345a22429fbc.html) T1 | Innovation technique application in pilot projects | **Partly** | Applies innovation methods in 28 projects; no idea outcomes listed | Mixed work | – | 3 |
| 22 | [Corgnet et al. (2026)](../../dashboard/papers/8f275deb6b1c.html) T1 | Collaborative book cover creation | **Partly** | Book title and cover concept, rated for quality; most outcomes are motivation | Ideation or Writing | Writing | 3 |
| 23 | [Dell’Acqua et al. (2026)](../../dashboard/papers/43d60f4bf29e.html) T1 | Conceptualizing a footwear idea for niche markets and… | **Partly** | 18 subtasks: creativity, analysis, persuasion and writing | Mixed work | – | 6 |
| 24 | [Dong & Yakura (2026)](../../dashboard/papers/8c2285b2fd39.html) T1 | Creative metaphor generation | **Partly** | One metaphor plus explanation; creative language | Writing | Writing | 6 |
| 25 | [Lee et al. (2026)](../../dashboard/papers/0bac22a3ad1e.html) T2 | Creative task | **Partly** | Promotional proposal and advertising tagline | Writing or Persuasion | – | 2 |
| 26 | [Mei et al. (2025)](../../dashboard/papers/baeee8aad587.html) T1 | Creative writing task | **Partly** | 100-word piece, judged on creativity and writing | Writing | Writing | 3 |
| 27 | [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T3 | Vignette 3 - Reducing insurgency control | **Partly** | Ideas for six given problems, but scored for accuracy | Problem solving | – | 3 |
| 28 | [Sun et al. (2025)](../../dashboard/papers/6df65e1380c5.html) T1 | General work and creative problem solving task | **Partly** | A week of regular work plus one idea question | Mixed work | – | 3 |
| 29 | [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T4 | Divergent Association Task | **No** | Creativity test: ten unrelated nouns, no ideas | Not a work task | – | 0 |
| 30 | [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T5 | Modified Divergent Association Task | **No** | Creativity test: one dissimilar word | Not a work task | – | 2 |
| 31 | [Villarreal et al. (2026)](../../dashboard/papers/b2f845cc3b6c.html) T1 | Experiment task | **Cannot tell** | PDF text was garbled; task and outcome names are unreadable | Re-extract | – | 7 |

### Findings

- **Villarreal et al. (2026) should be re-extracted.** The PDF text was garbled, so the task, 10 outcome names and all 37 measures are unreadable. None of its 37 result rows has an effect value, but it still counts as a task and carries 7 headline estimates.
- **The two Huang et al. (2026) papers report one experiment** (see the next section). Together they carry 51 of the 184 headline estimates.
- **Nave et al. (2024) is one re-analysis counted as 6 tasks.** All six measure only idea diversity.
- **Four weak cases are mixed or general work:** Catta-Preta, Dell'Acqua (footwear), Sun, and possibly Camuffo, whose task is strategy development.
- **Three weak cases are closer to Writing or Persuasion:** Dong & Yakura, Mei and Lee. Corgnet sits between Ideation and Writing.
- **Two entries are creativity tests** (Zhu & Zou T4 and T5) rather than idea generation.
- **Other votes say less here.** Only 4 tasks have one: 3 are Partly and 1 is Yes.

### Are the two Huang papers duplicates?

Same experiment, two different papers. "Too Late to Prune" (SSRN, `a2b5575a20df`) and "The value of generative AI in creative teams..." (PsyArXiv, `b63d14fecce9`).

| | Too Late to Prune | The value of generative AI... |
|---|---|---|
| Authors | Huang, Yu, Chen, Zhou | Huang, Yu, Chen, Zhou |
| Sample | 148 three-person teams, 444 people | 148 three-person teams, 444 people |
| Teams per condition, C4/C1/C2/C3/C5 | 29/30/30/30/29 | 29/30/30/30/29 |
| Task | Product design: 15 + 15 + 10 minutes | Product design: 15 + 15 + 10 minutes |
| AI model | DeepSeek V3 | DeepSeek V3 |
| Pay | 45 RMB, up to 50 RMB bonus for the top 10 teams | 45 RMB, up to 50 RMB bonus for the top 10 teams |
| Raters | 4 blind human raters, 1-7 scale | 4 human raters, 1-7 scale |
| Mean creativity, C4/C1/C2/C3/C5 | 4.39 / 4.88 / 4.52 / 4.87 / 4.71 | 4.35 / 4.86 / 4.51 / 4.81 / 4.64 |
| Preregistered | Yes (no number extracted) | Yes (AsPredicted #275284) |

The creativity means differ slightly, probably because the second paper calibrates the ratings. The first paper has 268 result rows and the second 104.

Not confirmed: neither paper, in the text we hold, says its data come from the same experiment as the other. The full papers could not be opened (SSRN refused access; the OSF page showed no paper text).

## Programming (28 tasks)

| # | Study | Task | Fits? | Short assessment | Better fit | Other vote | Headline estimates |
|--:|---|---|---|---|---|---|--:|
| 1 | [Bassner et al. (2026)](../../dashboard/papers/363e8f38029b.html) T1 | Divide and Conquer concurrent programming exercise | **Yes** | Auto-graded Java exercise | – | – | 8 |
| 2 | [Bonabi et al. (2025)](../../dashboard/papers/51a593bef68f.html) T1 | Collaborative open-source software development on GitHub | **Yes** | GitHub work; also measures reviews, discussion and languages used | – | – | 2 |
| 3 | [Cui et al. (2024)](../../dashboard/papers/3cd43a897d0a.html) T1 | Software development at Microsoft | **Yes** | Software work at Microsoft; earlier report of Cui (2026) T1 | – | – | 2 |
| 4 | [Cui et al. (2024)](../../dashboard/papers/3cd43a897d0a.html) T2 | Software development at Accenture | **Yes** | Software work at Accenture; earlier report of Cui (2026) T2 | – | – | 2 |
| 5 | [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T1 | Building a wide range of software | **Yes** | Microsoft experiment; pull requests, commits, builds | – | – | 3 |
| 6 | [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T2 | Resolving client issues and providing support | **Yes** | Accenture experiment; task name does not match the description | – | – | 3 |
| 7 | [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T3 | Writing firmware and factory automation software | **Yes** | Third company experiment; pull requests | – | – | 1 |
| 8 | [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T4 | Software development tasks | **Yes** | Pooled average of T1-T3, not a separate task | – | – | 2 |
| 9 | [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T5 | Resolving client issues and providing support | **Yes** | Abandoned Accenture experiment; task name does not match | – | – | 2 |
| 10 | [Das et al. (2025)](../../dashboard/papers/4e73cdfc0dea.html) T1 | Vector Project | **Yes** | Students write a Python program; scored | – | – | 1 |
| 11 | [Gambacorta et al. (2026)](../../dashboard/papers/92a1197547e2.html) T1 | Software development coding | **Yes** | Programmers at work; lines of code measured | – | – | 8 |
| 12 | [Kreitmeir & Raschky (2023)](../../dashboard/papers/dc77e76459a1.html) T1 | GitHub Developer Output | **Yes** | GitHub output around the Italian ban | – | – | 1 |
| 13 | [Kreitmeir & Raschky (2024)](../../dashboard/papers/6e50e8745e1b.html) T1 | GitHub User-Level Analysis | **Yes** | GitHub output by user, same ban as Kreitmeir & Raschky (2023) | – | – | 3 |
| 14 | [Kreitmeir & Raschky (2024)](../../dashboard/papers/6e50e8745e1b.html) T2 | GitHub Repository-User-Level Analysis | **Yes** | Subset of T1 users, by repository | – | – | 3 |
| 15 | [Magalhães (2024)](../../dashboard/papers/7642112c2ede.html) T1 | Software development activity on GitHub | **Yes** | GitHub activity around the same ban; also measures collaboration | – | – | 3 |
| 16 | [Ragkhitwetsagul et al. (2025)](../../dashboard/papers/0e925a5517f8.html) T1 | Software development on GitHub | **Yes** | Pull requests, tests and code review | – | – | 6 |
| 17 | [Shan et al. (2026)](../../dashboard/papers/bb94af97ef02.html) T1 | Number of user stories they complete each week | **Yes** | Developers at work; user stories completed | – | – | 1 |
| 18 | [Shan et al. (2026)](../../dashboard/papers/bb94af97ef02.html) T2 | Complete five commonly used coding tasks | **Yes** | Five coding tasks; number and correctness | – | – | 12 |
| 19 | [Shan et al. (2026)](../../dashboard/papers/bb94af97ef02.html) T4 | Five more complex coding tasks from the APPS dataset | **Yes** | Five harder coding tasks; code quality measured | – | – | 2 |
| 20 | [Wiles et al. (2024)](../../dashboard/papers/af044e33a478.html) T1 | Coding task | **Yes** | Python code to clean and query data; overlaps Data analysis | – | – | 4 |
| 21 | [Borwankar et al. (2026)](../../dashboard/papers/9dcb74e22d4e.html) T1 | Posting programming questions and answers | **Partly** | Questions and answers on programming; the text is measured, not code | Unclear (forum answers) | Problem solving | 4 |
| 22 | [Hoffmann et al. (2024)](../../dashboard/papers/70c9a88df035.html) T1 | Open source software development | **Partly** | GitHub work, but outcomes are time shares, AI use and exploration | Unclear (task mix) | – | 6 |
| 23 | [Hoffmann et al. (2024)](../../dashboard/papers/70c9a88df035.html) T2 | Student open source software development | **Partly** | Same for students; only time shares | Unclear (task mix) | – | 1 |
| 24 | [Kim & Moon (2025)](../../dashboard/papers/7d14a7044844.html) T3 | Computational thinking task | **Partly** | Algorithms in plain language and pseudo-code | Problem solving | Problem solving | 2 |
| 25 | [Lai et al. (2025)](../../dashboard/papers/9a7a19a1d253.html) T3 | Classroom experiment | **Partly** | Weekly coding and memo assignments plus a project | Mixed work | – | 12 |
| 26 | [Shan & Qiu (2026)](../../dashboard/papers/0fbed6566882.html) T1 | Voluntary knowledge contribution on Stack Overflow | **Partly** | Stack Overflow answers; number, length and readability measured | Unclear (forum answers) | – | 2 |
| 27 | [仇 (2025)](../../dashboard/papers/19c9c16cc882.html) T3 | University A pilot project | **Partly** | Optimising a face-recognition system; no code outcome | Problem solving | Problem solving | 2 |
| 28 | [Shan et al. (2026)](../../dashboard/papers/bb94af97ef02.html) T3 | Regular GenAI usage in the workplace and self-assessed… | **No** | Survey on own code quality; no task performed | Not a task | – | 1 |

### Findings

- **One experiment in two papers again.** Cui (2024) T1 and T2 are the Microsoft (from Sept 2022) and Accenture (from July 2023) experiments of Cui (2026), with the same six authors. Cui (2026) T4 pools its own T1-T3. Together these three entries carry 6 headline estimates.
- **Two task names do not match.** Cui (2026) T2 and T5 are called "resolving client issues and providing support", but both describe software developers using Copilot.
- **Kreitmeir & Raschky (2023) and (2024) use the same GitHub setting and ban** but report different samples (8,193 and 36,358) and outcomes for GitHub. Their VPN and Tor results are identical, though (see "Repeated experiments").
- **Forum answers have no home.** Borwankar T1 and Shan & Qiu are Programming, Borwankar T2 is Writing, and Song's Stack Overflow task is Other.
- **Other votes:** 3 tasks have one, all rated Partly.

## Problem solving & reasoning (20 tasks)

| # | Study | Task | Fits? | Short assessment | Better fit | Other vote | Headline estimates |
|--:|---|---|---|---|---|---|--:|
| 1 | [Cruces et al. (2026)](../../dashboard/papers/4c7d93af3d88.html) T1 | Business problem-solving task | **Yes** | Diagnose a work problem and propose a fix; matches the rule example | – | Advising | 6 |
| 2 | [Kim & Moon (2025)](../../dashboard/papers/7d14a7044844.html) T2 | Mathematical problem-solving task | **Yes** | Maths questions | – | – | 1 |
| 3 | [Lee et al. (2026)](../../dashboard/papers/0bac22a3ad1e.html) T1 | Analytical tasks | **Yes** | Short report on causes and solutions; analysis is the product | – | – | 6 |
| 4 | [Levels et al. (2025)](../../dashboard/papers/9b7be4a75ae7.html) T1 | Clinical reasoning patient vignettes in Indonesia | **Yes** | Clinical vignettes; diagnosis, investigation and management scored | – | Advising | 1 |
| 5 | [Levels et al. (2025)](../../dashboard/papers/9b7be4a75ae7.html) T2 | Clinical reasoning patient vignettes in Kenya | **Yes** | Same vignettes task, Kenya | – | Advising | 1 |
| 6 | [Levels et al. (2025)](../../dashboard/papers/9b7be4a75ae7.html) T3 | Clinical reasoning patient vignettes in the Netherlands | **Yes** | Same vignettes task, Netherlands | – | – | 1 |
| 7 | [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T4 | Vignette 4 - A kiss on the cheek | **Yes** | Choose the right reaction; scored for accuracy | – | – | 4 |
| 8 | [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T5 | Vignette 5 - The dubious bag pack | **Yes** | Choose the right reaction; scored for accuracy | – | – | 3 |
| 9 | [Rounding et al. (2026)](../../dashboard/papers/a3204a47fc83.html) T1 | Clinical vignettes (Indonesia) | **Yes** | Clinical vignettes; same trial as Levels | – | Advising | 3 |
| 10 | [Rounding et al. (2026)](../../dashboard/papers/a3204a47fc83.html) T2 | Clinical vignettes (Kenya) | **Yes** | Same trial, Kenya | – | Advising | 3 |
| 11 | [Rounding et al. (2026)](../../dashboard/papers/a3204a47fc83.html) T3 | Clinical vignettes (Netherlands) | **Yes** | Same trial, Netherlands | – | Advising | 3 |
| 12 | [Rounding et al. (2026)](../../dashboard/papers/a3204a47fc83.html) T4 | Clinical vignettes (Pooled cross-country) | **Yes** | Pooled countries, not a separate task | – | Advising | 0 |
| 13 | [Yan (2026)](../../dashboard/papers/6b9ee0a310d1.html) T1 | Scenario-based pedagogical judgment | **Yes** | Classroom scenarios with an answer key; close to Evaluation & selection | – | – | 8 |
| 14 | [Bjerkan-Wade (2025)](../../dashboard/papers/97ec52b42321.html) T2 | Cross-Border Comprehension Experiment | **Partly** | Interpreting administrative and cultural texts; comprehension | Unclear (comprehension) | Other | 1 |
| 15 | [Dell’Acqua et al. (2026)](../../dashboard/papers/43d60f4bf29e.html) T2 | Business problem-solving tasks using quantitative data,… | **Partly** | Consulting case with a recommendation; correctness scored | Advising | Advising | 6 |
| 16 | [Haslberger et al. (2023)](../../dashboard/papers/ee6810ace4d8.html) T3 | Answer questions about a complex text | **Partly** | Reading comprehension questions | Unclear (comprehension) | – | 4 |
| 17 | [Li et al. (2024)](../../dashboard/papers/edf2b6415e44.html) T2 | Two tasks involving realistic business problem-solving… | **Partly** | Crisis response plus marketing campaign; novelty and usefulness rated | Ideation or Mixed work | Ideation | 7 |
| 18 | [Liang et al. (2026)](../../dashboard/papers/7108d476cb49.html) T1 | Oncology clerkship case discussions and works | **Partly** | Case reports, treatment plans and health education pieces | Mixed work | Advising | 2 |
| 19 | [Zhang & Yu (2025)](../../dashboard/papers/499174a73572.html) T1 | Traffic management task | **Partly** | Traffic cases; outcomes are adaptability and creativity, not the cases | Classification? | – | 1 |
| 20 | Zhang et al. (2026) T1 | Traffic accident handling and traffic violation processing | **Partly** | Traffic cases; same experiment as Zhang & Yu (2025) | Classification? | Classification | 2 |

### Findings

- **The boundary with Advising is unclear.** The taxonomy gives "a treatment plan" and "a consulting recommendation" as Advising, while `taxonomy.py` gives analysing a complaint as Problem solving. Clinical vignettes and business cases fit both.
- **The same trial gets two labels.** The physician vignettes are Problem solving in Levels (2025) and Rounding (2026, ILO) but Advising in Rounding (2026, npj).
- **Reading comprehension has no home.** Haslberger T3 and Bjerkan-Wade T2 are Problem solving, Kim & Moon T1 is Writing and Tailor T1 is Other.
- **Mustață's five vignettes get four labels:** Writing, Summarizing, Ideation and Problem solving (twice).
- **Other votes do not flag weak cases here.** 12 of 20 tasks have one, 7 of them rated Yes; most are the Advising question.
- **Two studies have no page on the dashboard:** Zhang et al. (2026, `3774fb533286`) and Bi et al. (2026, `6373bb8fdd1e`).

## Smaller labels (14 labels, 54 tasks)

| Label | Tasks | Yes | Partly | No |
|---|--:|--:|--:|--:|
| Advising & recommending | 4 | 3 | 0 | 1 |
| Classification & detection | 5 | 5 | 0 | 0 |
| Customer interaction | 4 | 3 | 1 | 0 |
| Data analysis | 3 | 2 | 1 | 0 |
| Editing & feedback | 3 | 2 | 0 | 1 |
| Evaluation & selection | 7 | 4 | 1 | 2 |
| Forecasting | 8 | 3 | 2 | 3 |
| Information search | 2 | 1 | 0 | 1 |
| Persuasion & negotiation | 6 | 2 | 3 | 1 |
| Physical & manual | 1 | 1 | 0 | 0 |
| Planning & scheduling | 4 | 4 | 0 | 0 |
| Summarizing & synthesis | 2 | 1 | 1 | 0 |
| Translation | 4 | 3 | 0 | 1 |
| Visual design | 1 | 1 | 0 | 0 |

| # | Label | Study | Task | Fits? | Short assessment | Better fit | Other vote | Headline estimates |
|--:|---|---|---|---|---|---|---|--:|
| 1 | Advising & recommending | [Rounding et al. (2026)](../../dashboard/papers/1637600cacb0.html) T1 | Clinical Vignettes Assessment | **Yes** | Clinical vignettes; same trial as the Problem solving entries | – | Problem solving | 6 |
| 2 | Advising & recommending | [Wang et al. (2026)](../../dashboard/papers/e256115cf988.html) T1 | Providing medical consultations on an online healthcare… | **Yes** | Online medical consultations; only volume measured | – | – | 1 |
| 3 | Advising & recommending | [Wang et al. (2026)](../../dashboard/papers/e256115cf988.html) T2 | Expanded sample analysis across six specialties | **Yes** | Same, more specialties | – | – | 1 |
| 4 | Advising & recommending | [Baum et al. (2024)](../../dashboard/papers/edb4f164dc5c.html) T2 | Community-Based Early Intervention | **No** | Community care programme; outcomes are hospital visits | Not a task | Other | 1 |
| 5 | Classification & detection | [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T4 | Transaction-Level Human-AI Interaction | **Yes** | Accountants revise AI transaction categories | – | – | 1 |
| 6 | Classification & detection | [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T6 | Framed Field Experiment | **Yes** | Classify transactions; accuracy and time | – | – | 3 |
| 7 | Classification & detection | [Farmer & Ho (2026)](../../dashboard/papers/3357dbbc74ac.html) T1 | Sentiment Analysis Task | **Yes** | Judge review sentiment | – | – | 0 |
| 8 | Classification & detection | [Farmer & Ho (2026)](../../dashboard/papers/3357dbbc74ac.html) T2 | Geography Guessing Task | **Yes** | Guess the continent from a photo | – | – | 2 |
| 9 | Classification & detection | [Lai et al. (2025)](../../dashboard/papers/9a7a19a1d253.html) T1 | Fact-checking experiment | **Yes** | Judge whether headlines are true | – | – | 36 |
| 10 | Customer interaction | [Brynjolfsson et al. (2025)](../../dashboard/papers/19c6bc80b34f.html) T1 | Customer Support Chats | **Yes** | Customer support chats | – | – | 6 |
| 11 | Customer interaction | [Chavan et al. (2025)](../../dashboard/papers/75479789327d.html) T1 | Customer support chat | **Yes** | Same study as Brynjolfsson, different authors (see Repeated experiments) | – | – | 2 |
| 12 | Customer interaction | [Wang et al. (2026)](../../dashboard/papers/0d428ee367ef.html) T1 | Customer service chat resolution | **Yes** | Customer service chats, some supervised AI chats | – | – | 3 |
| 13 | Customer interaction | [Fadi (2026)](../../dashboard/papers/8f5f0d2e244d.html) T1 | Insurance service management | **Partly** | Full role of insurance sales managers; contracts and requests | Mixed work | Persuasion | 4 |
| 14 | Data analysis | [Britten (2024)](../../dashboard/papers/c73ea9ccc547.html) T2 | Analytical tasks | **Yes** | Interpreting spreadsheets; news report of Dell’Acqua | – | – | 2 |
| 15 | Data analysis | [Sachdeva & Dennis (2026)](../../dashboard/papers/f17ee25ae843.html) T1 | Excel-based DSS creation | **Yes** | Excel calculations and data parsing | – | – | 5 |
| 16 | Data analysis | [Wiles et al. (2024)](../../dashboard/papers/af044e33a478.html) T2 | Statistical understanding task | **Partly** | Checking statistical output plus probability questions | Problem solving | Problem solving | 4 |
| 17 | Editing & feedback | [Haslberger et al. (2023)](../../dashboard/papers/ee6810ace4d8.html) T1 | Improve an email addressing a hypothetical workplace dispute | **Yes** | Improve a given email | – | – | 4 |
| 18 | Editing & feedback | [Hazra et al. (2026)](../../dashboard/papers/68d0b7631904.html) T1 | Editing scientific abstracts | **Yes** | Edit given abstracts | – | – | 12 |
| 19 | Editing & feedback | [Hao (2026)](../../dashboard/papers/b735897a5d58.html) T2 | Professional writing error correction benchmark | **No** | Model benchmark; no human task | Not a task | – | 0 |
| 20 | Evaluation & selection | [Alsobay et al. (2026)](../../dashboard/papers/0281d68636ec.html) T1 | Hidden profile task | **Yes** | Group chooses one of three cities | – | Problem solving | 13 |
| 21 | Evaluation & selection | [Cheng (2025)](../../dashboard/papers/37e8d8fd459d.html) T3 | Grading translations using automated scoring | **Yes** | Instructors grade translations; only workload reported | – | – | 0 |
| 22 | Evaluation & selection | [Haslberger et al. (2023)](../../dashboard/papers/ee6810ace4d8.html) T2 | Evaluate the persuasiveness of two texts presenting… | **Yes** | Judge which of two texts is more persuasive | – | – | 4 |
| 23 | Evaluation & selection | [Lai et al. (2025)](../../dashboard/papers/9a7a19a1d253.html) T2 | Stock investment experiment | **Yes** | Choose an investment portfolio; matches the definition example | – | – | 52 |
| 24 | Evaluation & selection | [Maisch et al. (2026)](../../dashboard/papers/d553d54e8c8b.html) T1 | Two HR-related work tasks | **Partly** | Task allocation plus a job advert; outcomes are work design | Mixed work | Other | 6 |
| 25 | Evaluation & selection | [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T3 | Evaluating forum posts | **No** | Readers rate the posts written in T2 | Not a separate task | – | 1 |
| 26 | Evaluation & selection | [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T5 | Evaluating forum posts on digital marketing | **No** | Readers rate the posts written in T4 | Not a separate task | – | 11 |
| 27 | Forecasting | [Efendić & Calseyde (2026)](../../dashboard/papers/46a4c264592c.html) T1 | Experiment 1 prediction task | **Yes** | Predict future events | – | – | 2 |
| 28 | Forecasting | [Efendić & Calseyde (2026)](../../dashboard/papers/46a4c264592c.html) T2 | Experiment 2 prediction task | **Yes** | Predict future events, with incentives | – | – | 2 |
| 29 | Forecasting | [Zhang et al. (2026)](../../dashboard/papers/314cd69f95f4.html) T2 | Laboratory prediction tasks based on real-world events | **Yes** | Prediction tasks in the lab | – | – | 2 |
| 30 | Forecasting | [Wiles et al. (2024)](../../dashboard/papers/af044e33a478.html) T3 | Prediction task | **Partly** | Build a predictive model for betting | Data analysis | Data analysis | 4 |
| 31 | Forecasting | [Zhang et al. (2026)](../../dashboard/papers/314cd69f95f4.html) T1 | Trading in prediction markets | **Partly** | Trading on a prediction market; mostly trading activity | Unclear (trading) | – | 2 |
| 32 | Forecasting | [Song (2026)](../../dashboard/papers/edd6c12fc0b7.html) T1 | Forecasting the outcome of prediction markets | **No** | AI-only forecasting; no human task | Not a task | – | 4 |
| 33 | Forecasting | [Song (2026)](../../dashboard/papers/edd6c12fc0b7.html) T2 | Forecasting with single vs ensemble context snapshots | **No** | AI-only forecasting; no human task | Not a task | – | 1 |
| 34 | Forecasting | [Zhang et al. (2026)](../../dashboard/papers/314cd69f95f4.html) T3 | Market-level information aggregation | **No** | Compares markets, not people doing a task | Not a task | – | 2 |
| 35 | Information search | [Kim et al. (2024)](../../dashboard/papers/d1c4da812d67.html) T1 | Medical information-seeking task | **Yes** | Find answers to medical questions | – | – | 24 |
| 36 | Information search | [Kreitmeir & Raschky (2023)](../../dashboard/papers/dc77e76459a1.html) T2 | Adaptation to ChatGPT Ban | **No** | VPN and Tor use after the ban | Not a task | – | 1 |
| 37 | Persuasion & negotiation | [Li et al. (2026)](../../dashboard/papers/2d56c30f82ea.html) T1 | Counterspeech writing | **Yes** | Counterspeech meant to persuade | – | Writing | 12 |
| 38 | Persuasion & negotiation | [Purcell et al. (2025)](../../dashboard/papers/fac6e429222c.html) T1 | Study 1 Trust Game | **Yes** | Message meant to win trust | – | Writing | 4 |
| 39 | Persuasion & negotiation | [Arsenault & Kreps (2026)](../../dashboard/papers/fe119dffd2eb.html) T1 | Mock public comment drafting | **Partly** | Public comment on a policy; outcomes include comprehension and ease | Writing | Writing | 2 |
| 40 | Persuasion & negotiation | [Purcell et al. (2025)](../../dashboard/papers/fac6e429222c.html) T2 | Study 2 Trust Game | **Partly** | Players read the messages and decide on trust | Evaluation? | Writing | 5 |
| 41 | Persuasion & negotiation | [Rhee (2026)](../../dashboard/papers/fe4646de830c.html) T1 | Implementing ideas into products, services, or processes | **Partly** | Five months of implementing ideas; buy-in is one part | Mixed work | – | 4 |
| 42 | Persuasion & negotiation | [Baum et al. (2024)](../../dashboard/papers/edb4f164dc5c.html) T4 | Patient Outreach and Engagement | **No** | Programme reach rates vs benchmarks | Not a task | Other; Customer | 2 |
| 43 | Physical & manual | [Chen et al. (2026)](../../dashboard/papers/884a095bea6c.html) T1 | Food delivery work | **Yes** | Food delivery | – | – | 6 |
| 44 | Planning & scheduling | [Colombatto et al. (2025)](../../dashboard/papers/efdb63fcc740.html) T1 | Event planning task where participants formulated plans for… | **Yes** | Event plans | – | – | 4 |
| 45 | Planning & scheduling | [Colombatto et al. (2025)](../../dashboard/papers/efdb63fcc740.html) T2 | Event planning task where participants formulated plans for… | **Yes** | Event plans, assigned advice | – | – | 3 |
| 46 | Planning & scheduling | [Logg et al. (2026)](../../dashboard/papers/973b1a36d094.html) T2 | Lesson Plan Creation | **Yes** | Lesson plan, judged | – | Writing | 16 |
| 47 | Planning & scheduling | [Tong et al. (2026)](../../dashboard/papers/fd1024b1b47b.html) T1 | Design a complete 45-min high school physics lesson on… | **Yes** | Lesson design, scored | – | – | 1 |
| 48 | Summarizing & synthesis | [González‐Rostani & Raviv (2026)](../../dashboard/papers/12a1cd676850.html) T1 | They read a brief article and then wrote a short summary in… | **Yes** | Summary of a short article | – | – | 8 |
| 49 | Summarizing & synthesis | [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T2 | Vignette 2 - Should I go by my feeling? | **Partly** | Decide if a commander should trust intuition; scored for accuracy | Problem solving | Problem solving | 3 |
| 50 | Translation | [Cheng (2025)](../../dashboard/papers/37e8d8fd459d.html) T1 | Translation of texts in a pilot vocational program | **Yes** | Translation course; also exam pass rates | – | – | 6 |
| 51 | Translation | [Merali (2024)](../../dashboard/papers/d52659b437b8.html) T1 | Five more tasks during the experiment. The tasks were all… | **Yes** | Short translations; task name is a raw quote | – | – | 4 |
| 52 | Translation | [Quan (2026)](../../dashboard/papers/6d27b84170f5.html) T1 | Collaborative English Translation | **Yes** | Group translation of a business text | – | – | 3 |
| 53 | Translation | [Cheng (2025)](../../dashboard/papers/37e8d8fd459d.html) T2 | Kazakhstan Language Service Workshop | **No** | Training workshop; outcome is employment | Not a task | – | 0 |
| 54 | Visual design | [Chen et al. (2026)](../../dashboard/papers/2928f8fe3ffd.html) T1 | Illustration based on novel excerpts | **Yes** | Illustrations for novel excerpts | – | – | 3 |

### Findings

- **10 entries are not tasks or not separate tasks:** AI-only runs (Song T1 and T2, Hao T2), rating steps for another task (Narang T3 and T5), programme or market results (Baum T2 and T4, Zhang T3), a training workshop (Cheng T2) and VPN use (Kreitmeir & Raschky 2023 T2).
- **The same measure gets different labels.** VPN and Tor use after the Italian ban is Information search in Kreitmeir & Raschky (2023) and Other in (2024). Lesson plans are Planning (Logg, Tong), Writing (Appel) and Other (仇).
- **Persuasion overlaps with Writing.** 4 of its 6 tasks have a Writing vote, although the rule says the specific label wins.
- **One paper carries a lot of weight.** Lai (2025) has 100 of the 996 headline estimates; see "Lai (2025) and AI-only comparisons".
- **Ten labels have four tasks or fewer**, so figures by label rest on very few studies there.

## Other (40 tasks)

| Group | Tasks | Headline estimates | What it needs |
|---|--:|--:|---|
| Everyday work | 9 | 46 | A new label |
| Bundle of tasks | 9 | 71 | A new label, or splitting where results are reported by task |
| Fits a label | 5 | 16 | Relabelling |
| Needs a rule | 6 | 12 | A decision on forums, comprehension, accounting outcomes or reversed designs |
| Not a task | 11 | 35 | Leaving out of the task figures |
| **Total** | **40** | **180** | |

| # | Group | Study | Task | Short assessment | Suggested home | Other vote | Headline estimates |
|--:|---|---|---|---|---|---|--:|
| 1 | Everyday work | Bi et al. (2026) T1 | Operating Airbnb listings | Running Airbnb listings; demand and description text measured | Mixed work | – | 3 |
| 2 | Everyday work | [Buechsenschuss et al. (2026)](../../dashboard/papers/7045909b98fa.html) T1 | Daily work activities and network interactions | Usual work over three months; networks and projects measured | Mixed work | – | 2 |
| 3 | Everyday work | [Chin et al. (2026)](../../dashboard/papers/9ce976eed408.html) T1 | Ambulatory clinical practice and pre-charting | Clinical practice with an AI chart summary; chart time and burnout | Mixed work (scribe rule) | Information search | 5 |
| 4 | Everyday work | [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T1 | Survey on GenAI Adoption and Perceptions | Survey on clients, hours and time use of accountants | Mixed work | – | 2 |
| 5 | Everyday work | [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T2 | Partner Firm Internal Accountant Productivity | Clients per week and time allocation of accountants | Mixed work | Classification | 2 |
| 6 | Everyday work | [Dillon et al. (2025)](../../dashboard/papers/38096ac1ca7b.html) T1 | Workers' weekly behaviors in Outlook, Teams, and Office | Microsoft 365 use: email, meetings, files | Mixed work | – | 6 |
| 7 | Everyday work | [Dillon et al. (2025)](../../dashboard/papers/2eef8259dbde.html) T1 | Routine knowledge work in Microsoft Office applications | Microsoft 365 use: email and meeting time | Mixed work | – | 1 |
| 8 | Everyday work | [Glave et al. (2026)](../../dashboard/papers/eac6d9001211.html) T2 | Time allocation on professional tasks | Time on seven teaching activities, self-reported | Mixed work | – | 14 |
| 9 | Everyday work | [Yu et al. (2026)](../../dashboard/papers/86a666357ac1.html) T1 | Workplace application use | Microsoft 365 use: action counts | Mixed work | – | 11 |
| 10 | Bundle of tasks | [Bjerkan-Wade (2025)](../../dashboard/papers/97ec52b42321.html) T1 | Professional Tasks Experiment | Email, creative and data tasks; also scored separately | Mixed work, or split | – | 4 |
| 11 | Bundle of tasks | [Dondapati (2026)](../../dashboard/papers/2e9dc89ab492.html) T1 | AI-assisted knowledge work and independent skill assessments | Consulting, coding and academic writing pooled | Mixed work | – | 15 |
| 12 | Bundle of tasks | [Li et al. (2024)](../../dashboard/papers/1942be59817d.html) T1 | Content generation and strategy development | Article plus strategy, pooled | Mixed work | Writing; Advising | 11 |
| 13 | Bundle of tasks | [Li et al. (2024)](../../dashboard/papers/edf2b6415e44.html) T1 | Four professional tasks | Four professional tasks, pooled | Mixed work | – | 3 |
| 14 | Bundle of tasks | [Merali (2025)](../../dashboard/papers/9505d2b709f9.html) T1 | Professional workflow tasks | Management, consulting and data work; results by profession too | Mixed work, or split | – | 4 |
| 15 | Bundle of tasks | [Yu et al. (2026)](../../dashboard/papers/ad557585ae81.html) T1 | Completion of cognitive tasks | 24 small cognitive tasks in four categories | Mixed work | – | 2 |
| 16 | Bundle of tasks | [Yu et al. (2026)](../../dashboard/papers/89dcd5fda052.html) T1 | Simple Cognitive Tasks | 24 small cognitive tasks; results by category too | Mixed work, or split | – | 15 |
| 17 | Bundle of tasks | [Yu et al. (2026)](../../dashboard/papers/89dcd5fda052.html) T2 | Exposure and Subsequent Choice | Same task pool; mainly whether people choose AI | Mixed work | – | 14 |
| 18 | Bundle of tasks | [仇 (2025)](../../dashboard/papers/19c9c16cc882.html) T1 | Introduction to Information Technology course | Course projects; system building and fault finding | Mixed work | Problem solving; Programming | 3 |
| 19 | Fits a label | [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T5 | Sample 4 Naturalistic chats | Creative chats from a public corpus; creativity rated | Ideation or Writing | Writing | 3 |
| 20 | Fits a label | [Cunningham et al. (2026)](../../dashboard/papers/a39e5de02f82.html) T1 | Beer Game with chat-based AI advisor | Order quantities over time in a supply chain game | Planning | – | 3 |
| 21 | Fits a label | [Cunningham et al. (2026)](../../dashboard/papers/a39e5de02f82.html) T2 | Beer Game with embedded order recommendations | Same game with embedded recommendations | Planning | – | 4 |
| 22 | Fits a label | [Ju & Aral (2025)](../../dashboard/papers/23362b2f0f92.html) T1 | Ad Creation Task | Display ads with text and image; clicks measured | Persuasion | Persuasion | 5 |
| 23 | Fits a label | [仇 (2025)](../../dashboard/papers/19c9c16cc882.html) T2 | Teacher course preparation | Lesson preparation, as Logg and Tong | Planning | – | 1 |
| 24 | Needs a rule | [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T3 | SME Client Financial Reporting | Client firms’ bookkeeping; firm-level reporting quality | Accounting; firm-level outcome | – | 2 |
| 25 | Needs a rule | [Song (2026)](../../dashboard/papers/edd6c12fc0b7.html) T4 | Stack Overflow Participation | Stack Overflow questions and answers; number and length | Forum rule | Programming | 2 |
| 26 | Needs a rule | [Tailor et al. (2024)](../../dashboard/papers/46a3e819c691.html) T1 | Non-ophthalmology provider comprehension of clinical notes | Reading clinical notes; self-rated understanding | Comprehension rule | – | 2 |
| 27 | Needs a rule | [Yongjun et al. (2026)](../../dashboard/papers/c0fbc23e20bc.html) T1 | Posting works and interactions on Hacker News | Posting IT works on Hacker News; number, upvotes, novelty | Forum rule | Programming | 5 |
| 28 | Needs a rule | [Zhang et al. (2026)](../../dashboard/papers/0127d35cdad2.html) T1 | Commenting on posts from the same influencer | Reversed design: the AI replies in place of the influencer; user comments counted | Label the replaced work (replying) | Writing | 1 |
| 29 | Needs a rule | [Zhang et al. (2026)](../../dashboard/papers/0127d35cdad2.html) T3 | Commenting on posts from the same influencer | Replication of T1 with later adopters | As T1 | Writing | 0 |
| 30 | Not a task | [Baum et al. (2024)](../../dashboard/papers/edb4f164dc5c.html) T3 | Quality Metric Improvement | Programme quality metrics of a patient population | Not a task | Advising | 1 |
| 31 | Not a task | [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T5 | Task-Level AI Utilization | How much accountants use the AI; AI accuracy | Not a task (AI use) | Classification | 5 |
| 32 | Not a task | [Glave et al. (2026)](../../dashboard/papers/eac6d9001211.html) T1 | AI adoption and usage | Training take-up and Copilot use | Not a task (AI use) | – | 14 |
| 33 | Not a task | [Glave et al. (2026)](../../dashboard/papers/eac6d9001211.html) T3 | Beliefs about AI equity | Beliefs about AI and willingness to pay | Not a task (survey) | – | 7 |
| 34 | Not a task | [Kreitmeir & Raschky (2024)](../../dashboard/papers/6e50e8745e1b.html) T3 | Country-level VPN and TOR usage | VPN and Tor use after the ban | Not a task | Information search | 1 |
| 35 | Not a task | [Tailor et al. (2024)](../../dashboard/papers/46a3e819c691.html) T2 | Semantic and lexical evaluation of plain language summaries | Readability of AI summaries; no human task | Not a task (AI output) | Data analysis | 0 |
| 36 | Not a task | [Tseng et al. (2025)](../../dashboard/papers/1876d49d7eef.html) T1 | MAILS AI literacy survey | AI literacy questionnaire | Not a task (survey) | – | 2 |
| 37 | Not a task | [Wiles et al. (2024)](../../dashboard/papers/af044e33a478.html) T4 | Experiment participation and general task completion | Who started and finished the experiment | Not a task | Problem solving; Data analysis | 1 |
| 38 | Not a task | [Zhang et al. (2026)](../../dashboard/papers/0127d35cdad2.html) T4 | Commenting on posts from the same influencer | Later check of T1 | Not a separate task | Writing | 0 |
| 39 | Not a task | [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T2 | Willingness-to-pay elicitation | Willingness to pay for ChatGPT | Not a task | Evaluation | 2 |
| 40 | Not a task | [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T3 | Survey on subjective experiences and attitudes | Attitude questionnaire | Not a task (survey) | – | 2 |

### Findings

- **A label for everyday and mixed work would take 18 of the 40 tasks.** The two kinds differ: everyday work is observed in real jobs, bundles are set by the researchers.
- **Only 5 tasks fit an existing label,** and 2 of those (the Beer Game) and Beaty T5 are judgement calls.
- **11 entries are not separate tasks:** AI use and take-up, surveys, AI output, programme results and checks of another entry (see "What not a task means").
- **Repeat runs agree on Other** for most of these, so rerunning the labelling will not empty it.
- **Choi & Xie and Glave show why.** One paper gives up to six entries, one for each data source, and several of these are not distinct work.

## What "not a task" means

An entry is in this group when it fails the definition in `labeling/rules.md` ("a distinct piece of work the participants performed, done by a distinct sample"). Three questions were asked, using the extracted description, outcomes and notes:

1. Did people do a piece of work, or only answer a survey, take a test or use the AI?
2. Did the people whose results are measured do that work? Not if only the AI's output, a programme or a market is measured.
3. Is it separate from another entry, or a step, check or pooling of one?

It is a judgement on the entry, not on the paper.

| Type | Clear | Debatable |
|---|---|---|
| Survey, test or imagined task | Glave T3 and T4, Tseng T1, Zhu & Zou T2 and T3, Shan T3 | Zhu & Zou T4 and T5 (creativity tests), Borwankar T3 (imagined answer) |
| Use of the AI, or reaction to a ban | Choi & Xie T5, Glave T1, Kreitmeir & Raschky (2023) T2 and (2024) T3 | |
| No person does the work | Koo T1, Hao T2, Tailor T2, Song T1 and T2 | |
| Step or check of another entry | Wiles T4, Zhang (`0127d35cdad2`) T4 | Narang T3 and T5 (people rate the posts of T2 and T4) |
| Programme or market result | Baum T3 and T4, Zhang (`314cd69f95f4`) T3 | Baum T2, Cheng T2 |

- The group is not fully consistent. Purcell T3, Cui (2026) T4 and Rounding T4 are also analyses or poolings of other entries, but were rated on their label instead.
- Corrected on 24 Nov: Zhang (`0127d35cdad2`) T1 and T3 were here first. The rules cover such reversed designs and replications, so they are now under "Needs a rule".

### Example: VPN use in Kreitmeir & Raschky (2023) T2 and (2024) T3

Both papers study Italy's ChatGPT ban; their main analyses of GitHub output fit Programming. These two entries ask whether people got around the ban, from country-level data: Google searches for VPNs (+20.6 percentage points) and Tor bridge users (+9.4).

- **No work is performed.** Searching for a VPN regains access to the AI; it is not work done with it.
- **The people are not workers in a study.** The data cover internet users in 25 EU countries, although the release codes the results as measured on workers.
- **It is an outcome of the ban.** The extraction itself codes it as AI adoption or usage.
- **Information search is the wrong label.** It means finding information to answer questions as part of a task.

Suggestion: keep the numbers as an adoption outcome, outside the task figures. Each entry carries one headline estimate.

Choi & Xie T5 is the least clear-cut of the four entries of this type, because one of its four outcomes is the accuracy of the AI's categories.

## Causes over all 211 tasks

| Cause | Tasks | Share |
|---|--:|--:|
| Fits its label | 105 | 50% |
| Boundary or rule unclear | 31 | 15% |
| No label for mixed or everyday work | 29 | 14% |
| Not a separate task | 27 | 13% |
| Another existing label fits better | 18 | 9% |
| Unreadable | 1 | 0% |

By design: 57% of tasks fit in lab and online experiments (56 of 99), 39% in field experiments (16 of 41) and 41% in natural experiments and observational studies (21 of 51); the other 20 tasks come from papers with another design code.

## Repeated experiments

Seven papers appear to repeat an experiment already in the dataset. Which paper counts as the repeat is a suggestion.

| # | Repeated paper | Original to keep | Evidence | Type | Suggested treatment |
|--:|---|---|---|---|---|
| 1 | [Chavan et al. (2025)](../../dashboard/papers/75479789327d.html), "Use of Generative Artificial Intelligence", IJRTI | [Brynjolfsson et al. (2025)](../../dashboard/papers/19c6bc80b34f.html), QJE | Same 5,172 agents; abstract almost word for word, different authors | Looks like a copy | Exclude, after someone has looked at the paper |
| 2 | [Britten (2024)](../../dashboard/papers/c73ea9ccc547.html), "News", Significance | [Dell'Acqua et al. (2026)](../../dashboard/papers/43d60f4bf29e.html), "Jagged Technological Frontier" | News item; both have 758 consultants | Secondary report | Exclude |
| 3 | [Rounding et al. (2026)](../../dashboard/papers/a3204a47fc83.html), "Does a general-purpose large language model improve physicians' clinical reasoning?" | [Rounding et al. (2026)](../../dashboard/papers/1637600cacb0.html), npj Digital Medicine | Same 249 physicians, identical means | Same results | Keep one version |
| 4 | [Levels et al. (2025)](../../dashboard/papers/9b7be4a75ae7.html), "How Large Language Models Can Affect Clinical Reasoning", medRxiv | Same npj paper as in 3 | Same 249 physicians and group sizes (40/41, 30/30, 58/50) | Same trial, different outcomes | Keep the results, count the trial once |
| 5 | [Cui et al. (2024)](../../dashboard/papers/3cd43a897d0a.html), "The Productivity Effects of Generative AI" | [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html), Management Science | Same six authors; same Microsoft and Accenture experiments and start dates | Earlier report | Keep one version; first check for outcomes only the 2024 paper has (lines of code) |
| 6 | [Huang et al. (2026)](../../dashboard/papers/b63d14fecce9.html), "The value of generative AI in creative teams", PsyArXiv | [Huang et al. (2026)](../../dashboard/papers/a2b5575a20df.html), "Too Late to Prune", SSRN | Same authors, 148 teams and group sizes; means nearly equal (details under Ideation) | Same experiment, overlapping outcomes | Use one paper for the creativity outcomes; which one is open (neither is a journal version) |
| 7 | [Zhang & Yu (2025)](../../dashboard/papers/499174a73572.html), "How AI assistance enhances work adaptability in the public sector" | Zhang et al. (2026), "AI-enabled workforce", Public Management Review (`3774fb533286`, no page) | Two shared authors; 408 employees; same 2 × 2 design in a southwest China public security bureau | Same experiment, different outcomes | Keep the results, count the experiment once |

Headline estimates involved:

| Experiment | Headline estimates |
|---|--:|
| Team product design (Huang, both papers) | 51 |
| Physician vignettes (three papers) | 18 |
| Copilot at Microsoft and Accenture (Cui 2024 only) | 4 |
| Consultants (Britten only) | 4 |
| Traffic bureau (both papers) | 3 |
| Customer support (Chavan only) | 2 |

- The units of the same physician result differ: +10.7 is "percentage points" in one Rounding paper and "percent" in the other.
- One partial repeat, not counted in the seven: Kreitmeir & Raschky (2023) T2 and (2024) T3 report the same VPN and Tor results around the Italian ban (+20.6 percentage points for VPN searches, +9.4 for Tor bridge users). Their GitHub analyses use different samples.
- Two further pairs may overlap and are not counted in the seven. Dillon (2025, "Early Impacts of M365 Copilot", 56 firms, over 6,000 workers) and Dillon (2025, "Shifting Work Patterns", 66 firms, 7,137 workers): two shared authors, both six-month Copilot experiments from May 2023. Yu (2026, "The efficiency-gain illusion") and Yu (2026, "Cognitive offloading"): at least five shared authors and 24 tasks in four categories in both, but different sample sizes.
- Checked and not a repeat on the extracted records: the two Li (2024) papers (different samples and designs).
- None is confirmed in the full papers. The evidence is strongest for 1 and 3 and weakest for 2.
- Screened by shared authors, equal sample sizes and matching numbers; repeats that differ on all three would be missed.

## Lai (2025) and AI-only comparisons

[Lai et al. (2025)](../../dashboard/papers/9a7a19a1d253.html), "Biased AI improves human performance but reduces perceived helpfulness", tests deliberately biased AI assistants against default or neutral ones. No arm works without AI: of its 100 headline estimates, 96 compare AI variants (`ai_variant`) and 4 compare AI systems (`ai_vs_ai`).

| Task | Label | Headline estimates | Share of the label's headlines |
|---|---|--:|---|
| T2 Stock investment | Evaluation & selection | 52 | 52 of 87 |
| T1 Fact-checking news headlines | Classification & detection | 36 | 36 of 42 |
| T3 Classroom coding and memos | Programming | 12 | 12 of 99 |

**Why so many**

- The rule takes one headline per task, outcome kind and pair of arms. Lai has 3 tasks and 44 extracted arms.
- Many arms overlap ("Biased assistant" pools the single bias levels), so the same people appear in several comparisons.
- The median paper has 6 headlines; the next highest after Lai has 35.

**Why it matters**

- It dominates two labels (table above).
- No filter on the comparison type was found in `dashboard/js` or `scripts/analysis/meta.py`; both drop only AI-alone arms. All 100 headlines have an effect value, and they are 37 of the 265 output-quality headlines with one. A figure can read them as "the AI arm did better" although both arms use AI. Not checked: how many reach the percent-change views or the pooled model.

**It may not meet the criteria**

- `screening/criteria.md`, criterion 1: not met when both arms use AI.
- The screening judge scored it 0.19 on that criterion and flagged it for a person.
- It was routed to a coder on 20 Nov 2026 (`labeling/split/routed.csv`, `C1_no_noai_reference`).
- It is on the list of the open inclusion audit (`incl_audit/labels_sample.csv`). No human read was found in the local files, and it is in the current release.

**Beyond Lai**

- Three other papers carry the same routing flag: Benke (2023, `2859377fc5f7`), Das (2025, `4e73cdfc0dea`) and Efendić & Calseyde (2026, `46a4c264592c`). Their comparisons were not reviewed here.
- Headline estimates by comparison: 594 AI vs no AI, 183 AI variant, 64 AI vs AI, 43 before/after, 27 association, 85 other.

## Open decisions

1. Are AI scribes Writing, Summarizing, or a label of their own?
2. Where do short creative texts go (titles, metaphors, pitches, taglines)?
3. Is the label set by the activity, or by what the study measures? This settles Upwork, Weibo and publications.
4. Should tests, imagined tasks and AI-only output count as tasks?
5. Should one experiment in two papers, or one re-analysis split into six tasks, be counted once?
6. Where do question-and-answer forums (Stack Overflow, Reddit) go?
7. Are clinical vignettes and business cases Problem solving or Advising?
8. Is reading comprehension Problem solving, or does it need its own place?
9. Does Lai (2025) stay in the review, and the other three papers without a no-AI reference arm?
10. Should headlines and figures be limited to comparisons of AI with no AI?
11. Should there be one label for mixed work, or two (everyday work and bundles of tasks)?
