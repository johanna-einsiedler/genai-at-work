# Otis et al. (2023), *The Uneven Impact of Generative AI on Entrepreneurial Performance*

- **Slug:** `otis_entrepreneurial_performance_2023`
- **Authors:** Nicholas G. Otis, Rowan Clarke, Solène Delecourt, David Holtz, Rembrand Koning
- **Year:** 2023 (working paper; Berkeley Haas / Harvard Business School; pre-registered on OSF, 21 Aug 2023)
- **Study type:** Randomized field experiment (RCT) in Kenya
- **Participants:** 640 Kenyan small- and medium-business owner-operators (322 assigned to the AI assistant, 318 to control; 634 completed at least one post-treatment survey, 622 completed all four)
- **Tasks extracted:** 1

> **Note on quotes.** Page numbers are PDF-sequential. The PDF text layer renders inline math with LaTeX ligature artifacts: `“` appears where the paper prints `=`, `ă` where it prints `<`, `´` for a minus sign, and `r … s` for square brackets. Quotes below reproduce the text layer exactly; the clean values are given in the effect/CI/p columns.

---

## Task 1 — Improving one's own small business with an AI business mentor over WhatsApp

`task_id: otis_entrepreneurial_performance_2023__run_own_business_with_ai_mentor`

### Verbatim instructions

**Treatment arm — "AI assistant Training" page (Appendix D, Training Materials), p. 88:**

> "Here at O-Survey, we have built a special robot that can give you advice to help you with your business. This AI-powered robot, or “AI assistant chatbot” is designed to act like a business mentor that you can chat with any time you want. It provides custom advice to improve the performance of your business. We are going to give you access to the AI assistant chatbot for free over WhatsApp. You can interact with the AI assistant chatbot on the same WhatsApp number that sent you this survey. You may find it helpful to chat with this AI assistant at least a few times a week (you can talk to it more if you want). We will send you a message over WhatsApp in 1-2 days when you can begin talking with the AI assistant. Now you will spend 5-10 minutes learning about how to make the best use of the AI assistant chatbot." (p. 88)

> "The advice is provided by an AI system (not by a human mentor). Sometimes, the advice may be incorrect or bad. Make sure to think about the advice before you use it." (p. 88)

> "1) Be detailed: The more you tell the AI assistant chatbot about your situation, the better it can help. For example, if you want to make more money as a farmer, don’t just ask “How can I make more money?” Instead, tell it about your farm, what crops you’re growing, and any problems you’re facing, like this: “I’m a sugarcane farmer in Nyando county with a 2-acre plot. We’ve been having a drought that’s hurting my crops and profits. How can I make more money without spending more?”" (p. 88)

> "2) Ask follow-up questions: When the AI assistant chatbot gives you advice, you can ask follow-up questions." (p. 89)

> "To summarize, to get the best help from our AI assistant chatbot: ‚ Remember to give lots of details about your situation ‚ Ask follow-up questions about the advice it gives." (p. 89)

The same page also warns: "The AI assistant chatbot doesn’t know what’s happening in the world right now" and that replies may take up to two minutes (p. 88), and it shows one worked example question (a Nairobi hair salon) together with a full example chatbot answer of three enumerated marketing strategies (pp. 88–89).

**Control arm — "Control (ILO Guide) Training", p. 90:**

> "We would like to help you access resources that could help your business. Specifically, we would like to provide you with business training manuals developed by the International Labor Organization (ILO). Note that we are not affiliated with the ILO. We request that you please do not share the materials. To get the most out of these materials, you may find it helpful to review them at least a few times a week." (p. 90)

**Assignment as described in the design section, p. 8:**

> "Treated entrepreneurs received free and unlimited use of the WhatsApp-based AI assistant, along with regular reminders to use the tool. Control participants were provided easy access to the aforementioned business training guides and were also sent regular reminders to use the guides (Appendix D)." (p. 8)

**Outcome instrument (not a task instruction) — post-treatment free-text prompt, p. 123:**

> "Please describe in detail any new products that you have implemented in the last 30 days. If you have not implemented any new products, you can leave this question blank." (p. 123)

Parallel items asked about new services, new business processes or strategies, and "which change that you made to your business has had the largest" impact (pp. 122–123).

**Not shown to participants** — the assistant's system prompt (p. 87) instructed GPT-4 to act as "an expert business mentor" for "Kenyan entrepreneurs with limited resources", to "provide 3 to 5 actionable, easy-to-implement strategies tailored to the business in question", each with benefits and step-by-step implementation, enumerated, and after each message to prompt: "Enter a number to learn more about one of these points on *topic name* or ask a new question."

### Description

Each participant continued to run their own real small or medium business in Kenya while the study tracked its revenues and profits. After three screening/baseline survey waves (May–August 2023), participants completed an onboarding survey, were told their condition on its second page, and spent 5–10 minutes on a training page. Treated participants were given free, unlimited access to a GPT-4-powered "AI business mentor" reachable by texting a WhatsApp number, plus intermittent reminders to use it; control participants were sent the first three of nine International Labour Organization small-business training PDFs over WhatsApp (with a link to the rest) plus reminders to read them.

No specific business problem, deliverable, or deadline was assigned. Treated entrepreneurs decided for themselves whether to message the assistant at all, how often, and what to ask about. The assistant replied to each question with three to five enumerated, actionable strategies, each with an explanation of benefits and implementation steps, and invited a numeric follow-up ("Enter a number to learn more…"), which returned three to five further tips on the chosen strategy. Participants then chose which, if any, of that advice to act on and implemented the changes themselves in their live business — changing prices, adding products or services, marketing, stock control, renting new equipment, and so on. Over the two months after treatment, four survey waves (5 Sep, 26 Sep, 11 Oct, 24 Oct 2023) recorded weekly and monthly revenue and profit, seven pre-registered mechanism batteries, and free-text descriptions of any product, service, or process/strategy changes made in the previous 30 days.

| Field | Content |
|---|---|
| **Who** | Owner-operators of Kenyan SMEs recruited through Meta/Facebook ads with the Busara Center; screened across three pre-treatment waves for actually owning and operating a business, passing an attention check, and internally consistent profit/revenue reports. Median age 26; 61% of firms operating one year or less, 16% over three years; 64% had no employees; 32% women; 53% completed college, only 10% no college; sectors: food and beverage 27%, clothing 21%, agriculture 19%, IT/cybershops 11%; drawn from 44 of Kenya's 47 counties. Median pre-treatment monthly profit ≈ KSh 14,000 (~$90), monthly revenue ≈ KSh 30,000 (~$190); 36% used ChatGPT at least weekly at baseline. |
| **n** | 640 randomized (322 AI, 318 control); 275 of the 322 treated participants messaged the assistant at least once. |
| **Time allotted** | No deadline. Training page: "Now you will spend 5-10 minutes learning about how to make the best use of the AI assistant chatbot." Suggested engagement: "at least a few times a week (you can talk to it more if you want)". Access ran unrestricted across roughly two months of post-treatment tracking inside a five-month study. |
| **Deliverable** | Nothing handed in. Only survey responses: self-reported weekly and monthly revenue and profit in four post-treatment waves, mechanism batteries, and free-text descriptions of changes made in the last 30 days (blank permitted if no change). Treated participants' complete WhatsApp logs were captured by the researchers (4,810 messages). |
| **Graded how** | Not graded by any evaluator. Self-reported weekly/monthly revenue and profit were winsorized (99% and 95%), z-scored against pre-treatment values, and averaged into a business performance index; effects estimated with an ANCOVA/OLS model controlling for pre-treatment performance, randomization strata, time dummies, and double-post-LASSO-selected covariates, SEs clustered at the individual. Free-text change descriptions were analyzed with GPT-4 topic classification, 3,072-dimension embeddings, random-forest classifiers, and keyword/uncommon-word counts. |
| **Setting** | On the job — participants' own businesses, unsupervised, across Kenya. |

### Results

| Outcome | Metric | Comparison | Effect | SE / CI | p | Headline | Page |
|---|---|---|---|---|---|---|---|
| Business performance index, ATE | s.d. of index | AI vs. ILO-guide control, full sample | 0.05 (99% wins.); −0.01 (95% wins.) | [−0.06, 0.16]; [−0.14, 0.07] | 0.36; 0.92 | yes | 9 |
| Performance index, initial low performers | s.d. | AI vs. control, below-median baseline | **−0.09** | [−0.15, −0.03] | 0.007 | yes | 9 |
| Performance index, initial high performers | s.d. | AI vs. control, above-median baseline | **+0.19** | [−0.02, 0.38] | 0.07 | yes | 9 |
| Heterogeneous effect (high − low) | s.d. | interaction with above-median baseline performance | **+0.27** | [−0.06, 0.48] as printed | 0.013 | yes | 10 |
| HTE, most conservative robustness spec | s.d. | high vs. low baseline performers | +0.23 | [0.02, 0.42] | 0.033 | no | 10 |
| Effects in percentage terms | % change in profits/revenue | low vs. high baseline performers | ≈ −8% (low); ≈ +15% (high) | — | — | yes | 11 |
| Table A12 component detail | % change | below vs. above median | avg. profit & revenue −7.89% vs. +15.05%; monthly profit −8.09% vs. +15.43%; monthly revenue −8.85% vs. +16.89% | — | — | no | 62 |
| Generic ML: below-median predicted-effect group | s.d. | AI vs. control within group | −0.269 | [−0.427, −0.116] | <0.0001 | no | 10 |
| Generic ML: above-median predicted-effect group | s.d. | AI vs. control within group | +0.347 | [0.144, 0.555] | <0.0001 | no | 11 |
| Composition of ML-identified groups | share differences | above- vs. below-median predicted effect | women 0.001 (n.s.); prior ChatGPT −0.041 (n.s.); baseline high performers +33.8 pp | [−0.058, 0.059]; [−0.101, 0.019]; [0.279, 0.398] | 0.919; 0.127; <0.0001 | no | 11 |
| Pre-registered HTE by gender and prior ChatGPT use | interaction coefficient (s.d.) | AI × female; AI × frequent ChatGPT use | none detected: AI×Female 0.125 (0.162) / −0.119 (0.112); AI×ChatGPT 0.029 (0.199) / −0.022 (0.121) | SEs in parentheses | n.s. | no | 10 (63–64 for tables) |
| Take-up and intensity | counts | within treated group | 275/322 sent ≥1 message; 4,810 messages; mean 17.1 messages, 4.96 numeric follow-ups; ≈23.5 pieces of advice received | — | — | no | 12 |
| Questions asked / advice received | shares, means | low vs. high baseline performers | 88.2% vs. 84.2% asked ≥1 question; 18.6 vs. 15.5 messages; 5.34 vs. 4.57 follow-ups; 13.5 vs. 14.4 words/question — none significant | — | n.s. | no | 13–14 |
| Predicting performance status from AI-advice embeddings | accuracy vs. no-information rate | random forest, test set | 48.2% vs. 51.8% NIR (questions: 49.2%, p = 0.74) | [0.41, 0.56] | 0.86 | no | 14 |
| AI advice wording → entrepreneur's described changes | pp increase in word reuse | word in AI advice vs. not, controlling for own questions | +2.84 pp (+4.18 pp uncontrolled); embeddings +0.127 s.d. | [2.345, 3.327]; [3.39, 4.96]; [0.1073, 0.1475] | <0.0001 | no | 14 |
| Predicting treatment status from business-changes text | accuracy vs. NIR | treated vs. control; 4-class treat × performer | 61.7% vs. 50.5%; 45.3% vs. 25.5% | [0.52, 0.71]; [0.36, 0.55] | 0.013; <0.0001 | no | 15 |
| Describes working with / learning from the AI | pp (LPM) | treated vs. control, overall and by performer split | +6.3 pp overall; +10.8 pp high performers; +1.8 pp low performers (difference p < 0.01); base rate 0.64 pp | [3.336, 9.188]; [5.623, 15.90]; [−0.8866, 4.573] | <0.0001; <0.001; 0.19 | no | 17 |
| Uncommon (business-specific) words in change descriptions | ratio (Poisson) | treated vs. control high performers | +20% | [1.04, 1.36] | <0.05 | no | 17 |
| Mentions discounting or advertising | pp (LPM) | treated vs. control low performers | +11.8 pp on a 39% control base rate (≈ +30% relative) | [0.8775, 22.78] | <0.05 | no | 18 |
| Seven pre-registered mechanism indices (management practices, time management, technology use, innovation, information access stigma / relevance / accessibility) | s.d. | treated vs. control, overall and by split | no clear shifts on any index | — | — | no | 16 (Fig. A8, p. 46) |

Supporting quotes for the headline rows:

> "Using the regression specification outlined in our pre-analysis plan, we first estimate a null average treatment effect (ATE) of AI access on business performance (Estimate A in Figure 3). This outcome holds whether we winsorize performance at the 99% level ( β “ 0.05 standard deviations (s.d.), p “ 0.36, 95% CI = r´0.06, 0.16s) or the 95% level ( β “ ´ 0.01 s.d., p “ 0.92, 95% CI = r´0.14, 0.07s)." (p. 9)

> "We find that for low performers access to the AI assistant reduced average business performance relative to the control condition ( β “ ´ 0.09 s.d., p “ 0.007, 95% CI = [-0.15,-0.03])." (p. 9)

> "Conversely, for pre-treatment high performers, we find an increase in the average business performance compared to control ( β “ 0.19 s.d., p “ 0.07, 95% CI = r´0.02, 0.38s), though this effect is noisier given the long right tail of our business performance outcomes." (p. 9)

> "We find initially high-performing entrepreneurs experience a 0.27 s.d. larger causal effect ( p “ 0.013, 95% CI = r´0.06, 0.48s) from the AI assistant compared to initial low performers." (p. 10)

> "Table A12 shows that our negative point estimate among low performers is equivalent to an approximately 8% drop in profits or revenue among low performers, while our positive point estimate among high performers is equivalent to an approximately 15% increase in profits or revenue." (p. 11)

### Evidence fields

#### Knowledge / education

Doing this work at all required already owning and operating a real business and knowing it from the inside: its products, prices, costs, stock, suppliers, staff, premises, customer flow and local competition, plus enough grasp of weekly and monthly revenue and profit to report them in surveys. Participants were owner-operators of Kenyan micro and small firms in food and beverage, clothing, agriculture, IT/cybershops, cosmetics, tailoring, transport and similar sectors; median age 26, most firms one year old or less, 64% with no employees, 53% college-completed and 90% with at least some college, and 36% reporting weekly ChatGPT use before the study. The work was conducted in written English over WhatsApp, so functional literacy and smartphone messaging skill were prerequisites. Scaffolding was thin and generic: a 5–10 minute training page telling participants what the tool was, warning that "Sometimes, the advice may be incorrect or bad. Make sure to think about the advice before you use it," giving two worked examples of a detailed question (a sugarcane farmer, a Nairobi hair salon), one worked example of a chatbot answer, and a two-line summary ("give lots of details about your situation"; "ask follow-up questions"). Control participants instead received ILO manuals covering generating a business idea, starting a business, and writing a business plan (market research, sales estimation, product costing, sales planning, start-up capital). No accounting, marketing, operations or strategy training was delivered, and no knowledge test was administered. After that scaffolding, a participant still had to supply every fact about their own firm, judge whether a generic suggestion applied to their own market, and know enough about their own operations to carry a change out.

#### Goal / path specification

The stated objective was open-ended and self-set: improve the performance and profitability of your own business, with the tool described as "a business mentor that you can chat with any time you want" that "provides custom advice to improve the performance of your business." No problem was assigned, no route was prescribed, and there was no submission or defined done-state — participants were only told they might find it helpful to chat "at least a few times a week." Every step of the route was discovered by the participant: whether to engage at all (47 of 322 treated participants never sent a message), what problem to raise, how to frame it, how many exchanges to have (mean 17.1 messages, median about 9, maximum 402), which of the three-to-five enumerated suggestions in each reply to explore via a numeric follow-up, which of the roughly 24 suggestions received over the study to act on, and how to implement it in a live firm. Question topics spanned identifying new business opportunities (~19% of questions), livestock and farm management (~15–18%), financial management, business planning and growth, customer acquisition and retention, marketing, technology and digital payments, inventory and operations, market research, and risk management — so the space of possible routes was wide and the objective admitted many valid approaches simultaneously. Wrong routes were reachable and costly: below-median performers who took up generic advice to cut prices, discount, or spend on advertising ended the period with lower revenue and profit than their control counterparts (−0.09 s.d., ≈ −8%), while above-median performers who pursued firm-specific changes gained (+0.19 s.d., ≈ +15%). Success was defined only after the fact and externally, by the researchers' index of self-reported weekly and monthly revenue and profits across four survey waves.

#### Interdependence

The work contained parts of genuinely different kinds, performed in sequence and repeatedly: composing a question that carried enough context about a specific firm; reading a multi-part reply of three to five enumerated strategies each with benefits and implementation steps (about 166–168 words per answer, over 2,000 words of advice per participant across the study); deciding which suggestion, if any, to keep; and then executing that decision inside a running business — buying stock, changing prices, adding a product or service, marketing, renting equipment, changing processes — which involved money, suppliers, staff and customers rather than text. The conversational portion itself was a homogeneous repeated unit (message → three to five numbered suggestions → optional numeric follow-up returning three to five further tips), with replies arriving within up to about two minutes; participants were warned replies could be slow and to wait. The counterpart could not check anything: it knew only what the entrepreneur typed, had no access to current events or to the firm's books, and gave no correction, verification, or grading of either the question or the implementation. There was no test to rerun and no visible intermediate score. Feedback on whether a chosen change actually worked came only from the business itself over subsequent days and weeks, and was recorded only in 30-day-recall survey waves roughly three to seven weeks apart; a misjudged change — a price cut that did not raise volume, advertising spend that did not convert — therefore surfaced as lower profit at the end of the period rather than during the interaction. Business-change descriptions differed enough between treated and control participants to be classified above chance (61.7% accuracy vs. a 50.5% no-information rate), while questions asked and advice received did not distinguish low from high performers, indicating the divergence arose at the selection-and-implementation stage rather than in the conversation itself.

#### Resources / context

Almost everything needed beyond the instructions had to be supplied by the participant. They brought the firm itself — premises, inventory, working capital, any employees, customer base, supplier relationships — and all firm-specific and local-market knowledge, since nothing about their business was given to them and the assistant learned about it only from what they typed. Acting on any suggestion required their own money, time, and access to local suppliers, markets and customers spread across 44 of Kenya's 47 counties. What was handed to them: a WhatsApp number to text on their own smartphone, small airtime transfers to offset data costs (KSh 30–200 per survey wave), the 5–10 minute training page with worked example questions, intermittent reminder messages, and, for control participants, three ILO business-training PDFs sent over WhatsApp with a link to the remaining six in the series. No data sources, documents, dashboards, bookkeeping software, specialist tools, or research materials were provided, and the assistant had no live internet or current-events access ("The AI assistant chatbot doesn't know what's happening in the world right now"). Work was unsupervised, in the field, over roughly two months of tracking inside a five-month study, with no facilitator, mentor, or colleague involved; only survey responses were collected from participants.

### Extraction confidence and notes

**Confidence: high.**

One task record. The study assigns no bounded exercise: what participants "did" was continue running their own business, with the randomized manipulation being access to a GPT-4 WhatsApp assistant (treatment) or ILO business-training PDFs (control). This was treated as a single open-ended on-the-job task rather than an empty task list, because the study is a randomized field experiment with participant-facing instructions and an assigned engagement expectation ("chat with this AI assistant at least a few times a week"), not observational or telemetry work; it was not split per arm, per question topic, or per outcome. The verbatim instructions come from Appendix D "Training Materials" (pp. 88–90), the only participant-facing instrument reproduced in the paper; the post-treatment free-text prompt (p. 123) is an outcome instrument, labelled as such above. The assistant's system prompt (p. 87) was given to GPT-4, not to participants, so it is reported separately rather than as participant instructions. Per-subgroup Ns for the median split are not stated separately (640 randomized; 322 AI / 318 control; 622 completed the full panel; 275 treated participants messaged the assistant at least once). The LaTeX ligature artifacts described at the top of this file appear inside statistical quotes because the quotes reproduce the PDF text layer exactly.
