# Dillon et al. (2025), *Shifting Work Patterns with Generative AI*

| Field | Value |
|---|---|
| Slug | `dillon_shifting_work_patterns_2025` |
| Authors | Eleanor Wiske Dillon, Sonia Jaffe, Nicole Immorlica, Christopher T. Stanton |
| Year | 2025 |
| Venue / series | arXiv working paper, arXiv:2504.11436v4 [econ.GN], dated November 17, 2025 |
| Study type | Field experiment (randomized licence provision within firms) |
| Participants | 7,137 knowledge workers (3,684 treated) across 66 large firms |
| Tasks extracted | **0** |

## Tasks extracted: none

**This paper assigns no task to participants.** Per the extraction brief, the correct record
is an empty `tasks` array with an `na_reason`, and that is what `extraction.json` contains.

### Why there is no task

The unit of randomization is a software licence, not a piece of work. Between September 2023
and October 2024 Microsoft partnered with 66 large firms; each firm allocated at least 50 of
its 300 Microsoft 365 Copilot licences at random among eligible workers, and the treated
workers then continued doing their ordinary jobs for six months while the control group
worked with their existing technology.

Nothing was handed to participants to do. The paper says so directly:

> "The Copilot licenses were assigned at random among experiment-eligible workers, but treated
> workers were not required to use the tools or deploy them for specific work tasks."
> — PDF page 3

There is accordingly no instrument to quote: no prompt, no problem statement, no assigned
deliverable, no time allotment, no rubric, and no grader. Treated workers were free to use the
tool or ignore it — 20% of them never used it at all over months 4–6, and weekly use stabilized
at just under 40% of the treatment group.

### What was measured instead

Outcomes are passively collected application telemetry on naturally occurring activity, not
performance on an assigned piece of work:

> "We use telemetry data collected by Microsoft products to track workers' behavior during the
> experiment and for several months beforehand. Our primary outcome measures are related to time
> use (e.g. time spent in meetings or reading emails) and quantities of activities (e.g., emails
> read, meetings attended, documents authored) within the Microsoft Office suite, as we do not
> observe the content of any work nor any measures of productivity or performance evaluation."
> — PDF page 2

The authors themselves frame the study as trading away task-level output measurement:

> "measuring both take up and impacts of use for a generative AI tool on a broad set of workers,
> albeit at the cost of clear measures of worker productivity"
> — PDF page 3

And on what the usage data does and does not contain:

> "We do not observe any information about prompts or the type of use, only which
> application-specific Copilot tools were engaged."
> — PDF page 4

Because no work product is observed, scored, or even defined, there is no task on which
complexity could be judged. Headline effects (e.g. a 1.4-hour ITT / 2-hour LATE weekly
reduction in Outlook email time, PDF page 8) attach to workers' whole jobs over six months
rather than to any bounded assigned task, so they are not recorded as task results here.

### Design facts, for the record

- Setting: on the job, inside 66 large multi-industry firms, most operating in multiple countries.
- Who: knowledge workers who already used Microsoft Office applications for email, meetings, chat,
  and document creation; recruitment varied by firm (some targeted specific functions or known
  early adopters, others ran open calls).
- Duration: firms were asked to maintain random assignment for six months; the main analysis uses
  outcomes at least 12 weeks after assignment.
- Treatment: access to Microsoft 365 Copilot integrated into Outlook, Teams, Word, Excel,
  PowerPoint, and M365 Chat. Controls kept their existing tools.
- Outcomes: Outlook session time and session counts, email-free blocks during the workday, Teams
  meeting time, Word session time, counts of email threads replied to, meetings attended, documents
  completed, and after-hours activity time.

### Extraction confidence

High. The absence of an assigned task is stated explicitly in the paper's own design section and
is consistent throughout the methods, results, and appendix descriptions of the telemetry
measures. Both the body text and the appendix references were searched for an instrument
(`Appendix`, `Instructions`, `Task`, `were asked`, `prompt`, `survey`, `questionnaire`); the
appendices document variable construction, occupation tabulations, and additional regressions,
not participant-facing materials.
