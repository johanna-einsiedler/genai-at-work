# Neutral task cards — preview

10 papers; written by `scripts/extraction/task_card.py` (24 Nov 2026). Each card: the task, what was done, who did it, and verified passages from the paper; no dimension labels, no scores.

## When Influencers Delegate Replies: How Social AI Agents Shape User Engagement  `0127d35cdad2`

### T1 · commenting on posts from the same influencer

**What was done.** Users interacted with an influencer by leaving comments on their posts on Weibo.

**Who did it.** A total of 22,645 Weibo users who commented on first-day posts of influencers.

- (p. 9) “We then construct a user-day panel spanning July 1 to August 31, 2024, capturing the daily count of posts from the same influencer that each user commented on.”
- (p. 9) “Our outcome variable, CommentedPosts, captures user commenting behavior, measured by the daily number of posts from an influencer that a user comments on.”

### T2 · content creation and posting on Weibo

**What was done.** Influencers published original posts, video posts, and promotional posts on the social media platform.

**Who did it.** 17,359 top influencers on Weibo across domains like fashion, beauty, and sports.

- (p. 14) “we conduct an influencer-level DID analysis comparing content creation patterns between adopting influencers and a matched set of nonadopters, in terms of (a) original posts, (b) video posts, and (c) promotional posts they produced.”
- (p. 8) “By monitoring these rankings over four consecutive weeks in August 2024, we compile a data set of 17,359 top influencers. Notably, only high-profile influencers with substantial reach, such as at least 300,000 total post views in a month, are eligible for the AI agent feature.”

### T3 · commenting on posts from the same influencer

**What was done.** Users wrote comments on both sponsored and nonsponsored posts published by the influencer.

**Who did it.** 22,645 Weibo users who interacted with sponsored and nonsponsored posts from influencers.

- (p. 14) “Using this classification, we construct two outcome variables: CommentedSponsoredPosts and CommentedNonSponsoredPosts, which capture the number of sponsored and nonsponsored posts a user comments on, respectively.”
- (p. 14) “Because Weibo does not provide an explicit sponsorship label, we use GPT-4o-mini to classify posts as sponsored based on the presence of brand names, product references, company mentions, or marketing campaign terms.”

### T4 · commenting on posts from the same influencer

**What was done.** Users engaged with an influencer's content by leaving comments under their daily posts.

**Who did it.** Active users on the Weibo platform who formed the treatment and control groups.

- (p. 3) “We then track each user’s engagement by counting the number of posts from the same influencer that the user comments on each day, yielding a user-day panel for our analysis.”
- (p. 8) “Once the AI agent is activated, when the influencer publishes a new post, the social AI agent, trained on the influencer’s prior content, automatically reviews all comments under the post and selects some to reply to.”

## Generative AI at Work  `0c76071b5bb3`

### T1 · answering technical support questions

**What was done.** Agents provided chat-based support to customers using business process software, diagnosing underlying issues and finding appropriate solutions. They also had to manage customer frustration while determining the correct technical steps to resolve the problems.

**Who did it.** The study observed 5,179 chat-based technical support agents, the majority located in the Philippines, working for a Fortune 500 enterprise software company.

- (p. 11) “Chats are randomly assigned, and support sessions are relatively lengthy, averaging 40 minutes, with much of the conversation spent trying to diagnose the underlying technical problem.”
- (p. 11) “When confronted with an issue such as “I can’t login,” an AI/agent must identify which types of underlying problems are most likely to lead a customer to be unable to log in and think about which solutions typically resolve these problems (“Can you check that caps lock is not on?”).”
- (p. 12) “Agents work individually, and the quality of their output does not directly affect others. Agents are paid an hourly wage and bonuses based on their performance relative to other agents.”

## Examining the Impact of Generative AI on Users’ Voluntary Knowledge Contribution: Evidence from a Natural Experiment on Stack Overflow  `0fbed6566882`

### T1 · Voluntary knowledge contribution on Stack Overflow

**What was done.** Users generated textual answers to programming questions posted by others on the Stack Overflow platform. Some users incorporated generative AI into this process, generating responses with ChatGPT and potentially modifying them before submission.

**Who did it.** The participants were 223,696 users on the Stack Overflow platform, primarily developers and programmers.

- (p. 21) “The decision to  adopt generative AI tools may de pend on user-level characteristics (such as the tenure of users in answering questions and the cumulated number of questions they ask ) and question-level characteristics (such as the question length, polarity, subjectivity, readability, and topics  obtained by running LDA with the detailed process shown in Online Appendix H).”
- (p. 25) “Furthermore, intensive ChatGPT usage can impose a cognitive burden on users, particularly when they need to process and potentially modify numerous answers generated by ChatGPT during intensive usage periods.”
- (p. 26) “A plausible explanation is that when users employ generative AI tools, their responses may resemble AI -generated content, which often lacks the interactive and dialogic qualities ch aracteristic of human contributions. Although AI-generated content (or content resembling it) may demonstrate higher technical accuracy, it often feels more transactional and less engaging.”

## Human-AI Skill Drift: Do AI Copilots Enhance Expertise Or Create Cognitive Dependency?  `2e9dc89ab492`

### T1 · AI-assisted knowledge work and independent skill assessments

**What was done.** Participants completed tasks in consulting analysis, software development, or academic writing using assigned levels of AI assistance. They also performed monthly unannounced probe tasks without AI tools to demonstrate their domain capabilities.

**Who did it.** Two hundred twenty-five management consultants, software developers, and academic researchers with at least six months of tenure participated.

- (p. 4) “Participants were randomly assigned to conditions stratified by knowledge work context (consulting analysis, software development, academic writing) and prior expertise level (junior: < 3 years experience; senior: ≥ 3 ye ars experience) to ensure balanced distribution of key covariates across conditions.”
- (p. 5) “Independent Task Performance (ITP) was assessed through monthly unannounced no -AI probe tasks in which participants completed domain-relevant tasks without any AI assistance; performance was assessed by expert raters blind to condition assignment.”
- (p. 5) “Error Detection Rate measured accuracy on AI -generated outputs deliberately seeded with domain -specific errors at three severity levels. Learning Retention Score assessed retention of domain knowledge and procedural skills via monthly diagnostic assessments.”

## The Productivity Effects of Generative AI: Evidence from a Field Experiment with GitHub Copilot  `3cd43a897d0a`

### T1 · Software development at Microsoft

**What was done.** Developers worked on building software products and services, engaging in engineering, designing, and testing. They tracked smaller changes in their code and submitted pull requests for review by others before merging.

**Who did it.** The participants were 1,749 software developers at Microsoft, ranging from entry-level developers to team managers.

- (p. 6) “The developers work on building a wide range of software within Microsoft, with tasks that include engineering, designing, and testing software products and services. They occupy various positions in the company, ranging from entry-level developers to team managers. They may work in a team or individually, depending on their task and team structure.”
- (p. 9) “Modern software development is organized through version control software. This has the advantage that internally defined goals and tasks are tracked and made visible to outside observers. Both participating organizations use GitHub, a version control software offered by Microsoft.”
- (p. 10) “Before a ‘pull’ is requested, a developer will work separately on her code, tracking smaller changes through ‘commits.’ The pull request will lead to a review of this code, often by a more senior software developer. If this review is passed, the code will be merged and thereby become part of the larger software project.”

### T2 · Software development at Accenture

**What was done.** Developers wrote and modified software code, tracking their individual changes through commits. They then submitted pull requests to have their completed tasks reviewed by others before the code was merged into the larger project.

**Who did it.** The participants were 311 software developers working in Accenture offices located in Southeast Asia.

- (p. 9) “Modern software development is organized through version control software. This has the advantage that internally defined goals and tasks are tracked and made visible to outside observers. Both participating organizations use GitHub, a version control software offered by Microsoft.”
- (p. 10) “Before a ‘pull’ is requested, a developer will work separately on her code, tracking smaller changes through ‘commits.’ The pull request will lead to a review of this code, often by a more senior software developer. If this review is passed, the code will be merged and thereby become part of the larger software project.”

## Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality  `43d60f4bf29e`

### T1 · Conceptualizing a niche footwear idea and steps

**What was done.** Participants conceptualized a new footwear product for an underserved market and outlined all steps from prototyping to market entry. They generated ideas, segmented the market, drafted press releases, and wrote inspirational memos.

**Who did it.** The participants were 385 management consultants from BCG with undergraduate degrees from top universities.

- (p. 7) “In this experimental task, participants were tasked with conceptualizing a footwear idea for niche markets and delineating every step involved from prototype description to market segmentation to entering the market.”
- (p. 7) “These tasks spanned various domains, categorizable into four types: creativity (e.g., “Propose at least 10 ideas for a new shoe targeting an underserved market or sport.”), analytical thinking (e.g., “Segment the footwear industry market based on users.”), writing proficiency (e.g., “Draft a press release marketing copy for your product.”), and persuasiveness (e.g., “Pen an inspirational memo to employees detailing why your product would outshine competitors.”).”

### T2 · Solving business problems using interviews and data

**What was done.** Participants analyzed brand performance using financial data and interview notes to provide actionable strategic recommendations to a chief executive officer. They pinpointed which brand had the highest growth potential and suggested actions for improvement.

**Who did it.** The participants were 373 management consultants from BCG with undergraduate degrees from top universities.

- (p. 11) “To be able to solve the task correctly, participants would have to look at the quantitative data using subtle but clear insights from the interviews. Although the spreadsheet data alone were designed to seem to be comprehensive, a careful review of the interview notes revealed crucial details.”
- (p. 12) “The focus transitioned from the examination of the company’s distribution channels to brand analysis, with subjects having to analyze the company’s brand performance. Similarly to the assessment task, participants used insights from interviews and financial data to provide recommendations to the CEO.”

## If ChatGPT can do it, where is my creativity? generative AI boosts performance but diminishes experience in creative writing  `baeee8aad587`

### T1 · Creative writing task

**What was done.** Participants wrote a short piece to propose uses for a hypothetical printer from the future. They were given ten minutes to list distinct uses while minimizing grammar errors and maximizing writing clarity.

**Who did it.** The final sample consisted of 225 undergraduate and postgraduate students from a university in the United Kingdom.

- (p. 5) “The creative writing task involved describing uses for a hypothetical " printer that can print anything in 2097 ″ within a 10-min time limit by writing a short piece (approx. 100 words), "to best demonstrate their creativity and writing quality".”
- (p. 5) “Creativity was measured by the number of unique uses proposed, corresponding to the instruction, " describe as many unique uses as possible for this printer, AND do so as quickly as possible in 10 minutes ".”
- (p. 5) “The writing quality requirement instructed participants to " minimise grammar errors (e.g., spelling, grammar, and punctuation), AND maximise clarity of the writing (e.g., word choice, sentence structure, tone adjustments) ".”
- (p. 5) “the experiment used a between-subjects design to randomly assign participants into one of two treatment conditions: the control condition (these participants were forbidden from using ChatGPT for the task) and the experimental condition or ‘AI group ’ (these participants were explicitly asked to make sure they used ChatGPT for the task).”

## Generating creativity through ChatGPT: an empirical investigation in open innovation platforms  `c0fbc23e20bc`

### T1 · Posting works and interactions on Hacker News

**What was done.** Users submitted links to their own technological creations, such as websites or applications. They also interacted by voting, reading detailed descriptions, and commenting on the works shared by others.

**Who did it.** The participants were 11,048 IT entrepreneurs, founders, and developers.

- (p. 6) “This platform allows IT entrepreneurs and founders to freely share their creations, such as websites, apps, plugins, and receive feedback and opinions from other users.”
- (p. 6) “In the “show” module of Hacker News, users submit links to their creations, and all other users can vote and comment on them. Based on the voting system, works that meet certain criteria can be ranked on the front page of the website, while those that don’t make the cut are quickly replaced by others.”
- (p. 6) “By clicking on the title of a work, users can directly navigate to the page showcasing the creation. Clicking on the comment button allows users to comment and see the title, the detailed description, and discussions of the work, providing users with a better understanding of the work.”

## How Generative AI Impacts Content Engagement: Evidence from an Online Learning Platform  `dcc8d850190c`

### T1 · writing weekly discussion posts

**What was done.** Participants contributed one text post each week to their course's online discussion forum on an assigned topic. Depending on their assigned group, they generated the content manually or by using an artificial intelligence tool with or without subsequent editing.

**Who did it.** The participants were 452 learners enrolled in an eight-week online degree program course at a large public university in the United States.

- (p. 11) “Beginning in Week 2, participants were required to contribute a post each week to the course’s discussion forum on an assigned topic. The discussion topics were identical across all participants and are listed in Web Appendix Table W1.”
- (p. 10) “Each post in the Yellowdig community primarily contains text. Users can engage with the posted content either by commenting below the original post or by reacting to it (e.g., likes) similar to any social media platform.”
- (p. 11) “Participants were randomly assigned at the individual level to one of three conditions that varied how they were encouraged to craft their discussion posts.”

### T2 · drafting a discussion post on data storytelling

**What was done.** Participants wrote a short forum post about establishing an emotional connection through data storytelling, acting as students in an online data visualization course. They used a custom text box interface that either allowed them to prompt an artificial intelligence system or required them to write it entirely themselves.

**Who did it.** The participants were 178 individuals in the United States recruited through the online platform Prolific.

- (p. 18) “Imagine you are a student enrolled in an online course on communicating with data. As part of this course, you are expected to engage in weekly reflections on the topics covered.”
- (p. 19) “In theAI-onlyandAI-assistedconditions, participants are presented with a text box through which they could write a prompt to ChatGPT and generate the post instead of writing and submitting it directly”
- (p. 19) “In theAI-onlycondition, they could revise the post once by sending an additional prompt. In theAI-assisted condition, they could send additional prompts up to ten times.”

### T3 · evaluating forum posts

**What was done.** Participants read four forum posts purportedly written by learners in a data visualization course and rated each one on multiple dimensions using nine-point scales. They also had the option to leave comments or click reaction buttons on the posts.

**Who did it.** The sample comprised 599 respondents recruited from Prolific who evaluated the generated posts.

- (p. 21) “Each participant evaluated four posts (one from each condition in random order, i.e.,AI-assisted/Human× Disclosure/No disclosure), yielding 2,396 within-subject observations.”
- (p. 21) “Participants had the option to interact with the posts through reactions (i.e., ‘Like?’ or ‘Interesting?’ buttons) or through commenting below the post. In the forum simulation, each post appeared with a randomly generated anonymous author ID.”
- (p. 21) “Additionally, we asked participants to rate each post on the two dimensions of interest using 1-9 Likert-type scales: informativeness (well-written, educational, informative; Sundar 1999,α=.947) and complexity (long, wordy, complex; Wasdahl 2024;α=.908).”

### T4 · drafting a discussion post on digital marketing

**What was done.** Participants drafted a short post answering how consumer interactions with brands vary across digital platforms. Some were required to use a fixed number of artificial intelligence prompts, some wrote it manually, and others chose between the two methods.

**Who did it.** There were 250 participants recruited from Prolific who completed the post generation task.

- (p. 27) “Similar to the previous study, participants were asked to draft a post on a topic related to digital marketing, i.e.,“How do the ways consumers interact with brands differ across various digital platforms (e.g., Google Search vs. TikTok, Pinterest vs. Facebook, Instagram vs. an online newspaper?”in about 80-150 words”
- (p. 27) “As before, in the AI conditions, participants could prompt our AI system directly for crafting posts. However, unlike Study 2, we enforced that they must use all prompts available to them (i.e., one prompt inAI-onlyand three prompts in the AI-assistedcondition).”
- (p. 27) “We introduced a Choicecondition in which participants were asked to choose between writing the post on their own and using the AI assistant. Depending on the option they chose, participants were then taken to the AI or human text box screens”

### T5 · evaluating forum posts on digital marketing

**What was done.** Participants read four digital marketing discussion posts from different experimental conditions and rated them on scales for informativeness, readability, and engagement. They were also provided with options to react to the posts using specific buttons.

**Who did it.** The sample consisted of 790 evaluators recruited on the Prolific platform.

- (p. 28) “Because each evaluator rated four posts (one per condition), this yielded 3,160 observations at the post-rater level. Each evaluator rated one post from each condition (AI-only,AI-assisted,Choice, Human) in randomized order.”
- (p. 30) “For each post, participants rated informativeness (α= .96), complexity (α= .94), and overall perceived engagement (α = .94) on multi-item scales (see Web Appendix Table W7).”
- (p. 30) “Like in Study 2, participants also had the option to like or express interest in a post through reaction buttons, a proxy for passive engagement.”

## Supporting Rising-Risk Medicaid Patients Through Early Intervention  `edb4f164dc5c`

### T1 · Intake Administration

**What was done.** Staff processed appointment scheduling requests, social services applications, prior authorizations, and durable medical equipment paperwork for patients.

**Who did it.** Care coordinators, community health workers, and advanced practice pharmacists or pharmacy technicians.

- (p. 9) “2. Administrative burden: We handled large volumes of appointment scheduling requests, social services applications, and prior authorization or durable medical equipment paperwork.”
- (p. 11) “The tool directs the pharmacist and primary care provider to the first-line agents on their health plan’s formulary, then provides the appropriate language for documentation required for the prior authorization for a specific medication and health plan if, indeed, the first-line agent has failed.”
- (p. 12) “advanced practice pharmacists/pharmacy technicians to assist with prescription rejections, mail order medications, pill packs, and medication adherence, and to offload prior authorization or durable medical equipment paperwork from providers.”

### T2 · Community-Based Early Intervention

**What was done.** Team members engaged directly with patients in their communities to help them achieve clinical treatment plans and address personal social goals.

**Who did it.** Community health workers with lived experience in patients' neighborhoods, and licensed social worker therapists.

- (p. 7) “The teams were deployed in each community to offer services tailored to individual patient needs, including appointment scheduling and accompaniment to health care visits, needs assessments, goal setting, social service referrals, medication and equipment support, and behavioral health therapy.”
- (p. 8) “The primary care partner was always in charge of diagnosis and treatment decisions; the early-intervention Waymark team was charged with assisting the patients in meeting the goals identified by the primary care provider’s treatment plan, and additional social goals identified by the patient themselves.”
- (p. 12) “In care delivery, community health workers acted as primary patient contacts and accompanied patients to appointments, while care coordinators liaised between the intervention team and primary care practices, adapting to each practice’s unique workflows, record systems, and existing programs to provide a single point of contact to primary care providers and their staff.”

### T3 · Quality Metric Improvement

**What was done.** Staff tracked patient data and coordinated care to ensure that specific preventive and clinical health measures, such as HEDIS metrics, were met.

**Who did it.** Care delivery teams, including community health workers, care coordinators, and a specialized care model team.

- (p. 8) “To reduce the burden on providers of needing to record and communicate with each patient’s community health worker, a single care coordinator was assigned to each practice to know the workflows, protocols, and preferences of each provider, and to be the practice’s single point of contact.”
- (p. 8) “For example, while a patient was contacted and engaged due to having an open HEDIS gap in care such as a mammogram appointment, the provider highlighted that their primary concern was the patient’s increasing alcohol use, and the Waymark team was able to conduct a home visit to assess the degree of use outside the clinic, then communicated the information to the provider, which resulted in initiation of cognitive behavioral therapy with the Waymark therapist.”
- (p. 9) “1. Data discrepancies: We had to reconcile differences in care gap data between practice EHRs and health plan claims, as well as correct inaccuracies in contact information in eligibility data.”

### T4 · Patient Outreach and Engagement

**What was done.** Staff identified the best times and locations to contact patients who had acute care needs or gaps in care, using notifications and social data.

**Who did it.** Patient-facing Waymark staff, including community health workers and therapists.

- (p. 9) “3. Timely patient contact: We had to identify the optimal time and location to contact patients, as opposed to cold-calling or performing random door-to-door outreach.”
- (p. 9) “For outreach prioritization, we utilized ADT feeds to notify team members within 15 minutes of a patient arriving in the ED or hospital, aiding in-person engagement of patients in crisis and those with poor contact information.”
- (p. 10) “To systematize proactive outreach for sociomedical interventions, we developed a series of machine learning models using Medicaid utilization and social determinant data.”
