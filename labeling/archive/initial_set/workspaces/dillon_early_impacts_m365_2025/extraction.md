# Dillon et al. (2025), Early Impacts of M365 Copilot

- **Slug:** `dillon_early_impacts_m365_2025`
- **Authors:** Eleanor Wiske Dillon, Sonia Jaffe, Sida Peng, Alexia Cambon (all Microsoft)
- **Year:** 2025 (paper dated January 6, 2025; arXiv posting 15 Apr 2025)
- **Venue / series:** arXiv preprint arXiv:2504.11443v1 [econ.GN]
- **Study type:** Field experiment (randomized allocation of software licenses inside partner firms, analyzed by difference-in-differences with an IV/treatment-on-the-treated specification)
- **Participants:** over 6,000 workers at 56 firms

## Tasks extracted: 0

**This paper assigns no task to participants.** `tasks` is an empty list and `na_reason` is filled.

## Why no task record

The randomized object in this experiment is *access to a tool*, not a piece of work. Firms could buy only a small number of M365 Copilot licenses during the early rollout, and the authors randomized which workers in an eligible pool received one:

> "During the early rollout of M365 Copilot, firms could purchase only a small number of licenses. We worked with 56 firms to randomize the allocation of some of these scarce licenses within a pool of suitable workers, over 6,000 in total. Firms maintained the random assignment for at least six months, during which we used product telemetry data that Microsoft already collects to track worker actions around sending and reading emails, attending meetings, and creating documents." (page 3)

Workers then simply did their own jobs. There is no instrument, no prompt, no assignment, no deliverable, no time allotment and no grading rubric anywhere in the paper — the paper has no participant-facing instructions section, and its only appendix (pages 9–10) contains industry-by-industry replications of the same regression tables, not a task instrument.

The authors state directly that they observe no output content and no quality:

> "To maintain workers' and firms' privacy, we do not observe anything about the content produced by these workers, so our focus is on how workers allocate their time and interact with each other rather than on the quality of their work; moreover, we only analyze aggregate patterns, not individual activity." (page 3)

They also draw the contrast with task-assigning designs themselves, and position their own study on the opposite side of it:

> "Unlike our experiment, these lab studies observe all dimensions of participants' output and can measure both time savings and changes in productivity or quality." (page 2)

> "However, these studies where participants are explicitly instructed to use generative AI tools to complete a single task, generally chosen to be particularly suited to the strengths of generative AI, can provide only limited insights into real-world productivity gains. Most jobs contain a mix of tasks that may or may not benefit from the use of generative AI and workers may not use generative AI tools for all tasks where they might experience gains." (page 2)

Because the study's activity is undirected job work rather than an assigned task, there is nothing whose knowledge demands, goal/path specification, internal structure, or required resources could be described from an instrument. Anything written in the four evidence fields would be an invention about work the paper never specifies. Per the brief, `"tasks": []` is the answer.

Two further design facts reinforce this. First, treatment was not even guaranteed to be exercised: "On average, 38% of workers in the experiment who were randomly allocated a Copilot license used Copilot for work each week" (page 3), with firm averages "ranging from as high as 75% to as low as 9%" (page 3) — participants chose whether and where to use the tool, which is not how an assigned task behaves. Second, the outcomes are telemetry counters over calendar weeks, not scores on a submission: "Our data comprises weekly outcomes in various Microsoft applications for each worker" (page 4).

## What was measured instead (for context only — these are not task results)

These are effects on naturally occurring work activity, reported per worker-week. They are recorded here so a reader of this file does not have to open the paper to see what the study actually produced; they do not constitute a task record.

| Domain | Metric | Control mean | Copilot license effect (SE) | Copilot user effect (SE) | Page |
|---|---|---|---|---|---|
| Email | Messages Read | 164.42 | -9.31** (0.76) | -23.58** (1.92) | 5 |
| Email | Total Read Duration (min) | 170.16 | -12.30** (1.23) | -31.16** (3.11) | 5 |
| Email | log(Read Duration) | — | -0.06** (0.0001) | -0.15** (0.0002) | 5 |
| Email | Reply Conversation Count | 13.50 | -0.23* (0.08) | -0.56* (0.19) | 5 |
| Email | Time to Reply from Read Start Time (min) | 476.31 | -18.37** (3.94) | -46.35** (9.96) | 5 |
| Documents | Wrd, Exl, Ppt Files Edited | 4.295 | 0.069* (0.032) | 0.166* (0.078) | 6 |
| Documents | Word Docs Created | 0.438 | 0.020* (0.008) | 0.495* (0.019) | 6 |
| Documents | Primary Editor Word Docs | 0.437 | 0.023** (0.008) | 0.056** (0.019) | 6 |
| Documents | Read Other's Word Docs | 0.526 | 0.031** (0.008) | 0.075** (0.021) | 6 |
| Documents | Time to Complete (days) | 7.505 | -0.477** (0.177) | -0.933** (0.346) | 6 |
| Meetings | Total Session Duration Minutes | 248.67 | 2.38 (1.32) | 5.78 (3.19) | 7 |
| Meetings | Total Scheduled Meetings Attended | 10.40 | 0.11 (0.05) | 0.26 (0.13) | 7 |
| Meetings | Joined Scheduled Meeting 5 Min Late | 1.71 | 0.05** (0.01) | 0.12** (0.03) | 7 |

(`* p < 0.05, ** p < 0.01`, per the table footnotes on pages 5, 6 and 7.)

Reported subgroup splits, again on undirected job activity, not on any task:

- Managers vs. individual contributors (Table III, page 5): Messages Read -5.02* (IC) and -10.36** (Mgr); log(Read Duration) -0.05** (IC) and -0.03 (Mgr); Time to Reply -44.40** (IC) and 6.13 (Mgr). Narrated on page 6: "managers achieved this mainly by reading fewer emails per week while individual contributors mainly saved more time on each email."
- Firms with positive vs. negative meeting-time effects (Table VI, page 8): +26.52** minutes at positive firms (control mean 200.83), -25.19** minutes at negative firms (control mean 267.28).
- By industry and industry group (Tables VII and VIII, pages 10 and 10) — e.g. Time to Complete (days) -1.11* in Telecommunications, 0.13 in Professional Services, -1.07* in Retail + Consumer Goods, -1.52** in Telecommunications + Technology.

## Extraction notes

- Confidence that no task exists: high. The full text (10 PDF-sequential pages, including the appendix) was read end to end; there is no instrument, no participant instructions, and no online supplement referenced.
- `n_participants` is recorded as 6000 in the JSON as a floor; the paper's own wording is "over 6,000 workers at 56 firms" (page 1) and "over 6,000 in total" (page 3). No exact count is reported anywhere.
- Nothing in this record required a `null` quote slot, because no `quote` slots exist — the task list is empty and all supporting text above is quoted verbatim with a PDF-sequential page.
