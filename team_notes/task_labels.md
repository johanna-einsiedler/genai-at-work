# Task labels and task types

Final version of 26 November 2026. It replaces the 18 task labels in `labeling/taxonomy/base.csv` and adds a task type for each entry, for a fresh run of the extraction. Nothing in the pipeline has been changed yet.

Each entry (a task done by one sample) is first given a task type. Only single tasks get one task label; bundles and general work list the labels of their parts.

## 1. Task types

| Task type | Definition |
|---|---|
| Single task | One core activity with one main kind of output, whether set by the researchers or observed in people's regular work. The number of activities decides, not the setting: regular work observed over months is a single task if it is mainly one activity. E.g., writing a cover letter in an online experiment; developers' code contributions on GitHub; agents' customer chats over a year; doctors writing clinical notes with an AI scribe. Gets one task label. |
| Bundle of tasks | A defined set of different pieces of work that the study tested together, with a result only for the set as a whole. If the paper reports a result for each piece, each piece is a single task. E.g., a consulting case with analysis, writing and a presentation scored together; a battery of short tasks with one combined score. Gets up to three task labels for its parts, the largest first; if they weigh about the same, in the order the paper lists them. |
| General work | A whole job or period of work with several activities that are not set in advance and cannot be separated. E.g., office workers' email, documents and meetings over several months; physicians' clinical practice as a whole. Gets up to three task labels for its activities if the paper describes them, the largest first; otherwise none. |

## 2. Task labels

| Label | Definition |
|---|---|
| Writing & editing | Producing a text, or changing, condensing or combining existing text, where the text itself is the product and is judged as a text: clear, correct, fitting or convincing. E.g., drafting a cover letter, press release or essay; revising a draft for clarity; summarizing a report; combining several articles into one overview; writing a persuasive message. If the text only delivers something else, label what it delivers: a new idea is Thinking creatively, a solution to a problem is Analytical problem solving, and facts looked up in sources are Finding information. |
| Translation | Turning text or speech from one language into another while keeping its meaning. E.g., translating a contract; subtitling a film; interpreting in a meeting; correcting a machine translation. |
| Programming | Writing, changing, debugging, testing or reviewing code, where working code is the product. E.g., implementing a function; fixing a bug; writing unit tests; building a web page. Code written only to compute results from data is Data analysis. |
| Data analysis | Deriving results from a dataset by calculating, modelling, visualising or systematically coding it, where the result is not stated beforehand, also when this is done by writing code. E.g., running a regression; building a spreadsheet model; computing sales trends; coding 50 interviews for recurring themes; predicting demand with a statistical model. |
| Finding information | Locating or understanding what sources say in order to answer a question, where the answer is stated in a source. Includes reading comprehension. E.g., searching the web for a regulation; finding a clause in a contract; answering questions about a text. |
| Analytical problem solving | Working out a solution, diagnosis, decision or recommendation for a stated problem through reasoning, where the answer can be defended as right or better than others, also when it is delivered as a text such as an email or a report. E.g., solving a maths or logic problem; diagnosing a patient from a case history; analysing a business case and recommending a strategy; writing a legal opinion; deciding how many units of a product to order, given its costs and the expected demand. |
| Evaluating & classifying | Judging given items, options or events on their own merits: assigning a category, rating quality, giving feedback, choosing among them, or estimating how likely or how large something is. E.g., labelling images; grading essays; screening CVs; giving peer feedback; choosing between suppliers; predicting an election result by judgement. A multiple-choice question is not Evaluating & classifying just because the answers are listed: label the work needed to find the right one (a maths question with four options is Analytical problem solving). |
| Thinking creatively | Developing new ideas, concepts, designs or artistic work, where originality is the aim and many different answers are fine. Includes texts in which the idea counts more than the craft, such as stories, slogans and titles, and generating ideas for a business problem. E.g., brainstorming product ideas; finding a slogan; writing a short story; sketching a logo; designing a user interface. Choosing and justifying one solution is Analytical problem solving. |
| Planning | Arranging steps, time or resources in advance to reach a given goal, where the product is a plan. Includes scheduling. E.g., drawing up a project plan; scheduling shifts; planning an event; preparing a lesson plan; allocating a budget across tasks. A decision on how much to buy, order or invest is Analytical problem solving, also when it is repeated over several rounds. |
| Customer interaction | Serving or dealing with customers, clients or other outside parties in a live, two-way exchange. E.g., answering support chats; taking calls in a call centre; selling in a shop; handling a complaint in conversation; negotiating with a supplier. |
| Physical & manual tasks | Bodily work or handling objects, materials or equipment, where the physical activity is the core of the work. E.g., assembling components; operating machinery; delivering goods; hands-on patient care. |
| Other | A single task that none of the labels above fits; the paper's own term is required. E.g., teaching in conversation; internal meetings; data entry; filling in administrative forms. Bundles, general work and entries that are not tasks are never Other. |

## 3. Rules for applying them

1. **Decide the task type first.** Only single tasks get one label; bundles and general work list the labels of their parts.
2. **Define the task by what the AI helped with, then label that work as if no AI were involved.** If an AI tool only writes up clinical notes, the task is writing clinical notes, not the doctor's whole job, and it is Writing & editing, not "using AI".
3. **Label the activity by its main product,** not by the occupation, the setting, the tool or the outcome the study measures.
4. **The form of the answer does not decide.** An answer written as an email, or chosen from multiple-choice options, is labelled by the work needed to reach it.
5. **Main effort decides.** If one activity is only a small step towards another, label the other. If several weigh about the same, the entry is a bundle.

## 4. Open points

**Entries that are not tasks.** Some entries are not a piece of work done by people. They are not a task type and get no label; they should be caught earlier in the pipeline. In a blind test with two AI coders, both put 32 of 211 entries here. The pipeline already has codes for them in `entry_type` (`survey_or_test`, `ai_use_or_adoption`, `ai_only_output`, `programme_or_market_result`, `step_or_check_of_another_entry`, `pooled`).

| What it is | Examples |
|---|---|
| Survey or test without a work product | Tseng et al. (2025) T1: MAILS AI literacy survey. Zhu & Zou (2024) T2: willingness-to-pay elicitation. |
| Use or take-up of the AI | Kreitmeir & Raschky (2024) T3: country-level VPN and Tor use. Glave et al. (2026) T1: AI adoption and usage. |
| The AI's own output, no person working | Hao (2026) T2: ProWritingBERT tested against Grammarly on 2,000 writing errors. Song (2026) T1: GPT models forecasting Kalshi prediction markets. |
| Programme or market result | Baum et al. (2024) T3: quality metric improvement. Zhang et al. (2026) T3: market-level information aggregation. |
| Step, check or pooling of another entry | Rounding et al. (2026) T4: clinical vignettes pooled across countries. Wiles et al. (2024) T4: counts of participants who completed the experiment. |

**Single task versus the current `entry_type`.** In the current codes, `everyday_work` covers "a developer's weekly output" and is labelled `mixed_work`. Under the task types above, regular work that is mainly one activity is a single task with one label. In the blind test this applies to up to 23 entries, 14 of them Programming.

**Posts on online platforms.** Six entries from five papers study people posting on public platforms, all as natural experiments around the release or a ban of ChatGPT. The AI coders split them between Programming, Analytical problem solving and Writing & editing, and between single task, bundle and general work.

| Entry | Platform and activity | What changes with AI | What is measured |
|---|---|---|---|
| Borwankar et al. (2026) T1 | Stack Overflow vs the AskProgramming subreddit: asking and answering programming questions | ChatGPT restricted on Stack Overflow | Weekly questions and answers, first-time contributors, length, positivity and complexity of posts, votes |
| Shan & Qiu (2026) T1 | Stack Overflow: answering questions | Users whose answers were detected as ChatGPT-written vs others | Number, length, readability and score of answers, later activity |
| Song (2026) T4 | Stack Overflow: asking and answering | Before vs after ChatGPT's release | Monthly questions and answers, and their length |
| Borwankar et al. (2026) T2 | r/Italy vs r/France: general discussion posts and comments | Italy's temporary ChatGPT ban | As in T1 |
| Yongjun et al. (2026) T1 | Hacker News "Show": presenting one's own IT products and discussing them | Before vs after ChatGPT's release | Products posted per week, novelty, upvotes, comments, readability |
| Zhang et al. (2026) T2 | Weibo: influencers' posting | Influencers who adopted an AI agent that replies to fans vs others | Number of original, video and promotional posts, fan comments |

Observations:

- **Two activities in one entry.** Borwankar T1 and Song T4 combine asking and answering. They were not tested as a set, so they are neither one single task nor a bundle in the sense above.
- **Unclear product.** A Stack Overflow answer is partly code and partly explanation. On Hacker News the post only presents the actual work, which is building software.
- **The outcomes are mostly participation.** How often people post, how many newcomers join, and how long or friendly the posts are describe use of the platform more than the quality of a piece of work. Only votes, answer scores and novelty come close to output quality.
- **The work is unpaid and voluntary.** People choose whether and how much to post, so who is in the sample changes with the treatment.
- **Open question:** does voluntary posting count as work in the review? If the outcomes are only about participation, these entries are closer to use or take-up of the AI and could be caught with the entries that are not tasks.

Clearer cases nearby: Narang et al. (2023) course discussion posts are assigned writing (Writing & editing). Borwankar et al. (2026) T3, an imagined forum answer, and the Zhang et al. (2026) fans commenting on influencers (T1, T3, T4) are not tasks.

**Tested only with AI coders.** Three Claude models (Sonnet, Opus, Fable) coded all 211 entries with this final version: all three agree on the task type for 194, and on the label for 133 of the 141 they all call a single task. A test with two human coders on entries not used to write the definitions is still needed.

## Background

- [task_label_review.md](task_labels_archive/task_label_review.md): review of all 211 entries under the old labels, with duplicates and the problems that led to this revision.
- [task_labels_test.md](task_labels_archive/task_labels_test.md): blind test of the definitions of 25 November on all 211 entries.
- [task_labels_test_models.md](task_labels_archive/task_labels_test_models.md): test of this final version with three models on all 211 entries.
