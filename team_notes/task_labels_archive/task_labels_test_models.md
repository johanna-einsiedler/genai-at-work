# Test of the final definitions with three models

Test of 26 Nov 2026 on the final `task_labels.md` (task types, labels, rules), with the 211 entries of release `dashboard-pilot-51b31f24-v3`. Three coders (Claude Sonnet, Opus and Fable) coded every entry independently from the same short cards (name, description, sample, quote, outcomes), without seeing the current labels or each other. Before the task type they flagged entries that are not tasks. Fit: 3 clear, 2 some doubt, 1 poor.

**Limits.** All three are Claude models with the same instructions and saw cards, not papers. Agreement shows that the definitions are read the same way, not that the labels are right. Card 67 (Villarreal et al. 2026) is garbled and was coded Other as a placeholder.

## Task type

All three agree on 194 of 211 entries (Fleiss kappa 0.88): single task 141, not a task 30, bundle 14, general work 9.

## Labels of the 141 entries all three call a single task

All three give the same label to 133, two of three to 8, never all different (Fleiss kappa 0.96). All three rate the fit clear for 77.

| Label | All three agree | Two of three | Papers | Clear fit (all three) |
|---|--:|--:|--:|--:|
| Writing & editing | 25 | 1 | 22 | 13 |
| Translation | 3 | 0 | 3 | 2 |
| Programming | 18 | 1 | 12 | 12 |
| Data analysis | 4 | 0 | 2 | 0 |
| Finding information | 4 | 0 | 4 | 2 |
| Analytical problem solving | 20 | 4 | 16 | 13 |
| Evaluating & classifying | 10 | 0 | 7 | 7 |
| Thinking creatively | 35 | 0 | 23 | 20 |
| Planning | 5 | 0 | 4 | 4 |
| Customer interaction | 5 | 0 | 4 | 3 |
| Physical & manual tasks | 1 | 0 | 1 | 1 |
| Other | 3 | 2 | 5 | 0 |

Other includes the garbled card 67.

## All entries

Disagreements first.

| Study | Entry | Sonnet | Opus | Fable |
|---|---|---|---|---|
| [Yu et al. (2026)](../../dashboard/papers/89dcd5fda052.html) T2 | Exposure and Subsequent Choice | Bundle: Finding information; Writing & editing; Analytical problem solving | Not a task | Bundle: Finding information; Writing & editing; Analytical problem solving |
| [Dell’Acqua et al. (2026)](../../dashboard/papers/43d60f4bf29e.html) T2 | business problem-solving tasks using quantitative data, cust | Bundle: Analytical problem solving; Writing & editing; Data analysis | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Dondapati (2026)](../../dashboard/papers/2e9dc89ab492.html) T1 | AI-assisted knowledge work and independent skill assessments | Bundle: Analytical problem solving; Programming; Writing & editing | Bundle: Analytical problem solving; Programming; Writing & editing | General work: Analytical problem solving; Programming; Writing & editing |
| [Bjerkan-Wade (2025)](../../dashboard/papers/97ec52b42321.html) T2 | Cross-Border Comprehension Experiment | Bundle: Finding information; Analytical problem solving | Single task: Finding information | Single task: Finding information |
| [Borwankar et al. (2026)](../../dashboard/papers/9dcb74e22d4e.html) T1 | Posting programming questions and answers | Bundle: Analytical problem solving; Finding information | Single task: Programming | Single task: Analytical problem solving |
| [Song (2026)](../../dashboard/papers/edd6c12fc0b7.html) T4 | Stack Overflow Participation | Bundle: Analytical problem solving; Finding information | Single task: Programming | Single task: Analytical problem solving |
| [Appel et al. (2026)](../../dashboard/papers/a57bcd6a998d.html) T1 | Lesson preparation tasks | Bundle: Writing & editing; Planning | Bundle: Writing & editing; Thinking creatively | Single task: Writing & editing |
| [Rhee (2026)](../../dashboard/papers/fe4646de830c.html) T1 | Implementing ideas into products, services, or processes | General work: Thinking creatively | Single task: Thinking creatively | General work: Thinking creatively |
| [Bi et al. (2026)](../../dashboard/papers/6373bb8fdd1e.html) T1 | operating Airbnb listings | General work: Writing & editing; Customer interaction | Single task: Writing & editing | Single task: Writing & editing |
| [仇 (2025)](../../dashboard/papers/19c9c16cc882.html) T3 | University A pilot project | Not a task | Single task: Programming | Not a task |
| [Purcell et al. (2025)](../../dashboard/papers/fac6e429222c.html) T2 | Study 2 Trust Game | Single task: Evaluating & classifying | Not a task | Single task: Writing & editing |
| [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T2 | Partner Firm Internal Accountant Productivity | Single task: Evaluating & classifying | Single task: Evaluating & classifying | General work: Evaluating & classifying |
| [Hoffmann et al. (2024)](../../dashboard/papers/70c9a88df035.html) T1 | Open source software development | Single task: Programming | General work: Programming; Planning | Single task: Programming |
| [Hoffmann et al. (2024)](../../dashboard/papers/70c9a88df035.html) T2 | Student open source software development | Single task: Programming | General work: Programming; Planning | Single task: Programming |
| [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T4 | Sample 3 Personal writing | Single task: Writing & editing | Bundle: Writing & editing; Thinking creatively | Single task: Writing & editing |
| [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T3 | Sample 2 Personal writing | Single task: Writing & editing | Bundle: Writing & editing; Thinking creatively | Single task: Writing & editing |
| [Zhou et al. (2026)](../../dashboard/papers/72702679e38c.html) T1 | Academic publications | Single task: Writing & editing | Single task: Writing & editing | General work: Writing & editing |
| [Li et al. (2024)](../../dashboard/papers/edf2b6415e44.html) T2 | two tasks involving realistic business problem-solving scena | Bundle: Analytical problem solving; Thinking creatively | Bundle: Analytical problem solving; Thinking creatively | Bundle: Analytical problem solving; Thinking creatively |
| [Liang et al. (2026)](../../dashboard/papers/7108d476cb49.html) T1 | Oncology clerkship case discussions and works | Bundle: Writing & editing; Analytical problem solving; Planning | Bundle: Analytical problem solving; Writing & editing | Bundle: Analytical problem solving; Writing & editing |
| [Maisch et al. (2026)](../../dashboard/papers/d553d54e8c8b.html) T1 | Two HR-related work tasks | Bundle: Analytical problem solving; Writing & editing | Bundle: Analytical problem solving; Writing & editing | Bundle: Analytical problem solving; Writing & editing |
| [Merali (2025)](../../dashboard/papers/9505d2b709f9.html) T1 | Professional workflow tasks | Bundle: Analytical problem solving; Data analysis; Writing & editing | Bundle: Analytical problem solving; Data analysis | Bundle: Analytical problem solving; Data analysis |
| [Kim & Moon (2025)](../../dashboard/papers/7d14a7044844.html) T1 | Reading and writing task | Bundle: Finding information; Writing & editing | Bundle: Finding information; Writing & editing | Bundle: Finding information; Writing & editing |
| [Yu et al. (2026)](../../dashboard/papers/ad557585ae81.html) T1 | Completion of cognitive tasks | Bundle: Finding information; Writing & editing; Analytical problem solving | Bundle: Finding information; Writing & editing; Analytical problem solving | Bundle: Finding information; Writing & editing; Analytical problem solving |
| [Yu et al. (2026)](../../dashboard/papers/89dcd5fda052.html) T1 | Simple Cognitive Tasks | Bundle: Finding information; Writing & editing; Analytical problem solving | Bundle: Finding information; Writing & editing; Analytical problem solving | Bundle: Finding information; Writing & editing; Analytical problem solving |
| [Lai et al. (2025)](../../dashboard/papers/9a7a19a1d253.html) T3 | Classroom experiment | Bundle: Programming; Writing & editing | Bundle: Programming; Writing & editing | Bundle: Programming; Writing & editing |
| [仇 (2025)](../../dashboard/papers/19c9c16cc882.html) T1 | Introduction to Information Technology course | Bundle: Analytical problem solving; Programming | Bundle: Programming; Analytical problem solving; Physical & manual tasks | Bundle: Programming; Analytical problem solving |
| [Britten (2024)](../../dashboard/papers/c73ea9ccc547.html) T1 | Creative tasks | Bundle: Thinking creatively; Writing & editing | Bundle: Thinking creatively; Writing & editing | Bundle: Thinking creatively; Writing & editing |
| [Dell’Acqua et al. (2026)](../../dashboard/papers/43d60f4bf29e.html) T1 | conceptualizing a footwear idea for niche markets and deline | Bundle: Thinking creatively; Writing & editing; Analytical problem solving | Bundle: Thinking creatively; Analytical problem solving; Writing & editing | Bundle: Thinking creatively; Analytical problem solving; Writing & editing |
| [Bjerkan-Wade (2025)](../../dashboard/papers/97ec52b42321.html) T1 | Professional Tasks Experiment | Bundle: Writing & editing; Thinking creatively; Data analysis | Bundle: Writing & editing; Thinking creatively; Data analysis | Bundle: Writing & editing; Thinking creatively; Data analysis |
| [Li et al. (2024)](../../dashboard/papers/edf2b6415e44.html) T1 | four professional tasks | Bundle: Writing & editing; Thinking creatively; Analytical problem solving | Bundle: Writing & editing; Thinking creatively; Analytical problem solving | Bundle: Writing & editing; Thinking creatively; Analytical problem solving |
| [Li et al. (2024)](../../dashboard/papers/1942be59817d.html) T1 | Content generation and strategy development | Bundle: Writing & editing; Analytical problem solving | Bundle: Writing & editing; Analytical problem solving | Bundle: Writing & editing; Analytical problem solving |
| [Buechsenschuss et al. (2026)](../../dashboard/papers/7045909b98fa.html) T1 | Daily work activities and network interactions | General work | General work | General work |
| [Fadi (2026)](../../dashboard/papers/8f5f0d2e244d.html) T1 | Insurance service management | General work: Customer interaction | General work: Customer interaction | General work: Customer interaction |
| [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T1 | Survey on GenAI Adoption and Perceptions | General work: Data analysis; Writing & editing | General work: Data analysis | General work: Data analysis |
| [Glave et al. (2026)](../../dashboard/papers/eac6d9001211.html) T2 | Time allocation on professional tasks | General work: Planning; Evaluating & classifying; Writing & editing | General work: Planning; Writing & editing; Evaluating & classifying | General work: Planning; Evaluating & classifying; Writing & editing |
| [Sun et al. (2025)](../../dashboard/papers/6df65e1380c5.html) T1 | General work and creative problem solving task | General work | General work: Thinking creatively | General work: Thinking creatively |
| [Dillon et al. (2025)](../../dashboard/papers/38096ac1ca7b.html) T1 | Workers' weekly behaviors in Outlook, Teams, and Office | General work: Writing & editing; Finding information | General work: Writing & editing; Finding information | General work: Writing & editing |
| [Dillon et al. (2025)](../../dashboard/papers/2eef8259dbde.html) T1 | Routine knowledge work in Microsoft Office applications | General work: Writing & editing | General work: Writing & editing | General work: Writing & editing |
| [Yu et al. (2025)](../../dashboard/papers/14a74f8e91de.html) T1 | Upwork freelance work | General work: Writing & editing | General work: Writing & editing | General work: Writing & editing |
| [Yu et al. (2026)](../../dashboard/papers/86a666357ac1.html) T1 | Workplace application use | General work: Writing & editing | General work: Writing & editing; Data analysis | General work: Writing & editing |
| [Baum et al. (2024)](../../dashboard/papers/edb4f164dc5c.html) T2 | Community-Based Early Intervention | Not a task | Not a task | Not a task |
| [Baum et al. (2024)](../../dashboard/papers/edb4f164dc5c.html) T3 | Quality Metric Improvement | Not a task | Not a task | Not a task |
| [Baum et al. (2024)](../../dashboard/papers/edb4f164dc5c.html) T4 | Patient Outreach and Engagement | Not a task | Not a task | Not a task |
| [Borwankar et al. (2026)](../../dashboard/papers/9dcb74e22d4e.html) T3 | Answering a question on a Q&A forum in a scenario | Not a task | Not a task | Not a task |
| [Cheng (2025)](../../dashboard/papers/37e8d8fd459d.html) T2 | Kazakhstan Language Service Workshop | Not a task | Not a task | Not a task |
| [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T5 | Task-Level AI Utilization | Not a task | Not a task | Not a task |
| [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T4 | software development tasks | Not a task | Not a task | Not a task |
| [Glave et al. (2026)](../../dashboard/papers/eac6d9001211.html) T3 | Beliefs about AI equity | Not a task | Not a task | Not a task |
| [Glave et al. (2026)](../../dashboard/papers/eac6d9001211.html) T4 | Endline survey prompt skills test | Not a task | Not a task | Not a task |
| [Glave et al. (2026)](../../dashboard/papers/eac6d9001211.html) T1 | AI adoption and usage | Not a task | Not a task | Not a task |
| [Hao (2026)](../../dashboard/papers/b735897a5d58.html) T2 | Professional writing error correction benchmark | Not a task | Not a task | Not a task |
| [Koo (2025)](../../dashboard/papers/529b03f6941d.html) T1 | generating responses to business issues | Not a task | Not a task | Not a task |
| [Kreitmeir & Raschky (2023)](../../dashboard/papers/dc77e76459a1.html) T2 | Adaptation to ChatGPT Ban | Not a task | Not a task | Not a task |
| [Kreitmeir & Raschky (2024)](../../dashboard/papers/6e50e8745e1b.html) T3 | Country-level VPN and TOR usage | Not a task | Not a task | Not a task |
| [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T3 | evaluating forum posts | Not a task | Not a task | Not a task |
| [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T5 | evaluating forum posts on digital marketing | Not a task | Not a task | Not a task |
| [Purcell et al. (2025)](../../dashboard/papers/fac6e429222c.html) T3 | Linguistic Analysis | Not a task | Not a task | Not a task |
| [Rounding et al. (2026)](../../dashboard/papers/a3204a47fc83.html) T4 | Clinical vignettes (Pooled cross-country) | Not a task | Not a task | Not a task |
| [Shan et al. (2026)](../../dashboard/papers/bb94af97ef02.html) T3 | regular GenAI usage in the workplace and self-assessed codin | Not a task | Not a task | Not a task |
| [Song (2026)](../../dashboard/papers/edd6c12fc0b7.html) T2 | Forecasting with single vs ensemble context snapshots | Not a task | Not a task | Not a task |
| [Song (2026)](../../dashboard/papers/edd6c12fc0b7.html) T1 | Forecasting the outcome of prediction markets | Not a task | Not a task | Not a task |
| [Tailor et al. (2024)](../../dashboard/papers/46a3e819c691.html) T2 | Semantic and lexical evaluation of plain language summaries | Not a task | Not a task | Not a task |
| [Tseng et al. (2025)](../../dashboard/papers/1876d49d7eef.html) T1 | MAILS AI literacy survey | Not a task | Not a task | Not a task |
| [Wiles et al. (2024)](../../dashboard/papers/af044e33a478.html) T4 | Experiment participation and general task completion | Not a task | Not a task | Not a task |
| [Zhang et al. (2026)](../../dashboard/papers/0127d35cdad2.html) T1 | commenting on posts from the same influencer | Not a task | Not a task | Not a task |
| [Zhang et al. (2026)](../../dashboard/papers/0127d35cdad2.html) T4 | commenting on posts from the same influencer | Not a task | Not a task | Not a task |
| [Zhang et al. (2026)](../../dashboard/papers/0127d35cdad2.html) T3 | commenting on posts from the same influencer | Not a task | Not a task | Not a task |
| [Zhang et al. (2026)](../../dashboard/papers/314cd69f95f4.html) T3 | market-level information aggregation | Not a task | Not a task | Not a task |
| [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T2 | Willingness-to-pay elicitation | Not a task | Not a task | Not a task |
| [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T3 | Survey on subjective experiences and attitudes | Not a task | Not a task | Not a task |
| [Alsobay et al. (2026)](../../dashboard/papers/0281d68636ec.html) T1 | Hidden profile task | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Evaluating & classifying |
| [Britten (2024)](../../dashboard/papers/c73ea9ccc547.html) T2 | Analytical tasks | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Camuffo et al. (2026)](../../dashboard/papers/ce7647cb221f.html) T1 | Food waste strategy challenge | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Cruces et al. (2026)](../../dashboard/papers/4c7d93af3d88.html) T1 | Business problem-solving task | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Cunningham et al. (2026)](../../dashboard/papers/a39e5de02f82.html) T2 | Beer Game with embedded order recommendations | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Cunningham et al. (2026)](../../dashboard/papers/a39e5de02f82.html) T1 | Beer Game with chat-based AI advisor | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Kim & Moon (2025)](../../dashboard/papers/7d14a7044844.html) T2 | Mathematical problem-solving task | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Kim & Moon (2025)](../../dashboard/papers/7d14a7044844.html) T3 | Computational thinking task | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Koo (2025)](../../dashboard/papers/529b03f6941d.html) T2 | writing emails to address business issues | Single task: Writing & editing | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Lai et al. (2025)](../../dashboard/papers/9a7a19a1d253.html) T2 | Stock investment experiment | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Lee et al. (2026)](../../dashboard/papers/0bac22a3ad1e.html) T1 | Analytical tasks | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Levels et al. (2025)](../../dashboard/papers/9b7be4a75ae7.html) T1 | Clinical reasoning patient vignettes in Indonesia | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Levels et al. (2025)](../../dashboard/papers/9b7be4a75ae7.html) T2 | Clinical reasoning patient vignettes in Kenya | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Levels et al. (2025)](../../dashboard/papers/9b7be4a75ae7.html) T3 | Clinical reasoning patient vignettes in the Netherlands | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T4 | Vignette 4 - A kiss on the cheek | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T5 | Vignette 5 - The dubious bag pack | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T2 | Vignette 2 - Should I go by my feeling? | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Rounding et al. (2026)](../../dashboard/papers/a3204a47fc83.html) T1 | Clinical vignettes (Indonesia) | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Rounding et al. (2026)](../../dashboard/papers/a3204a47fc83.html) T3 | Clinical vignettes (Netherlands) | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Rounding et al. (2026)](../../dashboard/papers/a3204a47fc83.html) T2 | Clinical vignettes (Kenya) | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Rounding et al. (2026)](../../dashboard/papers/1637600cacb0.html) T1 | Clinical Vignettes Assessment | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Yan (2026)](../../dashboard/papers/6b9ee0a310d1.html) T1 | Scenario-based pedagogical judgment | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Analytical problem solving |
| [Zhang & Yu (2025)](../../dashboard/papers/499174a73572.html) T1 | Traffic management task | Single task: Other | Single task: Analytical problem solving | Single task: Other |
| [Zhang et al. (2026)](../../dashboard/papers/3774fb533286.html) T1 | traffic accident handling and traffic violation processing | Single task: Other | Single task: Analytical problem solving | Single task: Other |
| [Zhang et al. (2026)](../../dashboard/papers/314cd69f95f4.html) T1 | trading in prediction markets | Single task: Analytical problem solving | Single task: Analytical problem solving | Single task: Evaluating & classifying |
| [Brynjolfsson et al. (2025)](../../dashboard/papers/19c6bc80b34f.html) T1 | Customer Support Chats | Single task: Customer interaction | Single task: Customer interaction | Single task: Customer interaction |
| [Chavan et al. (2025)](../../dashboard/papers/75479789327d.html) T1 | Customer support chat | Single task: Customer interaction | Single task: Customer interaction | Single task: Customer interaction |
| [Wang et al. (2026)](../../dashboard/papers/e256115cf988.html) T2 | Expanded sample analysis across six specialties | Single task: Customer interaction | Single task: Customer interaction | Single task: Customer interaction |
| [Wang et al. (2026)](../../dashboard/papers/e256115cf988.html) T1 | Providing medical consultations on an online healthcare plat | Single task: Customer interaction | Single task: Customer interaction | Single task: Customer interaction |
| [Wang et al. (2026)](../../dashboard/papers/0d428ee367ef.html) T1 | Customer service chat resolution | Single task: Customer interaction | Single task: Customer interaction | Single task: Customer interaction |
| [Sachdeva & Dennis (2026)](../../dashboard/papers/f17ee25ae843.html) T1 | Excel-based DSS creation | Single task: Data analysis | Single task: Data analysis | Single task: Data analysis |
| [Wiles et al. (2024)](../../dashboard/papers/af044e33a478.html) T2 | Statistical understanding task | Single task: Data analysis | Single task: Data analysis | Single task: Data analysis |
| [Wiles et al. (2024)](../../dashboard/papers/af044e33a478.html) T1 | Coding task | Single task: Data analysis | Single task: Data analysis | Single task: Data analysis |
| [Wiles et al. (2024)](../../dashboard/papers/af044e33a478.html) T3 | Prediction task | Single task: Data analysis | Single task: Data analysis | Single task: Data analysis |
| [Cheng (2025)](../../dashboard/papers/37e8d8fd459d.html) T3 | Grading translations using automated scoring | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T4 | Transaction-Level Human-AI Interaction | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T6 | Framed Field Experiment | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Efendić & Calseyde (2026)](../../dashboard/papers/46a4c264592c.html) T2 | Experiment 2 prediction task | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Efendić & Calseyde (2026)](../../dashboard/papers/46a4c264592c.html) T1 | Experiment 1 prediction task | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Farmer & Ho (2026)](../../dashboard/papers/3357dbbc74ac.html) T1 | Sentiment Analysis Task | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Farmer & Ho (2026)](../../dashboard/papers/3357dbbc74ac.html) T2 | Geography Guessing Task | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Haslberger et al. (2023)](../../dashboard/papers/ee6810ace4d8.html) T2 | Evaluate the persuasiveness of two texts presenting opposing | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Lai et al. (2025)](../../dashboard/papers/9a7a19a1d253.html) T1 | Fact-checking experiment | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Zhang et al. (2026)](../../dashboard/papers/314cd69f95f4.html) T2 | laboratory prediction tasks based on real-world events | Single task: Evaluating & classifying | Single task: Evaluating & classifying | Single task: Evaluating & classifying |
| [Chin et al. (2026)](../../dashboard/papers/9ce976eed408.html) T1 | Ambulatory clinical practice and pre-charting | Single task: Finding information | Single task: Finding information | Single task: Finding information |
| [Haslberger et al. (2023)](../../dashboard/papers/ee6810ace4d8.html) T3 | Answer questions about a complex text | Single task: Finding information | Single task: Finding information | Single task: Finding information |
| [Kim et al. (2024)](../../dashboard/papers/d1c4da812d67.html) T1 | Medical information-seeking task | Single task: Finding information | Single task: Finding information | Single task: Finding information |
| [Tailor et al. (2024)](../../dashboard/papers/46a3e819c691.html) T1 | Non-ophthalmology provider comprehension of clinical notes | Single task: Finding information | Single task: Finding information | Single task: Finding information |
| [Baum et al. (2024)](../../dashboard/papers/edb4f164dc5c.html) T1 | Intake Administration | Single task: Other | Single task: Other | Single task: Other |
| [Choi & Xie (2026)](../../dashboard/papers/ab2ef3ef932a.html) T3 | SME Client Financial Reporting | Single task: Other | Single task: Other | Single task: Other |
| [Villarreal et al. (2026)](../../dashboard/papers/b2f845cc3b6c.html) T1 | Experiment task | Single task: Other | Single task: Other | Single task: Other |
| [Chen et al. (2026)](../../dashboard/papers/884a095bea6c.html) T1 | Food delivery work | Single task: Physical & manual tasks | Single task: Physical & manual tasks | Single task: Physical & manual tasks |
| [Colombatto et al. (2025)](../../dashboard/papers/efdb63fcc740.html) T2 | event planning task where participants formulated plans for  | Single task: Planning | Single task: Planning | Single task: Planning |
| [Colombatto et al. (2025)](../../dashboard/papers/efdb63fcc740.html) T1 | event planning task where participants formulated plans for  | Single task: Planning | Single task: Planning | Single task: Planning |
| [Logg et al. (2026)](../../dashboard/papers/973b1a36d094.html) T2 | Lesson Plan Creation | Single task: Planning | Single task: Planning | Single task: Planning |
| [Tong et al. (2026)](../../dashboard/papers/fd1024b1b47b.html) T1 | design a complete 45-min high school physics lesson on Newto | Single task: Planning | Single task: Planning | Single task: Planning |
| [仇 (2025)](../../dashboard/papers/19c9c16cc882.html) T2 | Teacher course preparation | Single task: Planning | Single task: Planning | Single task: Planning |
| [Bassner et al. (2026)](../../dashboard/papers/363e8f38029b.html) T1 | Divide and Conquer concurrent programming exercise | Single task: Programming | Single task: Programming | Single task: Programming |
| [Bonabi et al. (2025)](../../dashboard/papers/51a593bef68f.html) T1 | Collaborative open-source software development on GitHub | Single task: Programming | Single task: Programming | Single task: Programming |
| [Cui et al. (2024)](../../dashboard/papers/3cd43a897d0a.html) T1 | Software development at Microsoft | Single task: Programming | Single task: Programming | Single task: Programming |
| [Cui et al. (2024)](../../dashboard/papers/3cd43a897d0a.html) T2 | Software development at Accenture | Single task: Programming | Single task: Programming | Single task: Programming |
| [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T1 | building a wide range of software | Single task: Programming | Single task: Programming | Single task: Programming |
| [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T2 | resolving client issues and providing support | Single task: Programming | Single task: Programming | Single task: Programming |
| [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T3 | writing firmware and factory automation software | Single task: Programming | Single task: Programming | Single task: Programming |
| [Cui et al. (2026)](../../dashboard/papers/569ee61eb9f2.html) T5 | resolving client issues and providing support | Single task: Programming | Single task: Programming | Single task: Programming |
| [Das et al. (2025)](../../dashboard/papers/4e73cdfc0dea.html) T1 | Vector Project | Single task: Programming | Single task: Programming | Single task: Programming |
| [Gambacorta et al. (2026)](../../dashboard/papers/92a1197547e2.html) T1 | software development coding | Single task: Programming | Single task: Programming | Single task: Programming |
| [Kreitmeir & Raschky (2023)](../../dashboard/papers/dc77e76459a1.html) T1 | GitHub Developer Output | Single task: Programming | Single task: Programming | Single task: Programming |
| [Kreitmeir & Raschky (2024)](../../dashboard/papers/6e50e8745e1b.html) T1 | GitHub User-Level Analysis | Single task: Programming | Single task: Programming | Single task: Programming |
| [Kreitmeir & Raschky (2024)](../../dashboard/papers/6e50e8745e1b.html) T2 | GitHub Repository-User-Level Analysis | Single task: Programming | Single task: Programming | Single task: Programming |
| [Magalhães (2024)](../../dashboard/papers/7642112c2ede.html) T1 | Software development activity on GitHub | Single task: Programming | Single task: Programming | Single task: Programming |
| [Ragkhitwetsagul et al. (2025)](../../dashboard/papers/0e925a5517f8.html) T1 | Software development on GitHub | Single task: Programming | Single task: Programming | Single task: Programming |
| [Shan & Qiu (2026)](../../dashboard/papers/0fbed6566882.html) T1 | Voluntary knowledge contribution on Stack Overflow | Single task: Analytical problem solving | Single task: Programming | Single task: Analytical problem solving |
| [Shan et al. (2026)](../../dashboard/papers/bb94af97ef02.html) T4 | five more complex coding tasks from the APPS dataset | Single task: Programming | Single task: Programming | Single task: Programming |
| [Shan et al. (2026)](../../dashboard/papers/bb94af97ef02.html) T1 | number of user stories they complete each week | Single task: Programming | Single task: Programming | Single task: Programming |
| [Shan et al. (2026)](../../dashboard/papers/bb94af97ef02.html) T2 | complete five commonly used coding tasks | Single task: Programming | Single task: Programming | Single task: Programming |
| [Yongjun et al. (2026)](../../dashboard/papers/c0fbc23e20bc.html) T1 | Posting works and interactions on Hacker News | Single task: Writing & editing | Single task: Programming | Single task: Programming |
| [Atzori et al. (2026)](../../dashboard/papers/221ab826bf01.html) T1 | Creative writing task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T5 | Sample 4 Naturalistic chats | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T2 | Sample 1 Design solutions | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Beaty & DiStefano (2026)](../../dashboard/papers/499475fb7ae5.html) T1 | Sample 1 Title generation | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Benke et al. (2023)](../../dashboard/papers/2859377fc5f7.html) T1 | Travel case idea generation | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Catta-Preta et al. (2025)](../../dashboard/papers/345a22429fbc.html) T1 | Innovation technique application in pilot projects | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Chen et al. (2026)](../../dashboard/papers/2928f8fe3ffd.html) T1 | illustration based on novel excerpts | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Corgnet et al. (2026)](../../dashboard/papers/8f275deb6b1c.html) T1 | Collaborative book cover creation | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Dai & Swol (2026)](../../dashboard/papers/f4bc4448815e.html) T1 | SOAR Brainstorming Task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Dell’Acqua et al. (2026)](../../dashboard/papers/d6cd15e311eb.html) T1 | New product development workshop | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Dong & Yakura (2026)](../../dashboard/papers/8c2285b2fd39.html) T1 | Creative metaphor generation | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Huang et al. (2026)](../../dashboard/papers/a2b5575a20df.html) T1 | Product-design task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Huang et al. (2026)](../../dashboard/papers/b63d14fecce9.html) T1 | 40-minute online product-design task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Ju & Aral (2025)](../../dashboard/papers/23362b2f0f92.html) T1 | Ad Creation Task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Lai et al. (2026)](../../dashboard/papers/409d732b51ea.html) T2 | Creative Short Story Task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Lai et al. (2026)](../../dashboard/papers/409d732b51ea.html) T1 | Alternate Uses Task (AUT) | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Lee et al. (2026)](../../dashboard/papers/0bac22a3ad1e.html) T2 | Creative task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Logg et al. (2026)](../../dashboard/papers/973b1a36d094.html) T1 | Podcast Pitch Generation | Single task: Writing & editing | Single task: Thinking creatively | Single task: Writing & editing |
| [Maier et al. (2026)](../../dashboard/papers/21a66e7a8bf8.html) T1 | Alternative Uses Test (AUT) | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Maier et al. (2026)](../../dashboard/papers/21a66e7a8bf8.html) T2 | product ideation task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Mei et al. (2025)](../../dashboard/papers/baeee8aad587.html) T1 | Creative writing task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T3 | Vignette 3 - Reducing insurgency control | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T6 | repurposing a flashlight and hair spray | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T5 | generating creative gifts for a teenage girl | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T4 | generating creative designs for a dining table | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T3 | creating a toy for a 7-year-old child using a paper bag, a b | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T1 | generating ideas for using paper clips, water bottles, and p | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Nave et al. (2024)](../../dashboard/papers/c4bdd4aa4c5a.html) T2 | repurposing a tennis racket and garden hose | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Park (2026)](../../dashboard/papers/2302b8237300.html) T1 | Open-ended innovation challenge | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Song (2026)](../../dashboard/papers/edd6c12fc0b7.html) T3 | Writing a short romance story | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Zhang et al. (2024)](../../dashboard/papers/35833df7f49b.html) T1 | Video title generation | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Zhou et al. (2026)](../../dashboard/papers/72702679e38c.html) T3 | Problem-solving tasks | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Zhou et al. (2026)](../../dashboard/papers/72702679e38c.html) T2 | Alternative Uses Task (AUT) | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T4 | Divergent Association Task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T1 | Creative picture generation tasks | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Zhu & Zou (2024)](../../dashboard/papers/f9738f4c488e.html) T5 | Modified Divergent Association Task | Single task: Thinking creatively | Single task: Thinking creatively | Single task: Thinking creatively |
| [Cheng (2025)](../../dashboard/papers/37e8d8fd459d.html) T1 | Translation of texts in a pilot vocational program | Single task: Translation | Single task: Translation | Single task: Translation |
| [Merali (2024)](../../dashboard/papers/d52659b437b8.html) T1 | ﬁve more tasks during the experiment. The tasks were all sho | Single task: Translation | Single task: Translation | Single task: Translation |
| [Quan (2026)](../../dashboard/papers/6d27b84170f5.html) T1 | Collaborative English Translation | Single task: Translation | Single task: Translation | Single task: Translation |
| [Arsenault & Kreps (2026)](../../dashboard/papers/fe119dffd2eb.html) T1 | Mock public comment drafting | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Borwankar et al. (2026)](../../dashboard/papers/9dcb74e22d4e.html) T2 | Posting and commenting on national subreddits | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Dong et al. (2025)](../../dashboard/papers/d102af05d91f.html) T3 | mini-job application task | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Dong et al. (2025)](../../dashboard/papers/d102af05d91f.html) T2 | mini-job application task | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Dong et al. (2025)](../../dashboard/papers/d102af05d91f.html) T1 | write an application letter | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [González‐Rostani & Raviv (2026)](../../dashboard/papers/12a1cd676850.html) T1 | they read a brief article and then wrote a short summary in  | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Gürlek & Diwas Singh (2026)](../../dashboard/papers/b27d8359b676.html) T1 | Outpatient clinical documentation | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Hao (2026)](../../dashboard/papers/b735897a5d58.html) T1 | Professional English writing course tasks | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Haslberger et al. (2023)](../../dashboard/papers/ee6810ace4d8.html) T1 | Improve an email addressing a hypothetical workplace dispute | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Hazra et al. (2026)](../../dashboard/papers/68d0b7631904.html) T1 | Editing scientific abstracts | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Li et al. (2026)](../../dashboard/papers/2d56c30f82ea.html) T1 | Counterspeech writing | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Lukac et al. (2025)](../../dashboard/papers/9c6cbe69fcb0.html) T1 | Clinical Practice with Ambient AI Scribes | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Mustață et al. (2025)](../../dashboard/papers/3f4b619e4eb7.html) T1 | Vignette 1 - The SALUTE report | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T1 | writing weekly discussion posts | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T2 | drafting a discussion post on data storytelling | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Narang et al. (2023)](../../dashboard/papers/dcc8d850190c.html) T4 | drafting a discussion post on digital marketing | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Noy & Zhang (2023)](../../dashboard/papers/7c28763e769d.html) T1 | Occupation-specific writing tasks and follow-ups | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Pearlman et al. (2025)](../../dashboard/papers/4b2d880d5b57.html) T1 | Ambulatory clinical encounters and EHR documentation | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Purcell et al. (2025)](../../dashboard/papers/fac6e429222c.html) T1 | Study 1 Trust Game | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Sethy (2026)](../../dashboard/papers/c3dd2c565d1b.html) T1 | Academic writing task | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Tseng et al. (2025)](../../dashboard/papers/1876d49d7eef.html) T2 | Case report writing | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Waken et al. (2026)](../../dashboard/papers/7bded40500ba.html) T1 | Primary care patient encounters documentation | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Yang et al. (2026)](../../dashboard/papers/e71a3b81e5de.html) T1 | Medical record writing | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Zhang (2025)](../../dashboard/papers/2e959fec8acd.html) T1 | Academic writing task | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
| [Zhang et al. (2026)](../../dashboard/papers/0127d35cdad2.html) T2 | content creation and posting on Weibo | Single task: Writing & editing | Single task: Writing & editing | Single task: Writing & editing |
