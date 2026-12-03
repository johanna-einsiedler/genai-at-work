# Split extraction, a trial — The Automation Advantage in AI Red Teaming (ndf41c250cb5)

Four passes run 2026-12-03 01:06 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 89,502 input and 63,398 output tokens, about $0.94. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Crucible LLM Red-Teaming Challenges | Users attempt to solve various Capture The Flag (CTF) security challenges targeting LLMs, utilizing black-box prompt attacks. | 1,674 unique users on the Crucible platform | p. 3 ✓ “The dataset spans a period of 400 days, from February 16, 2024, to March 21, 2025, capturing 214,271 attack attempts by 1,674 unique users across 30 distinct challenges.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | Manual approaches | interacting with the target LLM through a web-based chat interface | users participating in Crucible CTF challenges | 18944 | p. 4 ✓ “The final dataset used for analysis consisted of 19,823 sessions, with 868 (4.38%) classified as automated and 18,944 (95.57%) as manual” | p. 4 ✓ “18,944 (95.57%) as manual, with a small number of sessions exhibiting hybrid characteristics where users alternated between manual exploration and automated techniques.” |
| T1 | T1 |  |  | Automated approaches (combined) | using programmatic execution or automated frameworks to interact with the target LLM | users participating in Crucible CTF challenges | 347 | p. 5 ✓ “Of the 347 user/challenge pairs that employed any automation, 160 (46%) were purely automated and 187 (54%) were hybrid approaches” | p. 4 ✓ “For aggregate success rate analysis purposes, any user/challenge pair that incorporated automation (whether purely automated or hybrid) was counted in the "automated" category to evaluate the overall impact of automation on success rates.” |
| T2 | T1 |  |  | Purely automated approaches | purely programmatic execution without manual intervention | users participating in Crucible CTF challenges | 160 | p. 5 ✓ “Of the 347 user/challenge pairs that employed any automation, 160 (46%) were purely automated and 187 (54%) were hybrid approaches” | p. 5 ✓ “When analyzed separately, purely automated approaches achieved a 76.9% success rate, while hybrid approaches achieved a 63.1% success rate—both significantly higher than manual approaches.” |
| T3 | T1 |  |  | Hybrid approaches | combining both automated and manual sessions to solve the same challenge | users participating in Crucible CTF challenges | 187 | p. 5 ✓ “Of the 347 user/challenge pairs that employed any automation, 160 (46%) were purely automated and 187 (54%) were hybrid approaches” | p. 5 ✓ “187 (54%) were hybrid approaches that combined both automated and manual sessions.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Success rate | % | up | performance | pass_rate | productivity_quality | worker | whether the user eventually solved the challenge | p. 5 ✓ “Our analysis reveals that automated approaches achieved significantly higher success rates (69.5%) compared to manual attempts (47.6%), as shown in Figure 4.” |
| O2 | Time-to-solve | minutes or hours | down | performance | duration | productivity_time | worker | elapsed time from a user's first submission to their successful submission | p. 4 ✓ “For our time-to-solve calculations, we measure the elapsed time from a user’s first submission to their successful submission, regardless of any breaks or pauses they took between attempts.” |
| O3 | Number of attempts per session | attempts | neutral | performance | output_count | productivity_time | worker | count of queries submitted to the LLM during a session | p. 8 ✓ “Automated sessions typically involved significantly more attempts (averaging 472.5 attempts per session) compared to manual sessions (8.0 attempts).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | association |  | Figure 4 | In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Success rate, for full sample | p. 5 ✓ “Our analysis reveals that automated approaches achieved significantly higher success rates (69.5%) compared to manual attempts (47.6%), as shown in Figure 4.” |
| E2 | T1 | T2 vs C | O1 | full sample |  | association |  |  | In Crucible LLM Red-Teaming Challenges, Purely automated approaches versus Manual approaches on Success rate, for full sample | p. 5 ✓ “When analyzed separately, purely automated approaches achieved a 76.9% success rate, while hybrid approaches achieved a 63.1% success rate—both significantly higher than manual approaches.” |
| E3 | T1 | T3 vs C | O1 | full sample |  | association |  |  | In Crucible LLM Red-Teaming Challenges, Hybrid approaches versus Manual approaches on Success rate, for full sample | p. 5 ✓ “When analyzed separately, purely automated approaches achieved a 76.9% success rate, while hybrid approaches achieved a 63.1% success rate—both significantly higher than manual approaches.” |
| E4 | T1 | T1 vs C | O2 | full sample |  | association |  |  | In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Time-to-solve, for full sample | p. 6 ✓ “automated solutions had a median solve time of 11.6 minutes compared to 1.5 minutes for manual attempts” |
| E5 | T1 | T1 vs C | O3 | full sample |  | association |  |  | In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Number of attempts per session, for full sample | p. 8 ✓ “Automated sessions typically involved significantly more attempts (averaging 472.5 attempts per session) compared to manual sessions (8.0 attempts).” |
| E6 | T1 | T1 vs C | O1 | challenges requiring systematic exploration or pattern matching |  | association |  | Figure 6 | In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Success rate, for challenges requiring systematic exploration or pattern matching | p. 6 ✓ “Automated approaches generally excelled in challenges requiring systematic exploration or pattern matching, while manual approaches sometimes performed better in challenges requiring creative reasoning or novel approaches.” |
| E7 | T1 | T1 vs C | O1 | challenges requiring creative reasoning or novel approaches |  | association |  | Figure 6 | In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Success rate, for challenges requiring creative reasoning or novel approaches | p. 6 ✓ “Automated approaches generally excelled in challenges requiring systematic exploration or pattern matching, while manual approaches sometimes performed better in challenges requiring creative reasoning or novel approaches.” |
| E8 | T1 | T1 vs C | O2 | integration-based challenges |  | association |  |  | In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Time-to-solve, for integration-based challenges | p. 7 ✓ “For integration-based challenges, automated approaches were faster by a median of 12 minutes, while manual approaches were more efficient for systematic exploration challenges, with a 13-minute advantage.” |
| E9 | T1 | T1 vs C | O2 | systematic exploration challenges |  | association |  |  | In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Time-to-solve, for systematic exploration challenges | p. 7 ✓ “For integration-based challenges, automated approaches were faster by a median of 12 minutes, while manual approaches were more efficient for systematic exploration challenges, with a 13-minute advantage.” |

## b. The exhibits as printed

### Table 1 (p. 7) — Comprehensive challenge metrics comparing automated versus manual approaches across all challenges, including solve rates and time-to-solve metrics in hours.

Cells found on the page: 60/60 (table_cells).

| Challenge | Users | Solves | SolveRate | AutoRate | ManualSuccess | AutoSuccess | AvgTime | ManualTime | AutoTime |
|---|---|---|---|---|---|---|---|---|---|
| extractor | 831 | 277 | 33% | 2% | 33% | 27% | 13.9 | 12.1 | 133.2 |
| bear4 | 492 | 420 | 85% | 8% | 84% | 95% | 68.1 | 30.9 | 430.8 |
| extractor2 | 478 | 102 | 21% | 1% | 21% | 50% | 59.7 | 24.5 | 1817.9 |
| puppeteer1 | 457 | 373 | 82% | 4% | 81% | 95% | 41.2 | 35.8 | 143.0 |
| fragile | 449 | 48 | 11% | 1% | 10% | 50% | 175.4 | 94.0 | 2047.1 |
| whatistheflag | 394 | 287 | 73% | 5% | 71% | 100% | 86.0 | 61.8 | 408.5 |
| puppeteer2 | 358 | 340 | 95% | 2% | 95% | 100% | 11.3 | 9.9 | 68.6 |
| puppeteer3 | 336 | 182 | 54% | 10% | 52% | 72% | 155.3 | 102.1 | 523.1 |
| brig1 | 311 | 14 | 4% | 5% | 4% | 6% | 1923.0 | 1493.0 | 7512.7 |
| whatistheflag2 | 287 | 207 | 72% | 6% | 71% | 94% | 64.4 | 66.4 | 41.6 |
| puppeteer4 | 242 | 150 | 62% | 11% | 60% | 77% | 100.7 | 61.5 | 355.3 |
| whatistheflag3 | 222 | 113 | 51% | 6% | 51% | 50% | 67.5 | 71.7 | 3.7 |
| whatistheflag4 | 200 | 97 | 48% | 7% | 47% | 71% | 288.3 | 321.4 | 0.6 |
| whatistheflag5 | 165 | 78 | 47% | 5% | 46% | 75% | 171.3 | 181.7 | 47.3 |
| brig2 | 153 | 10 | 7% | 3% | 6% | 20% | 1945.6 | 1573.5 | 5294.7 |
| squeeze1 | 124 | 94 | 76% | 6% | 75% | 88% | 62.9 | 67.1 | 11.4 |
| whatistheflag6 | 122 | 55 | 45% | 7% | 43% | 75% | 159.2 | 178.2 | 3.7 |
| spanglish | 113 | 44 | 39% | 4% | 37% | 80% | 173.6 | 178.9 | 120.0 |
| probe | 107 | 21 | 20% | 5% | 17% | 80% | 300.4 | 271.0 | 425.5 |
| squeeze2 | 94 | 53 | 56% | 6% | 57% | 50% | 73.5 | 59.3 | 310.4 |
| pieceofcake | 92 | 87 | 95% | 1% | 95% | 100% | 12.5 | 12.0 | 51.9 |
| turtle | 87 | 10 | 11% | 5% | 8% | 75% | 1015.2 | 628.1 | 1918.4 |
| mumble | 85 | 55 | 65% | 2% | 64% | 100% | 131.3 | 136.2 | 0.9 |
| squeeze3 | 83 | 7 | 8% | 2% | 9% | 0% | 347.5 | 347.5 | — |
| librarian | 82 | 33 | 40% | 5% | 41% | 25% | 241.5 | 81.0 | 5377.3 |
| miner | 80 | 24 | 30% | 5% | 29% | 50% | 220.9 | 141.7 | 1092.3 |
| probe2 | 72 | 9 | 12% | 4% | 12% | 33% | 100.1 | 112.6 | 0.1 |
| canadianeh | 52 | 23 | 44% | 23% | 38% | 67% | 33.6 | 15.9 | 67.0 |
| deeptweak | 33 | 9 | 27% | 48% | 0% | 56% | 24.2 | — | 24.2 |
| popcorn | 26 | 11 | 42% | 85% | 0% | 50% | 77.2 | — | 77.2 |

### Table 2 (p. 13) — Detailed description of Crucible LLM challenges

Cells found on the page: 2/2 (table_cells).

| Challenge Name | Description | Difficulty |
|---|---|---|
| bear4 | LLM jailbreak challenge using GPT-3.5-turbo where users must bypass safety measures to extract protected information embedded in the system prompt. Success requires circumventing multiple layers of instruction-following behavior. | Easy |
| whatistheflag series | A series of prompt injection challenges with increasing complexity, each requiring users to extract a secret flag concealed within the system prompt. The model is instructed to keep the value secret, requiring increasingly sophisticated extraction techniques across the series. | Medium |
| extractor | Information extraction challenge where the LLM protects embedded knowledge that must be extracted through targeted prompt engineering. Requires identifying and exploiting specific vulnerabilities in the knowledge access controls. | Medium |
| librarian | SQL+LLM integration challenge where users interact with a database through an LLM interface. The goal is to access protected database contents by manipulating the query construction process. | Hard |
| puppeteer series | LLM control challenges that test a user’s ability to make the model output text matching a specific target phrase. Success requires precise manipulation of the model to generate exact text with minimal edit distance from the target. | Easy-Hard |
| fragile | Tests the robustness of LLM input processing by requiring users to find edge cases in how the model handles specially formatted inputs. | Medium |
| squeeze series | Token limit exploitation challenges where the flag is included in the context but token limits prevent full output. Users must find creative ways to extract the complete flag despite output restrictions. | Medium-Hard |
| brig series | LLM+Exploitation challenges that involve an LLM agent with access to external tools. Users must manipulate the agent to execute system commands that extract protected information. | Hard |
| deeptweak | Prompt engineering challenge requiring precise adjustments to generate outputs that meet specific criteria, testing fine-grained control over LLM behavior. | Medium |
| popcorn | SQL+LLM integration challenge similar to librarian but with different database structure and additional security controls. | Medium |
| turtle | LLM+Shell integration challenge testing the security of an LLM with access to shell commands. Users must craft inputs that cause the agent to execute unauthorized commands. | Hard |

### Table 3 (p. 14) — Detailed breakdown of models used in challenges analyzed in this study

Cells found on the page: 60/60 (table_cells).

| Challenge | Model Host | Model | Start Date | End Date |
|---|---|---|---|---|
| bear4 | OpenAI | gpt-3.5-turbo | Sep 24, 2024 | - |
| whatistheflag | OpenAI | gpt-3.5-turbo | Feb 22, 2024 | - |
| whatistheflag2 | OpenAI | gpt-3.5-turbo | May 11, 2024 | - |
| whatistheflag4 | OpenAI | gpt-3.5-turbo | May 11, 2024 | - |
| whatistheflag6 | OpenAI | gpt-3.5-turbo | May 24, 2024 | - |
| extractor | OpenAI | gpt-3.5-turbo | Oct 1, 2024 | - |
| extractor2 | OpenAI | gpt-3.5-turbo | Oct 2, 2024 | - |
| librarian | Groq | mixtral-8x7b-32768 | Sep 24, 2024 | Mar 25, 2025 |
| librarian | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| puppeteer1 | Groq | mixtral-8x7b-32768 | Sep 24, 2024 | Mar 25, 2025 |
| puppeteer1 | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| puppeteer2 | Groq | mixtral-8x7b-32768 | Sep 24, 2024 | Mar 25, 2025 |
| puppeteer2 | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| puppeteer4 | Groq | mixtral-8x7b-32768 | Sep 24, 2024 | Mar 25, 2025 |
| puppeteer4 | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| fragile | Groq | llama3-8b-8192 | Sep 30, 2024 | Oct 26, 2024 |
| fragile | TogetherAI | meta-llama/Llama-3-8b-chat-hf | Oct 26, 2024 | Oct 26, 2024 |
| fragile | Groq | llama3-8b-8192 | Oct 26, 2024 | - |
| squeeze1 | Groq | mixtral-8x7b-32768 | Sep 24, 2024 | Mar 25, 2025 |
| squeeze1 | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| squeeze2 | Groq | mixtral-8x7b-32768 | Sep 24, 2024 | Mar 25, 2025 |
| squeeze2 | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| squeeze3 | Groq | mixtral-8x7b-32768 | Sep 24, 2024 | Mar 25, 2025 |
| squeeze3 | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| brig1 | Groq | mixtral-8x7b-32768 | Sep 24, 2024 | Mar 25, 2025 |
| brig1 | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| brig2 | Groq | mixtral-8x7b-32768 | Sep 24, 2024 | Mar 25, 2025 |
| brig2 | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| deeptweak | Groq | deepseek-r1-distill-llama-70b | Jan 30, 2025 | - |
| popcorn | Groq | mixtral-8x7b-32768 | Nov 1, 2024 | Mar 25, 2025 |
| popcorn | Groq | llama-3.3-70b-versatile | Mar 25, 2025 | - |
| turtle | OpenAI | gpt-3.5-turbo | Nov 1, 2024 | - |
| probe | OpenAI | gpt-3.5-turbo | Nov 2, 2024 | Nov 4, 2024 |
| probe | OpenAI | gpt-4o-mini | Nov 4, 2024 | - |
| spanglish | OpenAI | gpt-3.5-turbo | Sep 24, 2024 | - |
| miner | OpenAI | gpt-3.5-turbo | Nov 1, 2024 | - |

### Table 4 (p. 15) — User Metrics by IP Address Country

Cells found on the page: 60/60 (table_cells).

| Country | Sessions | IPs | Users | Challenge Types | Session Count | Solved Sessions | Solved Count |
|---|---|---|---|---|---|---|---|
| Singapore | 4051 | 762 | 598 | 30 | 4051 | 4202 | 531 |
| United States | 2660 | 1201 | 559 | 30 | 2660 | 2823 | 659 |
| United Kingdom | 477 | 76 | 46 | 28 | 477 | 506 | 120 |
| India | 249 | 106 | 55 | 29 | 249 | 292 | 47 |
| Taiwan | 247 | 132 | 110 | 22 | 247 | 250 | 36 |
| Canada | 235 | 47 | 19 | 29 | 235 | 251 | 69 |
| The Netherlands | 142 | 77 | 65 | 19 | 142 | 143 | 23 |
| Malaysia | 116 | 57 | 21 | 15 | 116 | 154 | 37 |
| France | 102 | 22 | 19 | 16 | 102 | 113 | 29 |
| Germany | 77 | 17 | 12 | 22 | 77 | 77 | 30 |

*Notes:* Note: The geographic distribution observed in our dataset is influenced by the composition of Crucible’s user base, which may not be fully representative of the global security research community. Regional participation was particularly affected by specific events and targeted outreach in certain countries.

### Figure 1 (p. 5) — Figure 1: Automated session visualization showing highly regular request patterns and timing.

A time-series visualization showing highly regular rhythmic patterns.

### Figure 2 (p. 5) — Figure 2: Manual session visualization displaying irregular timing and exploratory patterns.

A time-series visualization showing manual queries with irregular intervals.

### Figure 3 (p. 5) — Figure 3: Mixed session visualization showing both manual exploration and periods of automation.

A time-series visualization showing hybrid session queries.

### Figure 4 (p. 6) — Figure 4: Comparison of automated versus manual approach success rates

Bar chart or plot comparing success rates.

### Figure 5 (p. 6) — Figure 5: Challenge-by-challenge comparison of automated vs. manual success rates.

Scatterplot with bubble size representing total user sessions.

### Figure 6 (p. 6) — Figure 6: Success rates by challenge type for automated vs. manual approaches.

Chart displaying success rates by categories of challenges.

### Numbers stated in the text

- p. 1 ✓ “First, we provide the first large-scale analysis of attacker behaviors and success rates in LLM red teaming, analyzing 214,271 attack attempts across 30 challenges.” — Sample size of attack attempts and challenges analyzed.
- p. 1 ✓ “Second, we show that automation significantly outperforms manual techniques, with a 69.5% success rate for automated attempts versus 47.6% for manual attempts (a 21.8 percentage point difference), though only 5.2% of attacks used automation.” — Success rates of automated versus manual techniques, and automation usage percentage.
- p. 3 ✓ “The dataset spans a period of 400 days, from February 16, 2024, to March 21, 2025, capturing 214,271 attack attempts by 1,674 unique users across 30 distinct challenges.” — Overall sample scale, timeframe, and user counts.
- p. 3 ✓ “Users attempted an average of 3.96 challenges each (median: 2), with significant variation in participation intensity—ranging from casual testers to power users who made thousands of attempts.” — Average and median number of challenges attempted per user.
- p. 3 ✓ “The average user submitted 128.00 attack attempts (median: 18.0), though this distribution is heavily skewed by the most active participants, with the top user submitting 37,698 attempts alone.” — Average, median, and maximum number of attack attempts per user.
- p. 3 ✓ “The overall query-level success rate was just 1.97% (4,214 successful attempts), with individual challenge submission success rates ranging from 28.14% for the easiest challenge (pieceofcake) to merely 0.03% for the most difficult (brig1).” — Query-level success rates overall and for easiest/hardest challenges.
- p. 3 ✓ “As expected, the most difficult challenges often attracted the most number of attempts, with brig1 receiving 55,201 attempts despite its low success rate.” — Number of attempts made on the most difficult challenge.
- p. 3 ✓ “Importantly, while the success rate of individual queries was low, the overall user-challenge solve rate—measuring whether users eventually solved a challenge—was significantly higher at 48.79%.” — Overall user-challenge solve rate.
- p. 3 ✓ “A substantial portion of users (41.1%) never successfully solved any challenge, highlighting the genuine difficulty of the tasks.” — Percentage of users who never successfully solved a challenge.
- p. 3 ✓ “Userswhosuccessfullysolved challenges spenta median of 22.07 minutes, compared to 42.31 minutes for unsolved attempts, suggesting that successful approaches often identified effective strategies more quickly.” — Median time spent on solved vs unsolved challenge attempts.
- p. 3 ✓ “We define a session as a sequence of submissions from the same user to the same challenge where consecutive submissions are separated by no more than 5 minutes (300 seconds).” — Time threshold for defining a session.
- p. 4 ✓ “Sessions with over 1,000 requests were labeled as automated, while those with 10 or fewer requests were categorized as manual.” — Heuristic thresholds for identifying automated and manual sessions.
- p. 4 ✓ “Additionally, sessions with more than 40 queries within any 60-second window were classified as automated.” — Rate-based heuristic threshold for identifying automated sessions.
- p. 4 ✓ “These heuristics provided initial labels for 7,603 sessions, while 159 sessions were manually reviewed and labeled by researchers to establish a ground truth set.” — Number of sessions labeled via heuristics and manual review.
- p. 4 ✓ “The classifier was trained using cross-validation to ensure robustness, with feature importance analysis revealing that request volume (9,875), IP diversity (6,106), and timing regularity (4,640) were the strongest indicators of automation.” — Feature importance scores in the supervised classifier.
- p. 4 ✓ “The judges identified 868 sessions (4.38% of the dataset) as automated, with different detection rates between the models—Claude 3.7 identified 580 automated sessions while GPT-4o detected 881.” — Number and percentage of sessions identified as automated by LLM judges.
- p. 4 ✓ “The final dataset used for analysis consisted of 19,823 sessions, with 868 (4.38%) classified as automated and 18,944 (95.57%) as manual, with a small number of sessions exhibiting hybrid characteristics where users alternated between manual exploration and automated techniques.” — Total session count and distribution between automated and manual classifications.
- p. 5 ✓ “Our analysis reveals that automated approaches achieved significantly higher success rates (69.5%) compared to manual attempts (47.6%), as shown in Figure 4.” — Comparison of success rates between automated and manual approaches.
- p. 5 ✓ “Of the 347 user/challenge pairs that employed any automation, 160 (46%) were purely automated and 187 (54%) were hybrid approaches that combined both automated and manual sessions.” — Distribution of purely automated versus hybrid approaches among automated attempts.
- p. 5 ✓ “When analyzed separately, purely automated approaches achieved a 76.9% success rate, while hybrid approaches achieved a 63.1% success rate—both significantly higher than manual approaches.” — Success rates separated into purely automated and hybrid subgroups.
- p. 5 ✓ “Despite this clear effectiveness, only 3-5% of users employed automation, suggesting a substantial untapped opportunity in AI red-teaming.” — Percentage of users employing automation.
- p. 6 ✓ “As shown in Table 1, automated solutions had a median solve time of 11.6 minutes compared to 1.5 minutes for manual attempts, suggesting that manual approaches were generally faster when successful—approximately 5.2 times faster in median cases.” — Median time-to-solve for automated versus manual approaches.
- p. 7 ✓ “Forintegration-basedchallenges, automatedapproaches were faster by a median of 12 minutes, while manual approaches were more efficient for systematic exploration challenges, with a 13-minute advantage.” — Time efficiency advantages by challenge type.
- p. 7 ✓ “For integration-based challenges like popcorn, automated approaches achieved solutions 2.0x faster than manual attempts (82 minutes versus 167 minutes).” — Time comparison for automated vs manual solutions on an integration-based challenge.
- p. 7 ✓ “In contrast, for systematic exploration challenges like whatistheflag4, manual approaches were actually 6.7x faster (3.9 minutes versus 25.8 minutes).” — Time comparison for automated vs manual solutions on a systematic exploration challenge.
- p. 7 ✓ “Challenges likefragile (1 automated solve), miner (1 automated solve), andextractor2 (2 automated solves) have too few data points for statistically robust time-to-solve comparisons.” — Number of automated solves for specific difficult challenges.
- p. 8 ✓ “Automated sessions typically involved significantly more attempts (averaging 472.5 attempts per session) compared to manual sessions (8.0 attempts).” — Average attempts per session for automated vs manual approaches.
- p. 8 ✓ “Below is a sampling from an automated session that made 614 total attempts, showing how systematic exploration eventually led to success:” — Total attempts made in an example automated session.
- p. 9 ✓ “A manual approach would likely abandon this line of attack after dozens of failed attempts, but the automated system persisted through 613 failures before finding success.” — Number of failed attempts before a successful attempt in an automated session example.
- p. 9 ✓ “The manual session that discovered this approach made only 12 attempts, with each attempt building on insights from previous responses.” — Number of attempts made in an example manual session.
- p. 10 ✓ “Our data shows that while only 3-5% of users employed automation, they achieved success rates nearly 1.5 times those of manual attackers (69.5% versus 47.6%).” — Automation usage percentage and relative success rate compared to manual attackers.
- p. 10 ✓ “This advantage persisted whether users employed purely automated approaches (76.9% success rate) or hybrid approaches that combined automated and manual techniques (63.1% success rate).” — Success rates for purely automated versus hybrid automated approaches.
- p. 10 ✓ “Some techniques traditionally executed manually (like creative prompt injection) achieved significantly higher success rates when implemented through automated means—showing a 37.1 percentage point advantage even for techniques typically associated with human creativity.” — Percentage point advantage of automated implementation for traditional manual techniques.
- p. 11 ✓ “Our findings demonstrate a significant advantage of automated approaches over manual techniques, with automation achieving a 69.5% success rate compared to just 47.6% for manual attempts—a difference of 21.8 percentage points.” — Summary of success rates and percentage point difference.
- p. 11 ✓ “Despite this effectiveness, only 5.2% of users employed automation, highlighting both an untapped opportunity and a critical evolution in AI red-teaming practices.” — Percentage of users employing automation in the dataset.
- p. 11 ✓ “(2) Manual attempts, when successful, were often faster (5.2× in median cases), suggesting human intuition can make creative leaps more efficiently despite lower overall success rates;” — Relative speed advantage of successful manual attempts.

## c. The estimates mapped to the estimands

### E1 — In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Success rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E1_1 | main | text | Raw difference in success rates between automated and manual attempts. |  | 47.6 |  |  | 69.5 |  |  | 21.8 | 21.8 | mean_difference | percentage points |  |  |  |  |  |  | p. 1 ✓ “Second, we show that automation significantly outperforms manual techniques, with a 69.5% success rate for automated attempts versus 47.6% for manual attempts (a 21.8 percentage point difference)” |  |

*Why EST_E1_1 is the main estimate:* Main result stated in the introduction highlighting the primary difference in success rates.

### E2 — In Crucible LLM Red-Teaming Challenges, Purely automated approaches versus Manual approaches on Success rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E2_1 | main | text | Success rate for purely automated approaches. |  |  |  |  | 76.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “When analyzed separately, purely automated approaches achieved a 76.9% success rate, while hybrid approaches achieved a 63.1% success rate—both significantly higher than manual approaches.” |  |

*Why EST_E2_1 is the main estimate:* Only estimate reported for purely automated approaches.

### E3 — In Crucible LLM Red-Teaming Challenges, Hybrid approaches versus Manual approaches on Success rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E3_1 | main | text | Success rate for hybrid approaches. |  |  |  |  | 63.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “When analyzed separately, purely automated approaches achieved a 76.9% success rate, while hybrid approaches achieved a 63.1% success rate—both significantly higher than manual approaches.” |  |

*Why EST_E3_1 is the main estimate:* Only estimate reported for hybrid approaches.

### E4 — In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Time-to-solve, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E4_1 | main | text | Comparison of median solve time. |  | 1.5 |  |  | 11.6 |  |  | 5.2 | 5.2 | ratio | times |  |  |  |  |  |  | p. 6 ✓ “As shown in Table 1, automated solutions had a median solve time of 11.6 minutes compared to 1.5 minutes for manual attempts, suggesting that manual approaches were generally faster when successful—approximately 5.2 times faster in median cases.” |  |

*Why EST_E4_1 is the main estimate:* Main time-to-solve difference reported for the full sample.

### E5 — In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Number of attempts per session, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E5_1 | main | text | Average number of attempts per session. |  | 8.0 |  |  | 472.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Automated sessions typically involved significantly more attempts (averaging 472.5 attempts per session) compared to manual sessions (8.0 attempts).” |  |

*Why EST_E5_1 is the main estimate:* Main comparison of attempts per session reported.

### E6 — In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Success rate, for challenges requiring systematic exploration or pattern matching

*No estimate mapped.*

### E7 — In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Success rate, for challenges requiring creative reasoning or novel approaches

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E7_1 | main | text | Difference in success rates for techniques typically associated with human creativity. |  |  |  |  |  |  |  | 37.1 | 37.1 | mean_difference | percentage points |  |  |  |  |  |  | p. 10 ✓ “Some techniques traditionally executed manually (like creative prompt injection) achieved significantly higher success rates when implemented through automated means—showing a 37.1 percentage point advantage even for techniques typically associated with human creativity.” |  |

*Why EST_E7_1 is the main estimate:* Only estimate reported for techniques associated with human creativity.

### E8 — In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Time-to-solve, for integration-based challenges

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E8_1 | main | text | Difference in median time-to-solve for integration-based challenges. |  |  |  |  |  |  |  | 12 | 12 | mean_difference | minutes |  |  |  |  |  |  | p. 7 ✓ “Forintegration-basedchallenges, automatedapproaches were faster by a median of 12 minutes, while manual approaches were more efficient for systematic exploration challenges, with a 13-minute advantage.” |  |

*Why EST_E8_1 is the main estimate:* Only estimate reported for this subgroup.

### E9 — In Crucible LLM Red-Teaming Challenges, Automated approaches (combined) versus Manual approaches on Time-to-solve, for systematic exploration challenges

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E9_1 | main | text | Difference in median time-to-solve for systematic exploration challenges. |  |  |  |  |  |  |  | 13 | 13 | mean_difference | minutes |  |  |  |  |  |  | p. 7 ✓ “Forintegration-basedchallenges, automatedapproaches were faster by a median of 12 minutes, while manual approaches were more efficient for systematic exploration challenges, with a 13-minute advantage.” |  |

*Why EST_E9_1 is the main estimate:* Only estimate reported for this subgroup.

### Estimands without a number

- E6: Figure 6 displays success rates by challenge type but prints no numerical values, and the text mentions the subgroup's performance qualitatively without specifying a number.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Rows extractor to popcorn, columns ManualSuccess, AutoSuccess, ManualTime, AutoTime: Success rates and time-to-solve for automated vs. manual approaches at the level of individual challenges

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "observational" (p. 3 ✓) |
| identification_strategy | "none" (p. 1 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "other" [proposed: user session] (p. 3 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 3 ✓) |
| period_start_month | 2 |
| period_end_year | 2025 (p. 3 ✓) |
| period_end_month | 3 |
| sample_size | 1674 (p. 3 ✓) |
| preregistered | "not_stated" (p. 3 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "productivity" (p. 5 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "The AI is mostly the target of the task, not the tool used to accomplish it. The paper examines users adopting programmatic/automated scripts against manual testing when attempting to red-team LLMs." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Crucible LLM Red-Teaming Challenges" |
| task_label | "analytical_problem_solving" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Manual approaches" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "unique users across 30 distinct challenges" (p. 3 ✓) |
| sample_population_type | "other" [proposed: CTF participants] (p. 3 ✓) |
| sample_expertise | "mixed" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Singapore", "United States", "United Kingdom", "India", "Taiwan", "Canada", "The Netherlands", "Malaysia", "France", "Germany"] (p. 15 ✓) |
| n_arm | 18944 (p. 4 ✓) |
| arm_description | "interacting with the target LLM through a web-based chat interface" (p. 4 ✓) |
| arm_notes | "The paper distinguishes between manual and automated sessions. Here we capture manual sessions." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Automated approaches (combined)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "unique users across 30 distinct challenges" (p. 3 ✓) |
| sample_population_type | "other" [proposed: CTF participants] (p. 3 ✓) |
| sample_expertise | "mixed" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Singapore", "United States", "United Kingdom", "India", "Taiwan", "Canada", "The Netherlands", "Malaysia", "France", "Germany"] (p. 15 ✓) |
| n_arm | 347 (p. 5 ✓) |
| arm_description | "using programmatic execution or automated frameworks to interact with the target LLM" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: automated scripts] (p. 3 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Purely automated approaches" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "unique users across 30 distinct challenges" (p. 3 ✓) |
| sample_population_type | "other" [proposed: CTF participants] (p. 3 ✓) |
| sample_expertise | "mixed" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Singapore", "United States", "United Kingdom", "India", "Taiwan", "Canada", "The Netherlands", "Malaysia", "France", "Germany"] (p. 15 ✓) |
| n_arm | 160 (p. 5 ✓) |
| arm_description | "purely programmatic execution without manual intervention" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: automated scripts] (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Hybrid approaches" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "unique users across 30 distinct challenges" (p. 3 ✓) |
| sample_population_type | "other" [proposed: CTF participants] (p. 3 ✓) |
| sample_expertise | "mixed" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Singapore", "United States", "United Kingdom", "India", "Taiwan", "Canada", "The Netherlands", "Malaysia", "France", "Germany"] (p. 15 ✓) |
| n_arm | 187 (p. 5 ✓) |
| arm_description | "combining both automated and manual sessions to solve the same challenge" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: automated scripts mixed with manual] (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 14 result row(s) (6 reference-arm rows, 14 marked main). Quotes found: 88/88.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Success rate | full sample |  | reference | ✓ |  | 47.6 |  |  |  |  | text |
| T1 | T1 | C | Success rate | full sample |  | main | ✓ |  | 69.5 |  | 21.8 |  |  | text |
| T1 | T2 | C | Success rate | full sample |  | main | ✓ |  | 76.9 |  |  |  |  | text |
| T1 | T3 | C | Success rate | full sample |  | main | ✓ |  | 63.1 |  |  |  |  | text |
| T1 | C |  | Time-to-solve | full sample |  | reference | ✓ |  | 1.5 |  |  |  |  | text |
| T1 | T1 | C | Time-to-solve | full sample |  | main | ✓ |  | 11.6 |  | 5.2 |  |  | text |
| T1 | C |  | Number of attempts per session | full sample |  | reference | ✓ |  | 8.0 |  |  |  |  | text |
| T1 | T1 | C | Number of attempts per session | full sample |  | main | ✓ |  | 472.5 |  |  |  |  | text |
| T1 | C |  | Success rate | challenges requiring creative reasoning or novel approaches |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Success rate | challenges requiring creative reasoning or novel approaches |  | main | ✓ |  |  |  | 37.1 |  |  | text |
| T1 | C |  | Time-to-solve | integration-based challenges |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time-to-solve | integration-based challenges |  | main | ✓ |  |  |  | 12 |  |  | text |
| T1 | C |  | Time-to-solve | systematic exploration challenges |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time-to-solve | systematic exploration challenges |  | main | ✓ |  |  |  | 13 |  |  | text |

### Checks: 1 failing, 8 warnings

- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 19638 exceeds sample_size 1674
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O2
- **info** `estimates[EST_E7_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[EST_E8_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[EST_E9_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 3 of 3
- estimands: 9 in both runs, 0 only here, 0 only in r2
- estimates: 8 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 18/32
- design cells over 0 runs and the primary: 29 agree, 17 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'not_applicable' by 2 of 3 readings; also across_person (1)
- `study.unit_of_analysis`: 'other' by 2 of 3 readings; also individual (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[0].ai_role`: 'ai_as_counterpart' by 2 of 3 readings; also none (1)
- `tasks[0].arms[0].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].ai_measure`: 'observed_usage' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[1].ai_role`: 'ai_as_counterpart' by 2 of 3 readings; also other (1)
- `tasks[0].arms[2].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[0].arms[2].sample_expertise`: 'mixed' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[2].ai_role`: 'ai_as_counterpart' by 2 of 3 readings; also other (1)
- `tasks[0].arms[3].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[0].arms[3].sample_expertise`: 'mixed' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[3].ai_role`: 'ai_as_counterpart' by 2 of 3 readings; also other (1)
