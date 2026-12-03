# Split extraction, a trial — The Amplifier Problem: A Constraint-Based Model of Generative-AI Impact on Software Project Delivery, with a Governance Framework for Project Managers (nd41521248b4)

Four passes run 2026-12-03 01:02 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 178,576 input and 217,198 output tokens, about $2.96. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Simulation experiment | A discrete-event simulation of software delivery modeling ten developers and two reviewers under various conditions. | Simulated developers and reviewers | p. 5 ✓ “We built a discrete-event simulation in Python with SimPy 4.1.2: ten developers feed two reviewers.” |
| T2 | 13 open-source repositories | Observational analysis of merged pull requests to compare those with AI attribution against others. | 8,576 merged pull requests from 13 open-source repositories | p. 8 ✓ “The analysis set has 8,576 pull requests. A pull request is AI-attributed only when a commit on its branch, or the merge message, carries a vendor trailer” |
| T3 | AIDev agentic pull requests | Summary statistics for pull requests opened by coding agents compared to a human baseline in repositories with over 100 stars. | 33,596 agentic and 6,618 human pull requests | p. 10 ✓ “Its AIDev-pop subset covers 33,596 agentic pull requests in 2,807 repositories with more than 100 stars, plus 6,618 human pull requests as a baseline.” |
| T4 | Analytical schedule model | Closed-form calculations of lead-time change and review wait under various hypothetical scenarios. | Mathematical scenarios | p. 4 ✓ “Table 2 applies Part A with p set to 20%, 30% and 40% of lead time (scenario assumptions) and m taken from three evidence sources.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | No-AI baseline (simulated) | Baseline simulation without AI speed-up. | Simulated developers and reviewers |  |  | p. 6 ✓ “Baseline coding share of lead time is 30.4% (3.0 of 9.87 days at ρ₀ = 0.5).” |
| T1 | T1 |  |  | METR (m = 1.19) | Simulation with coding time scaled by 1.19. | Simulated developers and reviewers |  |  | p. 5 ✓ “AI scales coding time by m (1.19, 1.00, 0.79 or 0.442, the effects in Table 1)” |
| T2 | T1 |  |  | No coding effect (m = 1.00) | Simulation with coding time scaled by 1.00. | Simulated developers and reviewers |  |  | p. 6 ✓ “No coding effect (m = 1.00)” |
| T3 | T1 |  |  | Google (m = 0.79) | Simulation with coding time scaled by 0.79. | Simulated developers and reviewers |  |  | p. 6 ✓ “Google (m = 0.79)” |
| T4 | T1 |  |  | Peng (m = 0.442) | Simulation with coding time scaled by 0.442. | Simulated developers and reviewers |  |  | p. 6 ✓ “Peng (m = 0.442)” |
| C2 | T2 | yes | no_ai_concurrent | Other merges | Pull requests without AI attribution. | 8,385 other merges | 8385 | p. 8 ✓ “All 8,385 191 22.3 111.7 31 71” | p. 8 ✓ “All AI-attributed merges were kept and other merges were randomly sampled to about 1,500 per repository” |
| T5 | T2 |  |  | AI-attributed pull requests | Pull requests marked with an AI attribution trailer or notice. | 191 AI merges | 191 | p. 8 ✓ “All 8,385 191 22.3 111.7 31 71” | p. 8 ✓ “A pull request is AI-attributed only when a commit on its branch, or the merge message, carries a vendor trailer or generation notice” |
| C3 | T3 | yes | no_ai_concurrent | Human (baseline) | Pull requests opened by humans. | Human pull requests | 6618 | p. 10 ✓ “plus 6,618 human pull requests as a baseline.” | p. 10 ✓ “plus 6,618 human pull requests as a baseline.” |
| T6 | T3 |  |  | OpenAI Codex | Pull requests opened by OpenAI Codex agent. | Codex pull requests | 20993 | p. 10 ✓ “OpenAI Codex 18,004 0.014 82.6% 2,989 1.65 13.7%” | p. 10 ✓ “OpenAI Codex 18,004 0.014 82.6% 2,989 1.65 13.7%” |
| T7 | T3 |  |  | Cursor | Pull requests opened by Cursor agent. | Cursor pull requests | 1347 | p. 10 ✓ “Cursor 1,005 0.64 65.2% 342 5.80 22.2%” | p. 10 ✓ “Cursor 1,005 0.64 65.2% 342 5.80 22.2%” |
| T8 | T3 |  |  | Claude Code | Pull requests opened by Claude Code agent. | Claude Code pull requests | 380 | p. 10 ✓ “Claude Code 271 1.47 59.0% 109 8.26 23.8%” | p. 10 ✓ “Claude Code 271 1.47 59.0% 109 8.26 23.8%” |
| T9 | T3 |  |  | Devin | Pull requests opened by Devin agent. | Devin pull requests | 4673 | p. 10 ✓ “Devin 2,595 2.27 53.8% 2,078 94.04 43.0%” | p. 10 ✓ “Devin 2,595 2.27 53.8% 2,078 94.04 43.0%” |
| T10 | T3 |  |  | GitHub Copilot | Pull requests opened by GitHub Copilot agent. | GitHub Copilot pull requests | 3891 | p. 10 ✓ “GitHub Copilot 2,139 17.65 43.0% 1,752 7.33 35.2%” | p. 10 ✓ “GitHub Copilot 2,139 17.65 43.0% 1,752 7.33 35.2%” |
| T11 | T3 |  |  | All agents | Pull requests opened by any of the coding agents. | All agentic pull requests | 33596 | p. 10 ✓ “Its AIDev-pop subset covers 33,596 agentic pull requests” | p. 11 ✓ “All agents 58.2 21.8 9.1 11.0 32.8” |
| C4 | T4 | yes | other | No-AI baseline (analytical) | Baseline analytical parameters without AI. | Mathematical scenarios |  |  | p. 4 ✓ “values are the change in end-to-end lead time (negative is faster), computed from the formula in Section 3.1.” |
| T12 | T4 |  |  | METR (m = 1.19) | Analytical calculation using m = 1.19. | Mathematical scenarios |  |  | p. 4 ✓ “METR 2025 (m = 1.19)” |
| T13 | T4 |  |  | Google (m = 0.79) | Analytical calculation using m = 0.79. | Mathematical scenarios |  |  | p. 4 ✓ “Google 2024 (m = 0.79)” |
| T14 | T4 |  |  | Peng (m = 0.442) | Analytical calculation using m = 0.442. | Mathematical scenarios |  |  | p. 4 ✓ “Peng 2023 (m = 0.442)” |
| T15 | T4 |  |  | +25% volume | Analytical calculation with +25% change volume. | Mathematical scenarios |  |  | p. 4 ✓ “Change-volume increase New utilization Relative wait factor Wait vs baseline” |
| T16 | T4 |  |  | +50% volume | Analytical calculation with +50% change volume. | Mathematical scenarios |  |  | p. 4 ✓ “+50% 0.90 9.0 6.0×” |
| T17 | T4 |  |  | +66% volume | Analytical calculation with +66% change volume. | Mathematical scenarios |  |  | p. 4 ✓ “+66% ≈ 1.00 unbounded queue grows without limit” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_LeadTime | Simulated lead-time change | % | down | performance | duration | productivity_time | output | Computed as the change in lead time relative to baseline from the discrete-event simulation. | p. 6 ✓ “Simulated lead-time change versus the no-AI baseline (ungoverned)” |
| O1_Throughput | Throughput change | % | up | performance | throughput | productivity_time | worker | Computed as the change in completed changes per day relative to baseline. | p. 7 ✓ “throughput change versus the no-AI baseline at the same ρ₀” |
| O2_Lead | Lead time | hours | down | performance | duration | productivity_time | output | Time elapsed between the first commit on a branch and its merge. | p. 8 ✓ “Lead time runs from the earliest author date on the branch to the merge date, a proxy that includes development time, not only review wait.” |
| O2_Size | Size | lines | neutral | performance | output_count | productivity_time | output | Number of lines changed in the pull request. | p. 9 ✓ “Change size (lines), adjusted, AI vs other” |
| O3_AcceptTime | Hours to accept | hours | down | performance | duration | productivity_time | output | Time elapsed from opening the pull request to it being merged. | p. 10 ✓ “Turnaround is the time from opening to merge (accepted) or to closing without merge (rejected).” |
| O3_MergedShare | Merged share | % | up | performance | pass_rate | productivity_quality | output | Percentage of opened pull requests that were merged. | p. 10 ✓ “Table 8. Turnaround and outcome by agent... Merged share” |
| O3_RejectTime | Hours to reject | hours | down | performance | duration | productivity_time | output | Time elapsed from opening the pull request to it being closed unmerged. | p. 10 ✓ “Median hours to reject” |
| O3_UnmergedShare | Closed-unmerged share | % | down | performance | pass_rate | productivity_quality | output | Percentage of opened pull requests that were closed without being merged. | p. 10 ✓ “Closed-unmerged share” |
| O3_AcceptTimeVsHuman | Accept time vs human | Cliff’s δ | down | performance | duration | productivity_time | output | Effect size comparing agentic turnaround time against human baseline. | p. 10 ✓ “Accept time vs human (Cliff’s δ)” |
| O3_AnyHumanReview | Any human review | % | neutral | behaviour |  | behaviour | output | Share of pull requests that received review from a human. | p. 10 ✓ “Who reviewed the pull requests (share of PRs, %) ... Any human review” |
| O3_NoExplicitReview | No explicit review | % | neutral | behaviour |  | behaviour | output | Share of pull requests with no explicit review recorded. | p. 10 ✓ “No explicit review \| Human only \| Bot only \| Human and bot \| Any human review” |
| O3_HumanOnly | Human only | % | neutral | behaviour |  | behaviour | output | Share of pull requests reviewed only by a human. | p. 10 ✓ “Table 9. Who reviewed the pull requests (share of PRs, %)... Human only” |
| O3_BotOnly | Bot only | % | neutral | behaviour |  | behaviour | output | Share of pull requests reviewed only by a bot. | p. 10 ✓ “Table 9. Who reviewed the pull requests (share of PRs, %) Agent No explicit” |
| O3_HumanAndBot | Human and bot | % | neutral | behaviour |  | behaviour | output | Share of pull requests reviewed by both a human and a bot. | p. 10 ✓ “Table 9. Who reviewed the pull requests (share of PRs, %)... Human and bot” |
| O4_LeadTime | Net lead-time change | % | down | performance | duration | productivity_time | output | Change in end-to-end lead time against the no-AI baseline, calculated analytically. | p. 4 ✓ “Net lead-time change by coding share and evidence source (Part A)” |
| O4_WaitFactor | Relative wait factor | factor | down | performance | duration | productivity_time | output | Multiplier applied to waiting time due to increased volume. | p. 4 ✓ “The relative wait is ρ′/(1 − ρ′) after versus before.” |
| O4_WaitChange | Wait vs baseline | multiplier | down | performance | duration | productivity_time | output | Waiting time expressed as a multiple of the baseline wait. | p. 4 ✓ “Wait vs baseline” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_Lead_Full | T2 | T5 vs C2 | O2_Lead | full sample |  | ai_vs_no_ai |  | Table 6, Table 7, Figure 4 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for full sample. | p. 8 ✓ “Adjusted, plus quarter effects (primary) +93%” |
| E_T2_Size_Full | T2 | T5 vs C2 | O2_Size | full sample |  | ai_vs_no_ai |  | Table 6, Table 7 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for full sample. | p. 9 ✓ “Change size (lines), adjusted, AI vs other −7%” |
| E_T2_Lead_rails | T2 | T5 vs C2 | O2_Lead | rails/rails |  | ai_vs_no_ai |  | Table 6, Table 7, Figure 4 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for rails/rails. | p. 9 ✓ “rails/rails alone (62 AI)” |
| E_T2_Size_rails | T2 | T5 vs C2 | O2_Size | rails/rails |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for rails/rails. | p. 8 ✓ “rails/rails 656 62 12.7 46.8 17 28” |
| E_T2_Lead_PrestaShop | T2 | T5 vs C2 | O2_Lead | PrestaShop/PrestaShop |  | ai_vs_no_ai |  | Table 6, Table 7, Figure 4 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for PrestaShop/PrestaShop. | p. 9 ✓ “PrestaShop/PrestaShop alone (59 AI)” |
| E_T2_Size_PrestaShop | T2 | T5 vs C2 | O2_Size | PrestaShop/PrestaShop |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for PrestaShop/PrestaShop. | p. 8 ✓ “PrestaShop/PrestaShop 1,361 59 68.0 337.1 56 138” |
| E_T2_Lead_moby | T2 | T5 vs C2 | O2_Lead | moby/moby |  | ai_vs_no_ai |  | Table 6, Table 7, Figure 4 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for moby/moby. | p. 9 ✓ “moby/moby alone (29 AI)” |
| E_T2_Size_moby | T2 | T5 vs C2 | O2_Size | moby/moby |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for moby/moby. | p. 8 ✓ “moby/moby 1,454 29 20.2 90.6 41 229” |
| E_T2_Lead_vscode | T2 | T5 vs C2 | O2_Lead | microsoft/vscode |  | ai_vs_no_ai |  | Table 6, Table 7, Figure 4 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for microsoft/vscode. | p. 9 ✓ “microsoft/vscode alone (13 AI)” |
| E_T2_Size_vscode | T2 | T5 vs C2 | O2_Size | microsoft/vscode |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for microsoft/vscode. | p. 8 ✓ “microsoft/vscode 1,022 13 1.9 19.9 35 154” |
| E_T2_Lead_symfony | T2 | T5 vs C2 | O2_Lead | symfony/symfony |  | ai_vs_no_ai |  | Table 6, Table 7, Figure 4 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for symfony/symfony. | p. 9 ✓ “symfony/symfony alone (12 AI)” |
| E_T2_Size_symfony | T2 | T5 vs C2 | O2_Size | symfony/symfony |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for symfony/symfony. | p. 8 ✓ “symfony/symfony 593 12 18.9 12.4 42 28” |
| E_T2_Lead_opencv | T2 | T5 vs C2 | O2_Lead | opencv/opencv |  | ai_vs_no_ai |  | Table 6, Table 7, Figure 4 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for opencv/opencv. | p. 9 ✓ “opencv/opencv alone (8 AI)” |
| E_T2_Size_opencv | T2 | T5 vs C2 | O2_Size | opencv/opencv |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for opencv/opencv. | p. 8 ✓ “opencv/opencv 682 8 22.4 32.4 15 19” |
| E_T2_Lead_containerd | T2 | T5 vs C2 | O2_Lead | containerd/containerd |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for containerd/containerd. | p. 8 ✓ “containerd/containerd 1,449 5 37.9 132.7 26 175” |
| E_T2_Size_containerd | T2 | T5 vs C2 | O2_Size | containerd/containerd |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for containerd/containerd. | p. 8 ✓ “containerd/containerd 1,449 5 37.9 132.7 26 175” |
| E_T2_Lead_doctrine | T2 | T5 vs C2 | O2_Lead | doctrine/orm |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for doctrine/orm. | p. 8 ✓ “doctrine/orm 420 2 60.9 225.6 54 77” |
| E_T2_Size_doctrine | T2 | T5 vs C2 | O2_Size | doctrine/orm |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for doctrine/orm. | p. 8 ✓ “doctrine/orm 420 2 60.9 225.6 54 77” |
| E_T2_Lead_laravel | T2 | T5 vs C2 | O2_Lead | laravel/framework |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for laravel/framework. | p. 8 ✓ “laravel/framework 9 1 0.1 906.0 6 413” |
| E_T2_Size_laravel | T2 | T5 vs C2 | O2_Size | laravel/framework |  | ai_vs_no_ai |  | Table 6 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for laravel/framework. | p. 8 ✓ “laravel/framework 9 1 0.1 906.0 6 413” |
| E_T2_Lead_six | T2 | T5 vs C2 | O2_Lead | six repositories |  | ai_vs_no_ai |  | Table 7, Figure 4 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for six repositories. | p. 9 ✓ “Random-effects meta-analysis, six repositories +60%” |
| E_T2_Lead_90days | T2 | T5 vs C2 | O2_Lead | Lead time ≤ 90 days only |  | ai_vs_no_ai |  | Table 7 | In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for Lead time ≤ 90 days only. | p. 9 ✓ “Lead time ≤ 90 days only (sensitivity) +135%” |
| E_T3_Codex_Accept | T3 | T6 vs C3 | O3_AcceptTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Hours to accept, for full sample. | p. 10 ✓ “OpenAI Codex 18,004 0.014 82.6%” |
| E_T3_Cursor_Accept | T3 | T7 vs C3 | O3_AcceptTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Cursor versus Human (baseline) on Hours to accept, for full sample. | p. 10 ✓ “Cursor 1,005 0.64 65.2%” |
| E_T3_Claude_Accept | T3 | T8 vs C3 | O3_AcceptTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Hours to accept, for full sample. | p. 10 ✓ “Claude Code 271 1.47 59.0%” |
| E_T3_Devin_Accept | T3 | T9 vs C3 | O3_AcceptTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Devin versus Human (baseline) on Hours to accept, for full sample. | p. 10 ✓ “Devin 2,595 2.27 53.8%” |
| E_T3_Copilot_Accept | T3 | T10 vs C3 | O3_AcceptTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Hours to accept, for full sample. | p. 10 ✓ “GitHub Copilot 2,139 17.65 43.0%” |
| E_T3_Codex_Merged | T3 | T6 vs C3 | O3_MergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Merged share, for full sample. | p. 10 ✓ “OpenAI Codex 18,004 0.014 82.6%” |
| E_T3_Cursor_Merged | T3 | T7 vs C3 | O3_MergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Cursor versus Human (baseline) on Merged share, for full sample. | p. 10 ✓ “Cursor 1,005 0.64 65.2%” |
| E_T3_Claude_Merged | T3 | T8 vs C3 | O3_MergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Merged share, for full sample. | p. 10 ✓ “Claude Code 271 1.47 59.0%” |
| E_T3_Devin_Merged | T3 | T9 vs C3 | O3_MergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Devin versus Human (baseline) on Merged share, for full sample. | p. 10 ✓ “Devin 2,595 2.27 53.8%” |
| E_T3_Copilot_Merged | T3 | T10 vs C3 | O3_MergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Merged share, for full sample. | p. 10 ✓ “GitHub Copilot 2,139 17.65 43.0%” |
| E_T3_Codex_Reject | T3 | T6 vs C3 | O3_RejectTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Hours to reject, for full sample. | p. 10 ✓ “OpenAI Codex 18,004 0.014 82.6% 2,989 1.65 13.7%” |
| E_T3_Cursor_Reject | T3 | T7 vs C3 | O3_RejectTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Cursor versus Human (baseline) on Hours to reject, for full sample. | p. 10 ✓ “Cursor 1,005 0.64 65.2% 342 5.80 22.2%” |
| E_T3_Claude_Reject | T3 | T8 vs C3 | O3_RejectTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Hours to reject, for full sample. | p. 10 ✓ “Claude Code 271 1.47 59.0% 109 8.26 23.8%” |
| E_T3_Devin_Reject | T3 | T9 vs C3 | O3_RejectTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Devin versus Human (baseline) on Hours to reject, for full sample. | p. 10 ✓ “Devin 2,595 2.27 53.8% 2,078 94.04 43.0%” |
| E_T3_Copilot_Reject | T3 | T10 vs C3 | O3_RejectTime | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Hours to reject, for full sample. | p. 10 ✓ “GitHub Copilot 2,139 17.65 43.0% 1,752 7.33 35.2%” |
| E_T3_Codex_Unmerged | T3 | T6 vs C3 | O3_UnmergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Closed-unmerged share, for full sample. | p. 10 ✓ “OpenAI Codex 18,004 0.014 82.6% 2,989 1.65 13.7%” |
| E_T3_Cursor_Unmerged | T3 | T7 vs C3 | O3_UnmergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Cursor versus Human (baseline) on Closed-unmerged share, for full sample. | p. 10 ✓ “Cursor 1,005 0.64 65.2% 342 5.80 22.2%” |
| E_T3_Claude_Unmerged | T3 | T8 vs C3 | O3_UnmergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Closed-unmerged share, for full sample. | p. 10 ✓ “Claude Code 271 1.47 59.0% 109 8.26 23.8%” |
| E_T3_Devin_Unmerged | T3 | T9 vs C3 | O3_UnmergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Devin versus Human (baseline) on Closed-unmerged share, for full sample. | p. 10 ✓ “Devin 2,595 2.27 53.8% 2,078 94.04 43.0%” |
| E_T3_Copilot_Unmerged | T3 | T10 vs C3 | O3_UnmergedShare | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Closed-unmerged share, for full sample. | p. 10 ✓ “GitHub Copilot 2,139 17.65 43.0% 1,752 7.33 35.2%” |
| E_T3_Codex_Delta | T3 | T6 vs C3 | O3_AcceptTimeVsHuman | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Accept time vs human, for full sample. | p. 10 ✓ “OpenAI Codex 18,004 0.014 82.6% 2,989 1.65 13.7% −0.72 large” |
| E_T3_Cursor_Delta | T3 | T7 vs C3 | O3_AcceptTimeVsHuman | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Cursor versus Human (baseline) on Accept time vs human, for full sample. | p. 10 ✓ “Cursor 1,005 0.64 65.2% 342 5.80 22.2% −0.28 small” |
| E_T3_Claude_Delta | T3 | T8 vs C3 | O3_AcceptTimeVsHuman | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Accept time vs human, for full sample. | p. 10 ✓ “Claude Code 271 1.47 59.0% 109 8.26 23.8% −0.13 negligible” |
| E_T3_Devin_Delta | T3 | T9 vs C3 | O3_AcceptTimeVsHuman | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, Devin versus Human (baseline) on Accept time vs human, for full sample. | p. 10 ✓ “Devin 2,595 2.27 53.8% 2,078 94.04 43.0% −0.06 negligible” |
| E_T3_Copilot_Delta | T3 | T10 vs C3 | O3_AcceptTimeVsHuman | full sample |  | ai_vs_no_ai |  | Table 8 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Accept time vs human, for full sample. | p. 10 ✓ “GitHub Copilot 2,139 17.65 43.0% 1,752 7.33 35.2% +0.25 small” |
| E_T3_Codex_NoExplicitReview | T3 | T6 vs C3 | O3_NoExplicitReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on No explicit review, for full sample. | p. 10 ✓ “OpenAI Codex 66.8 12.8 15.0 5.4 18.2” |
| E_T3_Claude_NoExplicitReview | T3 | T8 vs C3 | O3_NoExplicitReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on No explicit review, for full sample. | p. 10 ✓ “Claude Code 53.5 23.8 12.9 9.9 33.7” |
| E_T3_Devin_NoExplicitReview | T3 | T9 vs C3 | O3_NoExplicitReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Devin versus Human (baseline) on No explicit review, for full sample. | p. 10 ✓ “Devin 58.3 33.2 6.1 2.5 35.7” |
| E_T3_Cursor_NoExplicitReview | T3 | T7 vs C3 | O3_NoExplicitReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Cursor versus Human (baseline) on No explicit review, for full sample. | p. 11 ✓ “Cursor 42.4 32.6 18.1 6.9 39.5” |
| E_T3_Copilot_NoExplicitReview | T3 | T10 vs C3 | O3_NoExplicitReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on No explicit review, for full sample. | p. 11 ✓ “GitHub Copilot 44.0 15.7 2.9 37.4 53.1” |
| E_T3_AllAgents_NoExplicitReview | T3 | T11 vs C3 | O3_NoExplicitReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, All agents versus Human (baseline) on No explicit review, for full sample. | p. 11 ✓ “All agents 58.2 21.8 9.1 11.0 32.8” |
| E_T3_Codex_AnyHumanReview | T3 | T6 vs C3 | O3_AnyHumanReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Any human review, for full sample. | p. 10 ✓ “OpenAI Codex 66.8 12.8 15.0 5.4 18.2” |
| E_T3_Claude_AnyHumanReview | T3 | T8 vs C3 | O3_AnyHumanReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Any human review, for full sample. | p. 10 ✓ “Claude Code 53.5 23.8 12.9 9.9 33.7” |
| E_T3_Devin_AnyHumanReview | T3 | T9 vs C3 | O3_AnyHumanReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Devin versus Human (baseline) on Any human review, for full sample. | p. 10 ✓ “Devin 58.3 33.2 6.1 2.5 35.7” |
| E_T3_Cursor_AnyHumanReview | T3 | T7 vs C3 | O3_AnyHumanReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Cursor versus Human (baseline) on Any human review, for full sample. | p. 11 ✓ “Cursor 42.4 32.6 18.1 6.9 39.5” |
| E_T3_Copilot_AnyHumanReview | T3 | T10 vs C3 | O3_AnyHumanReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Any human review, for full sample. | p. 11 ✓ “GitHub Copilot 44.0 15.7 2.9 37.4 53.1” |
| E_T3_AllAgents_AnyHumanReview | T3 | T11 vs C3 | O3_AnyHumanReview | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, All agents versus Human (baseline) on Any human review, for full sample. | p. 11 ✓ “All agents 58.2 21.8 9.1 11.0 32.8” |
| E_T3_Codex_HumanOnly | T3 | T6 vs C3 | O3_HumanOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Human only, for full sample. | p. 10 ✓ “OpenAI Codex 66.8 12.8 15.0 5.4 18.2” |
| E_T3_Claude_HumanOnly | T3 | T8 vs C3 | O3_HumanOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Human only, for full sample. | p. 10 ✓ “Claude Code 53.5 23.8 12.9 9.9 33.7” |
| E_T3_Devin_HumanOnly | T3 | T9 vs C3 | O3_HumanOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Devin versus Human (baseline) on Human only, for full sample. | p. 10 ✓ “Devin 58.3 33.2 6.1 2.5 35.7” |
| E_T3_Cursor_HumanOnly | T3 | T7 vs C3 | O3_HumanOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Cursor versus Human (baseline) on Human only, for full sample. | p. 11 ✓ “Cursor 42.4 32.6 18.1 6.9 39.5” |
| E_T3_Copilot_HumanOnly | T3 | T10 vs C3 | O3_HumanOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Human only, for full sample. | p. 11 ✓ “GitHub Copilot 44.0 15.7 2.9 37.4 53.1” |
| E_T3_AllAgents_HumanOnly | T3 | T11 vs C3 | O3_HumanOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, All agents versus Human (baseline) on Human only, for full sample. | p. 11 ✓ “All agents 58.2 21.8 9.1 11.0 32.8” |
| E_T3_Codex_BotOnly | T3 | T6 vs C3 | O3_BotOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Bot only, for full sample. | p. 10 ✓ “OpenAI Codex 66.8 12.8 15.0 5.4 18.2” |
| E_T3_Claude_BotOnly | T3 | T8 vs C3 | O3_BotOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Bot only, for full sample. | p. 10 ✓ “Claude Code 53.5 23.8 12.9 9.9 33.7” |
| E_T3_Devin_BotOnly | T3 | T9 vs C3 | O3_BotOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Devin versus Human (baseline) on Bot only, for full sample. | p. 10 ✓ “Devin 58.3 33.2 6.1 2.5 35.7” |
| E_T3_Cursor_BotOnly | T3 | T7 vs C3 | O3_BotOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Cursor versus Human (baseline) on Bot only, for full sample. | p. 11 ✓ “Cursor 42.4 32.6 18.1 6.9 39.5” |
| E_T3_Copilot_BotOnly | T3 | T10 vs C3 | O3_BotOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Bot only, for full sample. | p. 11 ✓ “GitHub Copilot 44.0 15.7 2.9 37.4 53.1” |
| E_T3_AllAgents_BotOnly | T3 | T11 vs C3 | O3_BotOnly | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, All agents versus Human (baseline) on Bot only, for full sample. | p. 11 ✓ “All agents 58.2 21.8 9.1 11.0 32.8” |
| E_T3_Codex_HumanAndBot | T3 | T6 vs C3 | O3_HumanAndBot | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Human and bot, for full sample. | p. 10 ✓ “OpenAI Codex 66.8 12.8 15.0 5.4 18.2” |
| E_T3_Claude_HumanAndBot | T3 | T8 vs C3 | O3_HumanAndBot | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Human and bot, for full sample. | p. 10 ✓ “Claude Code 53.5 23.8 12.9 9.9 33.7” |
| E_T3_Devin_HumanAndBot | T3 | T9 vs C3 | O3_HumanAndBot | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Devin versus Human (baseline) on Human and bot, for full sample. | p. 10 ✓ “Devin 58.3 33.2 6.1 2.5 35.7” |
| E_T3_Cursor_HumanAndBot | T3 | T7 vs C3 | O3_HumanAndBot | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, Cursor versus Human (baseline) on Human and bot, for full sample. | p. 11 ✓ “Cursor 42.4 32.6 18.1 6.9 39.5” |
| E_T3_Copilot_HumanAndBot | T3 | T10 vs C3 | O3_HumanAndBot | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Human and bot, for full sample. | p. 11 ✓ “GitHub Copilot 44.0 15.7 2.9 37.4 53.1” |
| E_T3_AllAgents_HumanAndBot | T3 | T11 vs C3 | O3_HumanAndBot | full sample |  | ai_vs_no_ai |  | Table 9 | In AIDev agentic pull requests, All agents versus Human (baseline) on Human and bot, for full sample. | p. 11 ✓ “All agents 58.2 21.8 9.1 11.0 32.8” |
| E_T3_Codex_Merged_100to500 | T3 | T6 vs C3 | O3_MergedShare | repositories with 100 to 500 stars |  | ai_vs_no_ai |  |  | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Merged share, for repositories with 100 to 500 stars. | p. 11 ✓ “the merged share fell for all five agents (Claude Code from 77% to 47%, Codex from 87% to 66%)” |
| E_T3_Claude_Merged_100to500 | T3 | T8 vs C3 | O3_MergedShare | repositories with 100 to 500 stars |  | ai_vs_no_ai |  |  | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Merged share, for repositories with 100 to 500 stars. | p. 11 ✓ “the merged share fell for all five agents (Claude Code from 77% to 47%, Codex from 87% to 66%)” |
| E_T3_Codex_Merged_500plus | T3 | T6 vs C3 | O3_MergedShare | repositories with 500 or more stars |  | ai_vs_no_ai |  |  | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Merged share, for repositories with 500 or more stars. | p. 11 ✓ “the merged share fell for all five agents (Claude Code from 77% to 47%, Codex from 87% to 66%)” |
| E_T3_Claude_Merged_500plus | T3 | T8 vs C3 | O3_MergedShare | repositories with 500 or more stars |  | ai_vs_no_ai |  |  | In AIDev agentic pull requests, Claude Code versus Human (baseline) on Merged share, for repositories with 500 or more stars. | p. 11 ✓ “the merged share fell for all five agents (Claude Code from 77% to 47%, Codex from 87% to 66%)” |
| E_T3_Codex_Accept_100to500 | T3 | T6 vs C3 | O3_AcceptTime | repositories with 100 to 500 stars |  | ai_vs_no_ai |  |  | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Hours to accept, for repositories with 100 to 500 stars. | p. 11 ✓ “and the Codex median time to accept rose from about 0.5 minutes to about 20 minutes.” |
| E_T3_Codex_Accept_500plus | T3 | T6 vs C3 | O3_AcceptTime | repositories with 500 or more stars |  | ai_vs_no_ai |  |  | In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Hours to accept, for repositories with 500 or more stars. | p. 11 ✓ “and the Codex median time to accept rose from about 0.5 minutes to about 20 minutes.” |
| E_T1_METR_L1 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.5, Review size s = 1.0 |  | ai_vs_no_ai |  | Table 4 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.5, Review size s = 1.0. | p. 6 ✓ “0.5 1.0 +5.7% +0.0% −5.8% −15.1%” |
| E_T1_METR_L2 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.5, Review size s = 1.2 |  | ai_vs_no_ai |  | Table 4 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.5, Review size s = 1.2. | p. 6 ✓ “0.5 1.2 +7.8% +2.8% −2.8% −9.7%” |
| E_T1_METR_L3 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.6, Review size s = 1.0 |  | ai_vs_no_ai |  | Table 4 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.6, Review size s = 1.0. | p. 6 ✓ “0.6 1.0 +4.9% +0.0% −5.4% −12.1%” |
| E_T1_METR_L4 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.6, Review size s = 1.2 |  | ai_vs_no_ai |  | Table 4 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.6, Review size s = 1.2. | p. 6 ✓ “0.6 1.2 +8.9% +5.2% +2.3% +19.8%†” |
| E_T1_METR_L5 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.7, Review size s = 1.0 |  | ai_vs_no_ai |  | Table 4 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.7, Review size s = 1.0. | p. 6 ✓ “0.7 1.0 +4.6% +0.0% −3.7% +2.4%†” |
| E_T1_METR_L6 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned |  | ai_vs_no_ai |  | Table 4, Table 5, Figure 3 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned. | p. 6 ✓ “0.7 1.2 +12.1% +11.7% +25.4%† unbounded” |
| E_T1_METR_L7 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.8, Review size s = 1.0 |  | ai_vs_no_ai |  | Table 4 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.8, Review size s = 1.0. | p. 6 ✓ “0.8 1.0 +2.2% +0.0% +2.1% unbounded” |
| E_T1_METR_L8 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned |  | ai_vs_no_ai |  | Table 4, Table 5, Figure 3 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned. | p. 6 ✓ “0.8 1.2 +21.3% +41.7%† unbounded unbounded” |
| E_T1_METR_L9 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6) |  | ai_vs_no_ai |  | Table 5, Figure 3 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6). | p. 7 ✓ “0.7 METR (m = 1.19) +11.6% / −8% +10.5% / −10% +3.4% / −7%” |
| E_T1_METR_L10 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer |  | ai_vs_no_ai |  | Table 5, Figure 3 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer. | p. 7 ✓ “0.7 METR (m = 1.19) +11.6% / −8% +10.5% / −10% +3.4% / −7%” |
| E_T1_METR_L11 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6) |  | ai_vs_no_ai |  | Table 5, Figure 3 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6). | p. 7 ✓ “0.8 METR (m = 1.19) +21.3% / −8% +9.2% / −13% −1.4% / −7%” |
| E_T1_METR_L12 | T1 | T1 vs C | O1_LeadTime | Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer |  | ai_vs_no_ai |  | Table 5, Figure 3 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer. | p. 7 ✓ “0.8 METR (m = 1.19) +21.3% / −8% +9.2% / −13% −1.4% / −7%” |
| E_T1_METR_T1 | T1 | T1 vs C | O1_Throughput | Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned |  | ai_vs_no_ai |  | Table 5 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned. | p. 6 ✓ “0.7 1.2 +12.1% +11.7% +25.4%† unbounded” |
| E_T1_METR_T2 | T1 | T1 vs C | O1_Throughput | Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6) |  | ai_vs_no_ai |  | Table 5 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6). | p. 7 ✓ “0.7 METR (m = 1.19) +11.6% / −8% +10.5% / −10% +3.4% / −7%” |
| E_T1_METR_T3 | T1 | T1 vs C | O1_Throughput | Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer |  | ai_vs_no_ai |  | Table 5 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer. | p. 7 ✓ “0.7 METR (m = 1.19) +11.6% / −8% +10.5% / −10% +3.4% / −7%” |
| E_T1_METR_T4 | T1 | T1 vs C | O1_Throughput | Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned |  | ai_vs_no_ai |  | Table 5 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned. | p. 6 ✓ “0.8 1.2 +21.3% +41.7%† unbounded unbounded” |
| E_T1_METR_T5 | T1 | T1 vs C | O1_Throughput | Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6) |  | ai_vs_no_ai |  | Table 5 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6). | p. 7 ✓ “0.8 METR (m = 1.19) +21.3% / −8% +9.2% / −13% −1.4% / −7%” |
| E_T1_METR_T6 | T1 | T1 vs C | O1_Throughput | Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer |  | ai_vs_no_ai |  | Table 5 | In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer. | p. 7 ✓ “0.8 METR (m = 1.19) +21.3% / −8% +9.2% / −13% −1.4% / −7%” |
| E_T4_METR_20 | T4 | T12 vs C4 | O4_LeadTime | p = 20% |  | ai_vs_no_ai |  | Table 2 | In Analytical schedule model, METR (m = 1.19) versus No-AI baseline (analytical) on Net lead-time change, for p = 20%. | p. 4 ✓ “20% −11.2% −4.2% +3.8%” |
| E_T4_METR_30 | T4 | T12 vs C4 | O4_LeadTime | p = 30% |  | ai_vs_no_ai |  | Table 2 | In Analytical schedule model, METR (m = 1.19) versus No-AI baseline (analytical) on Net lead-time change, for p = 30%. | p. 4 ✓ “30% −16.7% −6.3% +5.7%” |
| E_T4_METR_40 | T4 | T12 vs C4 | O4_LeadTime | p = 40% |  | ai_vs_no_ai |  | Table 2 | In Analytical schedule model, METR (m = 1.19) versus No-AI baseline (analytical) on Net lead-time change, for p = 40%. | p. 4 ✓ “40% −22.3% −8.4% +7.6%” |
| E_T4_Google_20 | T4 | T13 vs C4 | O4_LeadTime | p = 20% |  | ai_vs_no_ai |  | Table 2 | In Analytical schedule model, Google (m = 0.79) versus No-AI baseline (analytical) on Net lead-time change, for p = 20%. | p. 4 ✓ “20% −11.2% −4.2% +3.8%” |
| E_T4_Google_30 | T4 | T13 vs C4 | O4_LeadTime | p = 30% |  | ai_vs_no_ai |  | Table 2 | In Analytical schedule model, Google (m = 0.79) versus No-AI baseline (analytical) on Net lead-time change, for p = 30%. | p. 4 ✓ “30% −16.7% −6.3% +5.7%” |
| E_T4_Google_40 | T4 | T13 vs C4 | O4_LeadTime | p = 40% |  | ai_vs_no_ai |  | Table 2 | In Analytical schedule model, Google (m = 0.79) versus No-AI baseline (analytical) on Net lead-time change, for p = 40%. | p. 4 ✓ “40% −22.3% −8.4% +7.6%” |
| E_T4_Peng_20 | T4 | T14 vs C4 | O4_LeadTime | p = 20% |  | ai_vs_no_ai |  | Table 2 | In Analytical schedule model, Peng (m = 0.442) versus No-AI baseline (analytical) on Net lead-time change, for p = 20%. | p. 4 ✓ “20% −11.2% −4.2% +3.8%” |
| E_T4_Peng_30 | T4 | T14 vs C4 | O4_LeadTime | p = 30% |  | ai_vs_no_ai |  | Table 2 | In Analytical schedule model, Peng (m = 0.442) versus No-AI baseline (analytical) on Net lead-time change, for p = 30%. | p. 4 ✓ “30% −16.7% −6.3% +5.7%” |
| E_T4_Peng_40 | T4 | T14 vs C4 | O4_LeadTime | p = 40% |  | ai_vs_no_ai |  | Table 2 | In Analytical schedule model, Peng (m = 0.442) versus No-AI baseline (analytical) on Net lead-time change, for p = 40%. | p. 4 ✓ “40% −22.3% −8.4% +7.6%” |
| E_T4_Vol25_WF | T4 | T15 vs C4 | O4_WaitFactor | full sample |  | other |  | Table 3 | In Analytical schedule model, +25% volume versus No-AI baseline (analytical) on Relative wait factor, for full sample. | p. 4 ✓ “+25% 0.75 3.0 2.0×” |
| E_T4_Vol25_WC | T4 | T15 vs C4 | O4_WaitChange | full sample |  | other |  | Table 3 | In Analytical schedule model, +25% volume versus No-AI baseline (analytical) on Wait vs baseline, for full sample. | p. 4 ✓ “+25% 0.75 3.0 2.0×” |
| E_T4_Vol50_WF | T4 | T16 vs C4 | O4_WaitFactor | full sample |  | other |  | Table 3 | In Analytical schedule model, +50% volume versus No-AI baseline (analytical) on Relative wait factor, for full sample. | p. 4 ✓ “+50% 0.90 9.0 6.0×” |
| E_T4_Vol50_WC | T4 | T16 vs C4 | O4_WaitChange | full sample |  | other |  | Table 3 | In Analytical schedule model, +50% volume versus No-AI baseline (analytical) on Wait vs baseline, for full sample. | p. 4 ✓ “+50% 0.90 9.0 6.0×” |
| E_T4_Vol66_WF | T4 | T17 vs C4 | O4_WaitFactor | full sample |  | other |  | Table 3 | In Analytical schedule model, +66% volume versus No-AI baseline (analytical) on Relative wait factor, for full sample. | p. 4 ✓ “+66% ≈ 1.00 unbounded queue grows without limit” |
| E_T4_Vol66_WC | T4 | T17 vs C4 | O4_WaitChange | full sample |  | other |  | Table 3 | In Analytical schedule model, +66% volume versus No-AI baseline (analytical) on Wait vs baseline, for full sample. | p. 4 ✓ “+66% ≈ 1.00 unbounded queue grows without limit” |

## b. The exhibits as printed

### Table 1 (p. 3) — Summary of anchoring evidence

Cells found on the page: 11/11 (table_cells).

| Source | Design | Population / task | Headline effect |
|---|---|---|---|
| Peng et al. (2023) | Controlled experiment | Recruited developers; greenfield HTTP server | 55.8% faster |
| Paradis et al. (2024) | Randomized trial, n = 96 | Google engineers; enterprise task | ≈ 21% faster (wide CI) |
| Becker et al. (2025) | RCT, 16 developers, 246 issues | Experts, mature own repositories | 19% slower |
| DORA (2024) | Survey, n > 39,000 | Global practitioners | Throughput −1.5%, stability −7.2% per +25% adoption |

### Table 2 (p. 4) — Net lead-time change by coding share and evidence source (Part A)

Cells found on the page: 12/12 (table_cells).

| Coding share of lead time (p) | Peng 2023 (m = 0.442) | Google 2024 (m = 0.79) | METR 2025 (m = 1.19) |
|---|---|---|---|
| 20% | −11.2% | −4.2% | +3.8% |
| 30% | −16.7% | −6.3% | +5.7% |
| 40% | −22.3% | −8.4% | +7.6% |

### Table 3 (p. 4) — Review waiting time under rising change volume (baseline ρ = 0.60, single-server approximation)

Cells found on the page: 14/14 (table_cells).

| Change-volume increase | New utilization | Relative wait factor | Wait vs baseline |
|---|---|---|---|
| 0% | 0.60 | 1.5 | 1.0× |
| +25% | 0.75 | 3.0 | 2.0× |
| +50% | 0.90 | 9.0 | 6.0× |
| +66% | ≈ 1.00 | unbounded | queue grows without limit |

### Table 4 (p. 6) — Simulated lead-time change versus the no-AI baseline (ungoverned)

Cells found on the page: 44/44 (table_cells).

| Baseline ρ₀ | Review size s | METR (m = 1.19) | No coding effect (m = 1.00) | Google (m = 0.79) | Peng (m = 0.442) |
|---|---|---|---|---|---|
| 0.5 | 1.0 | +5.7% | +0.0% | −5.8% | −15.1% |
| 0.5 | 1.2 | +7.8% | +2.8% | −2.8% | −9.7% |
| 0.6 | 1.0 | +4.9% | +0.0% | −5.4% | −12.1% |
| 0.6 | 1.2 | +8.9% | +5.2% | +2.3% | +19.8%† |
| 0.7 | 1.0 | +4.6% | +0.0% | −3.7% | +2.4%† |
| 0.7 | 1.2 | +12.1% | +11.7% | +25.4%† | unbounded |
| 0.8 | 1.0 | +2.2% | +0.0% | +2.1% | unbounded |
| 0.8 | 1.2 | +21.3% | +41.7%† | unbounded | unbounded |

*Notes:* † Effective utilization 0.90–0.99, so the value depends on run length. Unbounded: effective utilization of 1 or more, so the queue grows for the whole run and no stable lead time exists. Effective utilization = ρ₀ · s · 7 / (3m + 4).

### Table 5 (p. 7) — Governance options at s = 1.2: lead-time change / throughput change versus the no-AI baseline at the same ρ₀

Cells found on the page: 38/38 (table_cells).

| ρ₀ | Effect | Ungoverned | Pull gate (6) | +1 reviewer |
|---|---|---|---|---|
| 0.7 | METR (m = 1.19) | +11.6% / −8% | +10.5% / −10% | +3.4% / −7% |
| 0.7 | No coding effect | +12.3% / +0% | +6.6% / −5% | −1.9% / −0% |
| 0.7 | Google (m = 0.79) | +24.1% / +10% | +2.6% / +2% | −7.4% / +10% |
| 0.7 | Peng (m = 0.442) | > +100% (saturated) / +19% | −1.9% / +9% | −14.9% / +31% |
| 0.8 | METR (m = 1.19) | +21.3% / −8% | +9.2% / −13% | −1.4% / −7% |
| 0.8 | No coding effect | +46.4% / −0% | +6.5% / −9% | −5.5% / +0% |
| 0.8 | Google (m = 0.79) | > +100% (saturated) / +5% | +3.4% / −6% | −9.9% / +10% |
| 0.8 | Peng (m = 0.442) | > +100% (saturated) / +4% | −0.9% / −1% | −14.0% / +32% |

*Notes:* Baseline throughput is 1.42 merged changes per day. 16 replications per cell; standard errors of lead-time change are below 0.6 points for governed cells and 0.4–42 points for ungoverned cells, the largest where the queue is saturated. Results are in dcm_governance_options.csv.

### Table 6 (p. 8) — Pull requests by repository, 1 June 2024 onward (medians)

Cells found on the page: 60/60 (table_cells).

| Repository | Other (n) | AI (n) | Lead, other (h) | Lead, AI (h) | Size, other (lines) | Size, AI (lines) |
|---|---|---|---|---|---|---|
| rails/rails | 656 | 62 | 12.7 | 46.8 | 17 | 28 |
| PrestaShop/PrestaShop | 1,361 | 59 | 68.0 | 337.1 | 56 | 138 |
| moby/moby | 1,454 | 29 | 20.2 | 90.6 | 41 | 229 |
| microsoft/vscode | 1,022 | 13 | 1.9 | 19.9 | 35 | 154 |
| symfony/symfony | 593 | 12 | 18.9 | 12.4 | 42 | 28 |
| opencv/opencv | 682 | 8 | 22.4 | 32.4 | 15 | 19 |
| containerd/containerd | 1,449 | 5 | 37.9 | 132.7 | 26 | 175 |
| doctrine/orm | 420 | 2 | 60.9 | 225.6 | 54 | 77 |
| laravel/framework | 9 | 1 | 0.1 | 906.0 | 6 | 413 |
| composer/composer | 24 | 0 | 143.4 | – | 24 | – |
| wordpress-mobile/WordPress-Android | 427 | 0 | 22.7 | – | 16 | – |
| php/php-src | 1 | 0 | 1,586.3 | – | 68 | – |
| hashicorp/terraform | 287 | 0 | 25.2 | – | 78 | – |
| All | 8,385 | 191 | 22.3 | 111.7 | 31 | 71 |

*Notes:* Overall medians mix repositories with different norms (for example, repositories with many AI pull requests also have longer lead times), so the model comparisons below are within repository and quarter.

### Table 7 (p. 8) — Effect of AI attribution on lead time (log-linear models and robustness checks)

Cells found on the page: 60/60 (table_cells).

| Specification | Estimate | 95% CI | p |
|---|---|---|---|
| Unadjusted, repository effects | +203% | +128% to +302% | < 0.001 |
| Adjusted for size and commit count | +88% | +47% to +141% | < 0.001 |
| Adjusted, plus quarter effects (primary) | +93% | +49% to +150% | < 0.001 |
| Randomization test, same model (within repo × quarter): 0 of 1,000 shuffles as extreme | n/a | n/a | < 0.002 |
| Randomization test, within repository only (no quarter) | n/a | n/a | < 0.002 |
| Leave out moby (lowest leave-one-out estimate) | +82% | +37% to +143% | < 0.001 |
| Leave out rails (previously dominant) | +99% | +47% to +168% | < 0.001 |
| Leave out prestashop | +98% | +44% to +173% | < 0.001 |
| Leave out vscode | +89% | +46% to +146% | < 0.001 |
| moby/moby alone (29 AI) | +158% | +39% to +378% | 0.003 |
| PrestaShop/PrestaShop alone (59 AI) | +42% | −8% to +120% | 0.112 |
| rails/rails alone (62 AI) | +36% | −19% to +126% | 0.241 |
| microsoft/vscode alone (13 AI) | +120% | −41% to +721% | 0.242 |
| symfony/symfony alone (12 AI) | +33% | −58% to +327% | 0.629 |
| opencv/opencv alone (8 AI) | +55% | −35% to +268% | 0.320 |
| Random-effects meta-analysis, six repositories | +60% | +23% to +108% | < 0.001 |
| same, t-interval with 5 degrees of freedom | +60% | +13% to +126% | 0.017 |
| Coarsened exact matching (54 cells, 191 AI matched) | +158% | +94% to +249% | < 0.001 |
| Lead time ≤ 90 days only (sensitivity) | +135% | +82% to +205% | < 0.001 |
| Change size (lines), adjusted, AI vs other | −7% | −26% to +18% | 0.550 |

### Table 8 (p. 10) — Turnaround and outcome by agent, AIDev-pop (repositories with more than 100 stars)

Cells found on the page: 41/41 (table_cells).

| Agent | Accepted PRs (n) | Median hours to accept | Merged share | Rejected PRs (n) | Median hours to reject | Closed-unmerged share | Accept time vs human (Cliff’s δ) |
|---|---|---|---|---|---|---|---|
| Human (baseline) | 5,081 | 3.89 | 76.8% | 1,068 | 27.55 | 16.1% | baseline |
| OpenAI Codex | 18,004 | 0.014 | 82.6% | 2,989 | 1.65 | 13.7% | −0.72 large |
| Cursor | 1,005 | 0.64 | 65.2% | 342 | 5.80 | 22.2% | −0.28 small |
| Claude Code | 271 | 1.47 | 59.0% | 109 | 8.26 | 23.8% | −0.13 negligible |
| Devin | 2,595 | 2.27 | 53.8% | 2,078 | 94.04 | 43.0% | −0.06 negligible |
| GitHub Copilot | 2,139 | 17.65 | 43.0% | 1,752 | 7.33 | 35.2% | +0.25 small |

*Notes:* Shares are of all pull requests by that agent, so agentic shares exclude pull requests still open. Positive δ means accepted pull requests took longer than the human baseline; all accept-time differences are significant at p < 0.05 (Mann–Whitney U). Source: productivity.ipynb (Li, Zhang & Hassan, 2025); the human baseline is not star-filtered.

### Table 9 (p. 10) — Who reviewed the pull requests (share of PRs, %)

Cells found on the page: 35/35 (table_cells).

| Agent | No explicit review | Human only | Bot only | Human and bot | Any human review |
|---|---|---|---|---|---|
| Human (baseline) | 75.3 | 14.7 | 6.4 | 3.6 | 18.3 |
| OpenAI Codex | 66.8 | 12.8 | 15.0 | 5.4 | 18.2 |
| Claude Code | 53.5 | 23.8 | 12.9 | 9.9 | 33.7 |
| Devin | 58.3 | 33.2 | 6.1 | 2.5 | 35.7 |
| Cursor | 42.4 | 32.6 | 18.1 | 6.9 | 39.5 |
| GitHub Copilot | 44.0 | 15.7 | 2.9 | 37.4 | 53.1 |
| All agents | 58.2 | 21.8 | 9.1 | 11.0 | 32.8 |

### Table 10 (p. 12) — AADG controls

Cells found on the page: 8/8 (table_cells).

| # | Control | PM knowledge area | Metric | Trigger for action |
|---|---|---|---|---|
| 1 | Constraint mapping before rollout: measure stage-level lead time to estimate p, baseline ρ₀ and the review-size multiplier s; compute ρ′ and m_sat | Schedule, scope | Share of lead time in coding; review utilization; ρ′ | ρ′ > 0.85, or ρ₀ > 0.70 before rollout: fix review capacity first |
| 2 | Batch-size cap: limit lines changed or files touched per change regardless of how the code was produced; optionally a pull gate on review WIP | Quality, scope | Median change size; change-fail rate; review WIP | Median size grows > 20% after adoption |
| 3 | Measured, not felt, benefits: A/B or staggered rollout with objective lead-time data | Schedule, stakeholders | PRG; cycle time; deployment frequency | PRG > 15 points: re-baseline forecasts |
| 4 | Verification budget: explicit effort allocation for reviewing, testing and understanding generated code | Resources, risk | Review hours per change; escaped defects | Escaped defects rise while velocity rises |
| 5 | Differentiated rollout by expertise and task type: guided use for juniors and unfamiliar code, opt-in for experts on mature systems | Resources, stakeholders | Effect by cohort | Negative effect in any cohort |

*Notes:* The numeric triggers (0.70, 0.85, 20%, 15 points) are starting values for calibration, not validated thresholds; Section 7 proposes how to calibrate them.

### Figure 1 (p. 5) — Closed-form lead-time change against the no-AI baseline, by baseline review utilization ρ₀ and coding-time multiplier m. Left: AI-assisted changes are reviewed at the same cost (s = 1.0). Right: AI-assisted changes cost 20% more review time (s = 1.2). Red is slower; blue is faster; white at lower right is saturated. Dotted lines mark the effects in Table 1.

Shows break-even map.

### Figure 2 (p. 6) — Closed-form versus simulated lead-time change, 23 ungoverned conditions with effective utilization below 0.88. The line is y = x.

Shows closed-form versus simulated lead-time change.

### Figure 3 (p. 7) — Lead-time change under four governance options (s = 1.2). Bars are capped at +60%; the ungoverned Peng bars (ρ₀ = 0.7 and 0.8) and Google (ρ₀ = 0.8) bars are saturated queues.

Shows lead-time change under four governance options.

### Figure 4 (p. 9) — Estimated effect of AI attribution on lead time across specifications (percentage change in lead time, 95% CI). Every point estimate is positive; the single-repository estimates are noisy but share the same sign.

Shows estimated effect of AI attribution on lead time.

### Numbers stated in the text

- p. 1 ✓ “The business case is usually a single headline number, such as “developers are 55% faster”, transplanted from a benchmark task into a project plan.” — Example of a single headline number in AI adoption mandates.
- p. 2 ✓ “The group with GitHub Copilot finished 55.8% faster (95% CI 21–89%).” — Speed increase for developers using GitHub Copilot in a controlled experiment.
- p. 2 ✓ “Becker et al. (METR, 2025) ran a randomized controlled trial with 16 experienced open-source developers working on 246 real issues in their own mature repositories (over one million lines of code; on average five years of prior experience on the project).” — Details of the randomized controlled trial by Becker et al.
- p. 2 ✓ “Developers forecast a 24% speed-up beforehand and estimated a 20% speed-up afterwards, yet AI-allowed issues took 19% longer.” — Forecasted vs actual effects of AI adoption in issues handled by experienced developers.
- p. 2 ✓ “Paradis et al. (Google, 2024) ran a randomized trial with 96 engineers on an enterprise-grade task and estimated a time reduction of about 21% with a large confidence interval (ICSE 2025, SEIP track).” — Details and results of the randomized trial by Paradis et al.
- p. 2 ✓ “DORA (Google Cloud, 2024) surveyed more than 39,000 professionals, building on the delivery-performance metrics of Forsgren, Humble and Kim (2018).” — Survey details of DORA.
- p. 2 ✓ “Modeling associated a 25% increase in AI adoption with an estimated 1.5% decrease in delivery throughput and 7.2% decrease in delivery stability, alongside individual-level gains in perceived productivity.” — Modeled effects of a 25% increase in AI adoption on throughput and stability.
- p. 2 ✓ “The 2025 edition (about 5,000 respondents), retitled State of AI-assisted Software Development , reports that AI adoption is now positively associated with throughput but still with higher delivery instability, and itself describes AI as an amplifier of an organization’s existing strengths and weaknesses.” — Respondent count and findings of the 2025 DORA report.
- p. 3 ✓ “Let p be the share of end-to-end lead time spent in the AI-affected activity (code authoring), and m the time multiplier on that activity ( m = 0.442 for a 55.8% reduction; m = 1.19 for a 19% increase).” — Definitions of multiplier m corresponding to published percentage effects.
- p. 4 ✓ “With q = 3/7, a team at ρ₀ = 0.7 whose AI-assisted changes are 20% larger (s = 1.2) saturates when coding time falls by more than 37%; at ρ₀ = 0.8 and s = 1.2 the threshold is only 9%.” — Coding time reduction thresholds that saturate review given specific parameters.
- p. 4 ✓ “In Becker et al., the forecast was a 24% reduction (−24) and the measurement a 19% increase (+19), so PRG = 43 points.” — Calculation of the Perception-Reality Gap for the Becker et al. study.
- p. 4 ✓ “Even the most optimistic published effect delivers roughly an 11–22% project-level gain under these assumptions, not 55.8%.” — Project-level gain range under Amdahl-type schedule assumptions.
- p. 4 ✓ “A plan that books the task-level headline as a schedule saving overstates the benefit by a factor of 2.5 to 5.” — Factor by which project-level benefit is overstated when directly booking the headline rate.
- p. 4 ✓ “A 25% rise in change volume doubles review wait, and a 50% rise multiplies it sixfold.” — Effect of increased change volume on review wait times.
- p. 5 ✓ “First, the benefit of a large coding speed-up disappears at moderate review load: with s = 1.0 the Google-sized effect (m = 0.79) stops paying at ρ₀ ≈ 0.77 and the Peng-sized effect (m = 0.442) at ρ₀ ≈ 0.68; with s = 1.2 the thresholds fall to ρ₀ ≈ 0.57 and 0.55.” — Baseline review utilizations where lead-time benefits disappear.
- p. 5 ✓ “Second, review-size inflation is a cheap way to lose the benefit: at ρ₀ = 0.5 the Google-sized effect is cancelled once reviews become about 30% costlier (s ≈ 1.30), at ρ₀ = 0.6 once they become about 16% costlier, and at ρ₀ = 0.7 once they become about 5% costlier.” — Cost inflation thresholds in review size that cancel out the Google-sized effect.
- p. 5 ✓ “A team at ρ₀ = 0.7 plans on a Google-sized effect (m = 0.79).” — Assumed team metrics for a worked example.
- p. 5 ✓ “If review cost per change is unchanged (s = 1.0) the closed form predicts a 3.3% shorter lead time.” — Predicted shorter lead time with unchanged review cost.
- p. 5 ✓ “If AI-assisted changes cost 10% more to review (s = 1.1) it predicts a 4.7% longer lead time, and at s = 1.2 review utilization reaches 0.92 and the schedule is at risk.” — Predicted lead time increases and utilization at higher review costs.
- p. 5 ✓ “Each change takes a mean of 3 days of coding and 4 days of other individual work, then waits for review, then spends 2 days in post-merge testing, all with lognormal variation (σ = 0.5).” — Time definitions and variability for individual work stages in the simulation.
- p. 6 ✓ “Each of the 64 conditions ran 8 replications of 1,500 simulated days after a 150-day warm-up.” — Simulation conditions and durations.
- p. 6 ✓ “Baseline coding share of lead time is 30.4% (3.0 of 9.87 days at ρ₀ = 0.5).” — Baseline coding share and days for simulated scenarios.
- p. 6 ✓ “Across the 23 ungoverned conditions with effective utilization below 0.88, its predicted lead-time change differs from the simulated change by 0.31 percentage points on average (maximum 1.68), and it predicts the sign correctly in all 28 conditions with effective utilization below 1 (Figure 2).” — Discrepancies and accuracy of lead-time predictions against simulated changes.
- p. 6 ✓ “Without the variability correction (plain M/M/2) the mean error is 2.2 points (maximum 7.7), so the correction matters.” — Mean error of the model when running without the variability correction.
- p. 6 ✓ “Larger reviews alone, with no coding speed-up, lengthen lead time by 2.8% at ρ₀ = 0.5 and by 11.7% at ρ₀ = 0.7.” — Lengthening of lead time resulting from larger reviews alone at different utilization baselines.
- p. 6 ✓ “The Google effect shortens lead time by 5.8% at ρ₀ = 0.5 with s = 1.0 but lengthens it by 25.4% at ρ₀ = 0.7 with s = 1.2.” — Impact of the Google effect on lead time at specific ρ₀ and s values.
- p. 7 ✓ “The pull gate turns saturated or near-saturated queues into lead-time changes between −1.9% and +10.5%, at a throughput cost of 2% to 10% relative to the same ungoverned system (the ungoverned system’s throughput is flattered by work piling up in its queue).” — Effects of a pull gate on lead-time and throughput under saturation.
- p. 7 ✓ “An extra reviewer does better on both measures (lead time −14.9% to +3.4%, throughput −7% to +32% against the no-AI baseline), which supports control 1, but it costs one more reviewer; the gate is the option when capacity cannot be added.” — Lead time and throughput outcomes of adding an extra reviewer.
- p. 7 ✓ “The gate size was not tuned; at gates of 4, 6, 8 and 12 (ρ₀ = 0.7 and 0.8, s = 1.2) a tighter gate always lowers lead time and always lowers throughput, and at ρ₀ = 0.8 with the Google effect a gate of 4 cuts throughput to 1.25 changes per day, below the 1.42 no-AI baseline (dcm_gate_sensitivity.csv).” — Sensitivity behavior of the gate size across evaluated thresholds.
- p. 8 ✓ “All AI-attributed merges were kept and other merges were randomly sampled to about 1,500 per repository (seed 42), so the 2.2% AI share is not a population rate.” — Sampling strategy applied to the repositories for analysis.
- p. 9 ✓ “After adjusting for size, commit count, repository and quarter, AI-attributed pull requests took 93% longer to merge (95% CI +49% to +150%; randomization p < 0.002).” — Effect size of AI attribution on pull-request merge time.
- p. 9 ✓ “The estimate is positive in every specification, including the unadjusted (+203%) and the size-and-commit-adjusted (+88%) models.” — Robustness of the estimated effect size across specific unadjusted and adjusted models.
- p. 9 ✓ “Dropping each repository in turn leaves the estimate between +82% (without moby) and +99% (without rails), all with intervals excluding zero.” — Range of the estimate when applying a leave-one-out sensitivity analysis across repositories.
- p. 9 ✓ “In the six repositories with at least eight AI pull requests, the estimate is positive in every one (+33% to +158% when each is analysed alone, individually imprecise), heterogeneity is undetectable (I² = 0%, though six repositories carry limited information), and the pooled random-effects estimate is +60% (95% CI +23% to +108%; +13% to +126% with a t-interval on five degrees of freedom).” — Estimate of effect and heterogeneity when analyzing the six repositories with the most AI pull requests.
- p. 9 ✓ “Coarsened exact matching gives a larger estimate (+158%, 95% CI +94% to +249%).” — Estimate derived using coarsened exact matching.
- p. 9 ✓ “Within repository and quarter, AI pull requests were not larger than others (−7%, interval −26% to +18%).” — Difference in size of AI pull requests compared to non-AI pull requests.
- p. 10 ✓ “Restricting to branches of at most 90 days gives +135%, and at most 30 days gives +136%, so very long-lived branches are not driving the result.” — Results of sensitivity checks analyzing time restrictions for branch longevity.
- p. 10 ✓ “In these 13 repositories, pull requests that disclose AI assistance take roughly one-and-a-half to two times as long, from first commit to merge, as comparable pull requests in the same repository and quarter, and the gap is consistent across repositories and specifications.” — Summary of the observed lead time delay for disclosed AI-assisted pull requests.
- p. 10 ✓ “Its AIDev-pop subset covers 33,596 agentic pull requests in 2,807 repositories with more than 100 stars, plus 6,618 human pull requests as a baseline.” — Count of agentic and human pull requests and repositories within the AIDev-pop subset.
- p. 11 ✓ “Accepted Copilot pull requests took a median 17.7 hours, 4.5 times the human 3.9 hours, and only 43% were merged; Devin pull requests were closed unmerged 43% of the time, taking a median 94 hours to reject.” — Turnaround time and outcomes for GitHub Copilot and Devin pull requests.
- p. 11 ✓ “Codex pull requests were accepted in a median of about 50 seconds, which is consistent with merging without a separate reviewer, but the data cannot confirm it.” — Acceptance turnaround time specifically observed for OpenAI Codex.
- p. 11 ✓ “Agentic changes drew more human review: 32.8% of agentic pull requests received any human review against 18.3% of human ones, a factor of 1.8, and 53.1% for Copilot.” — Proportion of human review generated by agentic pull requests compared to humans.
- p. 11 ✓ “Review volume alone does not set turnaround, since Cursor drew 39.5% human review yet was accepted in a median 0.64 hours.” — Human review rate and median acceptance time specifically for Cursor.
- p. 11 ✓ “Between repositories with 100 to 500 stars and those with 500 or more, the merged share fell for all five agents (Claude Code from 77% to 47%, Codex from 87% to 66%), and the Codex median time to accept rose from about 0.5 minutes to about 20 minutes.” — Effect of repository size (stars) on merged shares and acceptance times for agents.
- p. 13 ✓ “Project-level lead-time change is predicted by the DCM closed form within ±5 percentage points when p, ρ₀ and s are measured at baseline.” — Accuracy hypothesis of DCM closed-form predictions for lead-time change.
- p. 13 ✓ “Teams with baseline ρ₀ > 0.70 show higher post-adoption review wait than teams with ρ₀ < 0.60.” — Hypothesized effect of pre-adoption utilization on post-adoption review wait times.
- p. 14 ✓ “A closed-form approximation agrees with a simulation to within a third of a percentage point on average, and in the simulation adding review capacity or gating review work in progress keeps lead time bounded.” — Average agreement between the simulated performance and closed-form estimation.
- p. 14 ✓ “Data from 8,576 real merged pull requests in 13 repositories point the same way: AI-attributed changes took about 90% longer to merge after adjustment, consistently across repositories and specifications, although the data cannot show that review is the bottleneck.” — Summary finding regarding merged time for AI-attributed changes from repository data mining.

## c. The estimates mapped to the estimands

### E_T2_Lead_Full — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_Full_tbl6 | supporting | Table 6, col Lead, AI (h), row All | Descriptive medians | 8385 | 22.3 |  | 191 | 111.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✗ “All” |  |
| est_T2_Lead_Full_unadj | robustness | Table 7, col Estimate, row Unadjusted, repository effects | Unadjusted, repository effects |  | 22.3 |  |  |  |  |  | +203% | 203 | percent_change | percent |  | [128, 302] |  | < 0.001 |  |  | p. 8 ✓ “Unadjusted, repository effects \| +203% \| +128% to +302% \| < 0.001 \|” | p. 9 ✓ “The estimate is positive in every specification, including the unadjusted (+203%) and the size-and-commit-adjusted (+88%) models.” |
| est_T2_Lead_Full_adj_size | supporting | Table 7, col Estimate, row Adjusted for size and commit count | Adjusted for size and commit count |  | 22.3 |  |  |  |  |  | +88% | 88 | percent_change | percent |  | [47, 141] |  | < 0.001 |  |  | p. 8 ✓ “Adjusted for size and commit count \| +88% \| +47% to +141% \| < 0.001 \|” | p. 9 ✓ “The estimate is positive in every specification, including the unadjusted (+203%) and the size-and-commit-adjusted (+88%) models.” |
| est_T2_Lead_Full_adj_q | main | Table 7, col Estimate, row Adjusted, plus quarter effects (primary) | Adjusted, plus quarter effects |  | 22.3 |  |  |  |  |  | +93% | 93 | percent_change | percent |  | [49, 150] |  | < 0.001 |  |  | p. 8 ✓ “Adjusted, plus quarter effects (primary) \| +93% \| +49% to +150% \| < 0.001 \|” | p. 9 ✓ “After adjusting for size, commit count, repository and quarter, AI-attributed pull requests took 93% longer to merge (95% CI +49% to +150%; randomization p < 0.002).” |
| est_T2_Lead_Full_rand1 | robustness | Table 7, col Estimate, row Randomization test, same model (within repo × quarter): 0 of 1,000 shuffles as extreme | Randomization test, same model (within repo × quarter) |  | 22.3 |  |  |  |  |  | n/a |  |  |  |  |  |  | < 0.002 |  |  | p. 8 ✓ “Randomization test, same model (within repo × quarter): 0 of 1,000 shuffles as extreme” | p. 9 ✓ “After adjusting for size, commit count, repository and quarter, AI-attributed pull requests took 93% longer to merge (95% CI +49% to +150%; randomization p < 0.002).” |
| est_T2_Lead_Full_rand2 | robustness | Table 7, col Estimate, row Randomization test, within repository only (no quarter) | Randomization test, within repository only (no quarter) |  | 22.3 |  |  |  |  |  | n/a |  |  |  |  |  |  | < 0.002 |  |  | p. 9 ✓ “Randomization test, within repository only (no quarter)” |  |
| est_T2_Lead_Full_loo_moby | robustness | Table 7, col Estimate, row Leave out moby (lowest leave-one-out estimate) | Leave out moby |  | 22.3 |  |  |  |  |  | +82% | 82 | percent_change | percent |  | [37, 143] |  | < 0.001 |  |  | p. 9 ✓ “Leave out moby (lowest leave-one-out estimate) \| +82% \| +37% to +143% \| < 0.001 \|” | p. 9 ✓ “Dropping each repository in turn leaves the estimate between +82% (without moby) and +99% (without rails), all with intervals excluding zero.” |
| est_T2_Lead_Full_loo_rails | robustness | Table 7, col Estimate, row Leave out rails (previously dominant) | Leave out rails |  | 22.3 |  |  |  |  |  | +99% | 99 | percent_change | percent |  | [47, 168] |  | < 0.001 |  |  | p. 9 ✓ “Leave out rails (previously dominant) \| +99% \| +47% to +168% \| < 0.001 \|” | p. 9 ✓ “Dropping each repository in turn leaves the estimate between +82% (without moby) and +99% (without rails), all with intervals excluding zero.” |
| est_T2_Lead_Full_loo_presta | robustness | Table 7, col Estimate, row Leave out prestashop | Leave out prestashop |  | 22.3 |  |  |  |  |  | +98% | 98 | percent_change | percent |  | [44, 173] |  | < 0.001 |  |  | p. 9 ✓ “Leave out prestashop \| +98% \| +44% to +173% \| < 0.001 \|” |  |
| est_T2_Lead_Full_loo_vscode | robustness | Table 7, col Estimate, row Leave out vscode | Leave out vscode |  | 22.3 |  |  |  |  |  | +89% | 89 | percent_change | percent |  | [46, 146] |  | < 0.001 |  |  | p. 9 ✓ “Leave out vscode \| +89% \| +46% to +146% \| < 0.001 \|” |  |
| est_T2_Lead_Full_cem | robustness | Table 7, col Estimate, row Coarsened exact matching (54 cells, 191 AI matched) | Coarsened exact matching |  | 22.3 |  |  |  |  |  | +158% | 158 | percent_change | percent |  | [94, 249] |  | < 0.001 |  |  | p. 9 ✓ “Coarsened exact matching (54 cells, 191 AI matched)” | p. 9 ✓ “Coarsened exact matching gives a larger estimate (+158%, 95% CI +94% to +249%).” |

*Why est_T2_Lead_Full_adj_q is the main estimate:* Explicitly labeled 'primary' in the table and highlighted as the main adjusted result in the text.

### E_T2_Size_Full — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_Full_tbl6 | supporting | Table 6, col Size, AI (lines), row All | Descriptive medians | 8385 | 31 |  | 191 | 71 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✗ “All” |  |
| est_T2_Size_Full_adj | main | Table 7, col Estimate, row Change size (lines), adjusted, AI vs other | Adjusted model |  | 31 |  |  |  |  |  | −7% | -7 | percent_change | percent |  | [-26, 18] | 0.55 |  |  |  | p. 9 ✓ “Change size (lines), adjusted, AI vs other \| −7% \| −26% to +18% \| 0.550 \|” | p. 9 ✓ “Within repository and quarter, AI pull requests were not larger than others (−7%, interval −26% to +18%).” |

*Why est_T2_Size_Full_adj is the main estimate:* Adjusted regression estimate of the effect.

### E_T2_Lead_rails — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for rails/rails.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_rails_tbl6 | supporting | Table 6, col Lead, AI (h), row rails/rails | Descriptive medians | 656 | 12.7 |  | 62 | 46.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “rails/rails” |  |
| est_T2_Lead_rails_tbl7 | main | Table 7, col Estimate, row rails/rails alone (62 AI) | Regression within repository |  | 12.7 |  |  |  |  |  | +36% | 36 | percent_change | percent |  | [-19, 126] | 0.241 |  |  |  | p. 9 ✓ “rails/rails alone (62 AI)” |  |

*Why est_T2_Lead_rails_tbl7 is the main estimate:* Regression estimate of the subgroup.

### E_T2_Size_rails — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for rails/rails.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_rails_tbl6 | main | Table 6, col Size, AI (lines), row rails/rails | Descriptive medians | 656 | 17 |  | 62 | 28 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “rails/rails” |  |

*Why est_T2_Size_rails_tbl6 is the main estimate:* Descriptive medians, the only estimate of this subgroup outcome.

### E_T2_Lead_PrestaShop — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for PrestaShop/PrestaShop.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_PrestaShop_tbl6 | supporting | Table 6, col Lead, AI (h), row PrestaShop/PrestaShop | Descriptive medians | 1361 | 68.0 |  | 59 | 337.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “PrestaShop/PrestaShop” |  |
| est_T2_Lead_PrestaShop_tbl7 | main | Table 7, col Estimate, row PrestaShop/PrestaShop alone (59 AI) | Regression within repository |  | 68.0 |  |  |  |  |  | +42% | 42 | percent_change | percent |  | [-8, 120] | 0.112 |  |  |  | p. 9 ✓ “PrestaShop/PrestaShop alone (59 AI)” |  |

*Why est_T2_Lead_PrestaShop_tbl7 is the main estimate:* Regression estimate of the subgroup.

### E_T2_Size_PrestaShop — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for PrestaShop/PrestaShop.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_PrestaShop_tbl6 | main | Table 6, col Size, AI (lines), row PrestaShop/PrestaShop | Descriptive medians | 1361 | 56 |  | 59 | 138 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “PrestaShop/PrestaShop” |  |

*Why est_T2_Size_PrestaShop_tbl6 is the main estimate:* Descriptive medians, the only estimate of this subgroup outcome.

### E_T2_Lead_moby — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for moby/moby.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_moby_tbl6 | supporting | Table 6, col Lead, AI (h), row moby/moby | Descriptive medians | 1454 | 20.2 |  | 29 | 90.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “moby/moby” |  |
| est_T2_Lead_moby_tbl7 | main | Table 7, col Estimate, row moby/moby alone (29 AI) | Regression within repository |  | 20.2 |  |  |  |  |  | +158% | 158 | percent_change | percent |  | [39, 378] | 0.003 |  |  |  | p. 9 ✓ “moby/moby alone (29 AI)” |  |

*Why est_T2_Lead_moby_tbl7 is the main estimate:* Regression estimate of the subgroup.

### E_T2_Size_moby — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for moby/moby.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_moby_tbl6 | main | Table 6, col Size, AI (lines), row moby/moby | Descriptive medians | 1454 | 41 |  | 29 | 229 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “moby/moby” |  |

*Why est_T2_Size_moby_tbl6 is the main estimate:* Descriptive medians, the only estimate of this subgroup outcome.

### E_T2_Lead_vscode — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for microsoft/vscode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_vscode_tbl6 | supporting | Table 6, col Lead, AI (h), row microsoft/vscode | Descriptive medians | 1022 | 1.9 |  | 13 | 19.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “microsoft/vscode” |  |
| est_T2_Lead_vscode_tbl7 | main | Table 7, col Estimate, row microsoft/vscode alone (13 AI) | Regression within repository |  | 1.9 |  |  |  |  |  | +120% | 120 | percent_change | percent |  | [-41, 721] | 0.242 |  |  |  | p. 9 ✓ “microsoft/vscode alone (13 AI)” |  |

*Why est_T2_Lead_vscode_tbl7 is the main estimate:* Regression estimate of the subgroup.

### E_T2_Size_vscode — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for microsoft/vscode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_vscode_tbl6 | main | Table 6, col Size, AI (lines), row microsoft/vscode | Descriptive medians | 1022 | 35 |  | 13 | 154 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “microsoft/vscode” |  |

*Why est_T2_Size_vscode_tbl6 is the main estimate:* Descriptive medians, the only estimate of this subgroup outcome.

### E_T2_Lead_symfony — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for symfony/symfony.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_symfony_tbl6 | supporting | Table 6, col Lead, AI (h), row symfony/symfony | Descriptive medians | 593 | 18.9 |  | 12 | 12.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “symfony/symfony” |  |
| est_T2_Lead_symfony_tbl7 | main | Table 7, col Estimate, row symfony/symfony alone (12 AI) | Regression within repository |  | 18.9 |  |  |  |  |  | +33% | 33 | percent_change | percent |  | [-58, 327] | 0.629 |  |  |  | p. 9 ✓ “symfony/symfony alone (12 AI)” |  |

*Why est_T2_Lead_symfony_tbl7 is the main estimate:* Regression estimate of the subgroup.

### E_T2_Size_symfony — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for symfony/symfony.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_symfony_tbl6 | main | Table 6, col Size, AI (lines), row symfony/symfony | Descriptive medians | 593 | 42 |  | 12 | 28 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “symfony/symfony” |  |

*Why est_T2_Size_symfony_tbl6 is the main estimate:* Descriptive medians, the only estimate of this subgroup outcome.

### E_T2_Lead_opencv — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for opencv/opencv.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_opencv_tbl6 | supporting | Table 6, col Lead, AI (h), row opencv/opencv | Descriptive medians | 682 | 22.4 |  | 8 | 32.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “opencv/opencv” |  |
| est_T2_Lead_opencv_tbl7 | main | Table 7, col Estimate, row opencv/opencv alone (8 AI) | Regression within repository |  | 22.4 |  |  |  |  |  | +55% | 55 | percent_change | percent |  | [-35, 268] | 0.32 |  |  |  | p. 9 ✓ “opencv/opencv alone (8 AI)” |  |

*Why est_T2_Lead_opencv_tbl7 is the main estimate:* Regression estimate of the subgroup.

### E_T2_Size_opencv — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for opencv/opencv.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_opencv_tbl6 | main | Table 6, col Size, AI (lines), row opencv/opencv | Descriptive medians | 682 | 15 |  | 8 | 19 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “opencv/opencv” |  |

*Why est_T2_Size_opencv_tbl6 is the main estimate:* Descriptive medians, the only estimate of this subgroup outcome.

### E_T2_Lead_containerd — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for containerd/containerd.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_containerd_tbl6 | main | Table 6, col Lead, AI (h), row containerd/containerd | Descriptive medians | 1449 | 37.9 |  | 5 | 132.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “containerd/containerd” |  |

*Why est_T2_Lead_containerd_tbl6 is the main estimate:* Descriptive medians, the only estimate for this repository.

### E_T2_Size_containerd — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for containerd/containerd.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_containerd_tbl6 | main | Table 6, col Size, AI (lines), row containerd/containerd | Descriptive medians | 1449 | 26 |  | 5 | 175 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “containerd/containerd” |  |

*Why est_T2_Size_containerd_tbl6 is the main estimate:* Descriptive medians, the only estimate for this repository.

### E_T2_Lead_doctrine — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for doctrine/orm.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_doctrine_tbl6 | main | Table 6, col Lead, AI (h), row doctrine/orm | Descriptive medians | 420 | 60.9 |  | 2 | 225.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “doctrine/orm” |  |

*Why est_T2_Lead_doctrine_tbl6 is the main estimate:* Descriptive medians, the only estimate for this repository.

### E_T2_Size_doctrine — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for doctrine/orm.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_doctrine_tbl6 | main | Table 6, col Size, AI (lines), row doctrine/orm | Descriptive medians | 420 | 54 |  | 2 | 77 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “doctrine/orm” |  |

*Why est_T2_Size_doctrine_tbl6 is the main estimate:* Descriptive medians, the only estimate for this repository.

### E_T2_Lead_laravel — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for laravel/framework.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_laravel_tbl6 | main | Table 6, col Lead, AI (h), row laravel/framework | Descriptive medians | 9 | 0.1 |  | 1 | 906.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “laravel/framework” |  |

*Why est_T2_Lead_laravel_tbl6 is the main estimate:* Descriptive medians, the only estimate for this repository.

### E_T2_Size_laravel — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Size, for laravel/framework.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Size_laravel_tbl6 | main | Table 6, col Size, AI (lines), row laravel/framework | Descriptive medians | 9 | 6 |  | 1 | 413 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “laravel/framework” |  |

*Why est_T2_Size_laravel_tbl6 is the main estimate:* Descriptive medians, the only estimate for this repository.

### E_T2_Lead_six — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for six repositories.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_six_meta | main | Table 7, col Estimate, row Random-effects meta-analysis, six repositories | Random-effects meta-analysis |  |  |  |  |  |  |  | +60% | 60 | percent_change | percent |  | [23, 108] |  | < 0.001 |  |  | p. 9 ✓ “Random-effects meta-analysis, six repositories \| +60% \| +23% to +108% \| < 0.001 \|” | p. 9 ✓ “and the pooled random-effects estimate is +60% (95% CI +23% to +108%; +13% to +126% with a t-interval on five degrees of freedom).” |
| est_T2_Lead_six_t | robustness | Table 7, col Estimate, row same, t-interval with 5 degrees of freedom | t-interval |  |  |  |  |  |  |  | +60% | 60 | percent_change | percent |  | [13, 126] | 0.017 |  |  |  | p. 9 ✓ “same, t-interval with 5 degrees of freedom” |  |

*Why est_T2_Lead_six_meta is the main estimate:* Primary pooled meta-analysis estimate for this subgroup.

### E_T2_Lead_90days — In 13 open-source repositories, AI-attributed pull requests versus Other merges on Lead time, for Lead time ≤ 90 days only.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Lead_90days_tbl7 | main | Table 7, col Estimate, row Lead time ≤ 90 days only (sensitivity) | Subgroup restriction (≤ 90 days) |  |  |  |  |  |  |  | +135% | 135 | percent_change | percent |  | [82, 205] |  | < 0.001 |  |  | p. 9 ✓ “Lead time ≤ 90 days only (sensitivity)” | p. 10 ✓ “Restricting to branches of at most 90 days gives +135%, and at most 30 days gives +136%, so very long-lived branches are not driving the result.” |

*Why est_T2_Lead_90days_tbl7 is the main estimate:* The only estimate for this sample restriction.

### E_T3_Codex_Accept — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Hours to accept, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Codex_Accept_tbl8 | main | Table 8, col Median hours to accept, row OpenAI Codex | Descriptive median | 5081 | 3.89 |  | 18004 | 0.014 |  |  |  |  |  |  |  |  |  | < 0.05 |  |  | p. 10 ✓ “OpenAI Codex” | p. 11 ✓ “Codex pull requests were accepted in a median of about 50 seconds” |

*Why est_T3_Codex_Accept_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Cursor_Accept — In AIDev agentic pull requests, Cursor versus Human (baseline) on Hours to accept, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Cursor_Accept_tbl8 | main | Table 8, col Median hours to accept, row Cursor | Descriptive median | 5081 | 3.89 |  | 1005 | 0.64 |  |  |  |  |  |  |  |  |  | < 0.05 |  |  | p. 10 ✗ “Cursor” |  |

*Why est_T3_Cursor_Accept_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Claude_Accept — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Hours to accept, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Claude_Accept_tbl8 | main | Table 8, col Median hours to accept, row Claude Code | Descriptive median | 5081 | 3.89 |  | 271 | 1.47 |  |  |  |  |  |  |  |  |  | < 0.05 |  |  | p. 10 ✓ “Claude Code” |  |

*Why est_T3_Claude_Accept_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Devin_Accept — In AIDev agentic pull requests, Devin versus Human (baseline) on Hours to accept, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Devin_Accept_tbl8 | main | Table 8, col Median hours to accept, row Devin | Descriptive median | 5081 | 3.89 |  | 2595 | 2.27 |  |  |  |  |  |  |  |  |  | < 0.05 |  |  | p. 10 ✗ “Devin” |  |

*Why est_T3_Devin_Accept_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Copilot_Accept — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Hours to accept, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Copilot_Accept_tbl8 | main | Table 8, col Median hours to accept, row GitHub Copilot | Descriptive median | 5081 | 3.89 |  | 2139 | 17.65 |  |  |  |  |  |  |  |  |  | < 0.05 |  |  | p. 10 ✓ “GitHub Copilot” | p. 11 ✓ “Accepted Copilot pull requests took a median 17.7 hours, 4.5 times the human 3.9 hours, and only 43% were merged” |

*Why est_T3_Copilot_Accept_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Codex_Merged — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Merged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Codex_Merged_tbl8 | main | Table 8, col Merged share, row OpenAI Codex | Descriptive share |  | 76.8 |  |  | 82.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “OpenAI Codex” |  |

*Why est_T3_Codex_Merged_tbl8 is the main estimate:* Primary descriptive share provided in the table.

### E_T3_Cursor_Merged — In AIDev agentic pull requests, Cursor versus Human (baseline) on Merged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Cursor_Merged_tbl8 | main | Table 8, col Merged share, row Cursor | Descriptive share |  | 76.8 |  |  | 65.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✗ “Cursor” |  |

*Why est_T3_Cursor_Merged_tbl8 is the main estimate:* Primary descriptive share provided in the table.

### E_T3_Claude_Merged — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Merged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Claude_Merged_tbl8 | main | Table 8, col Merged share, row Claude Code | Descriptive share |  | 76.8 |  |  | 59.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Claude Code” |  |

*Why est_T3_Claude_Merged_tbl8 is the main estimate:* Primary descriptive share provided in the table.

### E_T3_Devin_Merged — In AIDev agentic pull requests, Devin versus Human (baseline) on Merged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Devin_Merged_tbl8 | main | Table 8, col Merged share, row Devin | Descriptive share |  | 76.8 |  |  | 53.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✗ “Devin” |  |

*Why est_T3_Devin_Merged_tbl8 is the main estimate:* Primary descriptive share provided in the table.

### E_T3_Copilot_Merged — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Merged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Copilot_Merged_tbl8 | main | Table 8, col Merged share, row GitHub Copilot | Descriptive share |  | 76.8 |  |  | 43.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “GitHub Copilot” | p. 11 ✓ “Accepted Copilot pull requests took a median 17.7 hours, 4.5 times the human 3.9 hours, and only 43% were merged” |

*Why est_T3_Copilot_Merged_tbl8 is the main estimate:* Primary descriptive share provided in the table.

### E_T3_Codex_Reject — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Hours to reject, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Codex_Reject_tbl8 | main | Table 8, col Median hours to reject, row OpenAI Codex | Descriptive median | 1068 | 27.55 |  | 2989 | 1.65 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “OpenAI Codex” |  |

*Why est_T3_Codex_Reject_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Cursor_Reject — In AIDev agentic pull requests, Cursor versus Human (baseline) on Hours to reject, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Cursor_Reject_tbl8 | main | Table 8, col Median hours to reject, row Cursor | Descriptive median | 1068 | 27.55 |  | 342 | 5.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✗ “Cursor” |  |

*Why est_T3_Cursor_Reject_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Claude_Reject — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Hours to reject, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Claude_Reject_tbl8 | main | Table 8, col Median hours to reject, row Claude Code | Descriptive median | 1068 | 27.55 |  | 109 | 8.26 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Claude Code” |  |

*Why est_T3_Claude_Reject_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Devin_Reject — In AIDev agentic pull requests, Devin versus Human (baseline) on Hours to reject, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Devin_Reject_tbl8 | main | Table 8, col Median hours to reject, row Devin | Descriptive median | 1068 | 27.55 |  | 2078 | 94.04 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✗ “Devin” | p. 11 ✓ “Devin pull requests were closed unmerged 43% of the time, taking a median 94 hours to reject.” |

*Why est_T3_Devin_Reject_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Copilot_Reject — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Hours to reject, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Copilot_Reject_tbl8 | main | Table 8, col Median hours to reject, row GitHub Copilot | Descriptive median | 1068 | 27.55 |  | 1752 | 7.33 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “GitHub Copilot” |  |

*Why est_T3_Copilot_Reject_tbl8 is the main estimate:* Primary descriptive median provided in the table.

### E_T3_Codex_Unmerged — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Closed-unmerged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Codex_Unmerged_tbl8 | main | Table 8, col Closed-unmerged share, row OpenAI Codex | Descriptive share |  | 16.1 |  |  | 13.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “OpenAI Codex” |  |

*Why est_T3_Codex_Unmerged_tbl8 is the main estimate:* Primary descriptive share provided in the table.

### E_T3_Cursor_Unmerged — In AIDev agentic pull requests, Cursor versus Human (baseline) on Closed-unmerged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Cursor_Unmerged_tbl8 | main | Table 8, col Closed-unmerged share, row Cursor | Descriptive share |  | 16.1 |  |  | 22.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✗ “Cursor” |  |

*Why est_T3_Cursor_Unmerged_tbl8 is the main estimate:* Primary descriptive share provided in the table.

### E_T3_Claude_Unmerged — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Closed-unmerged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Claude_Unmerged_tbl8 | main | Table 8, col Closed-unmerged share, row Claude Code | Descriptive share |  | 16.1 |  |  | 23.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Claude Code” |  |

*Why est_T3_Claude_Unmerged_tbl8 is the main estimate:* Primary descriptive share provided in the table.

### E_T3_Devin_Unmerged — In AIDev agentic pull requests, Devin versus Human (baseline) on Closed-unmerged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Devin_Unmerged_Main | main | Table 8, col Closed-unmerged share, row Devin | Summary statistics |  | 16.1 |  |  | 43.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Devin \| 2,595 \| 2.27 \| 53.8% \| 2,078 \| 94.04 \| 43.0% \| −0.06 negligible” | p. 11 ✓ “Devin pull requests were closed unmerged 43% of the time” |

*Why EST_E_T3_Devin_Unmerged_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Copilot_Unmerged — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Closed-unmerged share, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Copilot_Unmerged_Main | main | Table 8, col Closed-unmerged share, row GitHub Copilot | Summary statistics |  | 16.1 |  |  | 35.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “GitHub Copilot \| 2,139 \| 17.65 \| 43.0% \| 1,752 \| 7.33 \| 35.2% \| +0.25 small” |  |

*Why EST_E_T3_Copilot_Unmerged_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Codex_Delta — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Accept time vs human, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Codex_Delta_Main | main | Table 8, col Accept time vs human (Cliff’s δ), row OpenAI Codex | Summary statistics |  |  |  |  |  |  |  | −0.72 large | -0.72 | other | Cliff's δ |  |  |  | < 0.05 |  |  | p. 10 ✓ “OpenAI Codex \| 18,004 \| 0.014 \| 82.6% \| 2,989 \| 1.65 \| 13.7% \| −0.72 large” |  |

*Why EST_E_T3_Codex_Delta_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Cursor_Delta — In AIDev agentic pull requests, Cursor versus Human (baseline) on Accept time vs human, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Cursor_Delta_Main | main | Table 8, col Accept time vs human (Cliff’s δ), row Cursor | Summary statistics |  |  |  |  |  |  |  | −0.28 small | -0.28 | other | Cliff's δ |  |  |  | < 0.05 |  |  | p. 10 ✓ “Cursor \| 1,005 \| 0.64 \| 65.2% \| 342 \| 5.80 \| 22.2% \| −0.28 small” |  |

*Why EST_E_T3_Cursor_Delta_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Claude_Delta — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Accept time vs human, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Claude_Delta_Main | main | Table 8, col Accept time vs human (Cliff’s δ), row Claude Code | Summary statistics |  |  |  |  |  |  |  | −0.13 negligible | -0.13 | other | Cliff's δ |  |  |  | < 0.05 |  |  | p. 10 ✓ “Claude Code \| 271 \| 1.47 \| 59.0% \| 109 \| 8.26 \| 23.8% \| −0.13 negligible” |  |

*Why EST_E_T3_Claude_Delta_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Devin_Delta — In AIDev agentic pull requests, Devin versus Human (baseline) on Accept time vs human, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Devin_Delta_Main | main | Table 8, col Accept time vs human (Cliff’s δ), row Devin | Summary statistics |  |  |  |  |  |  |  | −0.06 negligible | -0.06 | other | Cliff's δ |  |  |  | < 0.05 |  |  | p. 10 ✓ “Devin \| 2,595 \| 2.27 \| 53.8% \| 2,078 \| 94.04 \| 43.0% \| −0.06 negligible” |  |

*Why EST_E_T3_Devin_Delta_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Copilot_Delta — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Accept time vs human, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Copilot_Delta_Main | main | Table 8, col Accept time vs human (Cliff’s δ), row GitHub Copilot | Summary statistics |  |  |  |  |  |  |  | +0.25 small | 0.25 | other | Cliff's δ |  |  |  | < 0.05 |  |  | p. 10 ✓ “GitHub Copilot \| 2,139 \| 17.65 \| 43.0% \| 1,752 \| 7.33 \| 35.2% \| +0.25 small” |  |

*Why EST_E_T3_Copilot_Delta_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Codex_NoExplicitReview — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on No explicit review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Codex_NoExplicitReview_Main | main | Table 9, col No explicit review, row OpenAI Codex | Summary statistics |  | 75.3 |  |  | 66.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “OpenAI Codex \| 66.8 \| 12.8 \| 15.0 \| 5.4 \| 18.2” |  |

*Why EST_E_T3_Codex_NoExplicitReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Claude_NoExplicitReview — In AIDev agentic pull requests, Claude Code versus Human (baseline) on No explicit review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Claude_NoExplicitReview_Main | main | Table 9, col No explicit review, row Claude Code | Summary statistics |  | 75.3 |  |  | 53.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Claude Code \| 53.5 \| 23.8 \| 12.9 \| 9.9 \| 33.7” |  |

*Why EST_E_T3_Claude_NoExplicitReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Devin_NoExplicitReview — In AIDev agentic pull requests, Devin versus Human (baseline) on No explicit review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Devin_NoExplicitReview_Main | main | Table 9, col No explicit review, row Devin | Summary statistics |  | 75.3 |  |  | 58.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Devin \| 58.3 \| 33.2 \| 6.1 \| 2.5 \| 35.7” |  |

*Why EST_E_T3_Devin_NoExplicitReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Cursor_NoExplicitReview — In AIDev agentic pull requests, Cursor versus Human (baseline) on No explicit review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Cursor_NoExplicitReview_Main | main | Table 9, col No explicit review, row Cursor | Summary statistics |  | 75.3 |  |  | 42.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Cursor \| 42.4 \| 32.6 \| 18.1 \| 6.9 \| 39.5” |  |

*Why EST_E_T3_Cursor_NoExplicitReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Copilot_NoExplicitReview — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on No explicit review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Copilot_NoExplicitReview_Main | main | Table 9, col No explicit review, row GitHub Copilot | Summary statistics |  | 75.3 |  |  | 44.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “GitHub Copilot \| 44.0 \| 15.7 \| 2.9 \| 37.4 \| 53.1” |  |

*Why EST_E_T3_Copilot_NoExplicitReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_AllAgents_NoExplicitReview — In AIDev agentic pull requests, All agents versus Human (baseline) on No explicit review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_AllAgents_NoExplicitReview_Main | main | Table 9, col No explicit review, row All agents | Summary statistics |  | 75.3 |  |  | 58.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “All agents \| 58.2 \| 21.8 \| 9.1 \| 11.0 \| 32.8” |  |

*Why EST_E_T3_AllAgents_NoExplicitReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Codex_AnyHumanReview — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Any human review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Codex_AnyHumanReview_Main | main | Table 9, col Any human review, row OpenAI Codex | Summary statistics |  | 18.3 |  |  | 18.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “OpenAI Codex \| 66.8 \| 12.8 \| 15.0 \| 5.4 \| 18.2” | p. 11 ✓ “Codex is the exception at 18.2%.” |

*Why EST_E_T3_Codex_AnyHumanReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Claude_AnyHumanReview — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Any human review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Claude_AnyHumanReview_Main | main | Table 9, col Any human review, row Claude Code | Summary statistics |  | 18.3 |  |  | 33.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Claude Code \| 53.5 \| 23.8 \| 12.9 \| 9.9 \| 33.7” |  |

*Why EST_E_T3_Claude_AnyHumanReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Devin_AnyHumanReview — In AIDev agentic pull requests, Devin versus Human (baseline) on Any human review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Devin_AnyHumanReview_Main | main | Table 9, col Any human review, row Devin | Summary statistics |  | 18.3 |  |  | 35.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Devin \| 58.3 \| 33.2 \| 6.1 \| 2.5 \| 35.7” |  |

*Why EST_E_T3_Devin_AnyHumanReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Cursor_AnyHumanReview — In AIDev agentic pull requests, Cursor versus Human (baseline) on Any human review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Cursor_AnyHumanReview_Main | main | Table 9, col Any human review, row Cursor | Summary statistics |  | 18.3 |  |  | 39.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Cursor \| 42.4 \| 32.6 \| 18.1 \| 6.9 \| 39.5” | p. 11 ✓ “Review volume alone does not set turnaround, since Cursor drew 39.5% human review yet was accepted in a median 0.64 hours.” |

*Why EST_E_T3_Cursor_AnyHumanReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Copilot_AnyHumanReview — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Any human review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Copilot_AnyHumanReview_Main | main | Table 9, col Any human review, row GitHub Copilot | Summary statistics |  | 18.3 |  |  | 53.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “GitHub Copilot \| 44.0 \| 15.7 \| 2.9 \| 37.4 \| 53.1” | p. 11 ✓ “Agentic changes drew more human review: 32.8% of agentic pull requests received any human review against 18.3% of human ones, a factor of 1.8, and 53.1% for Copilot.” |

*Why EST_E_T3_Copilot_AnyHumanReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_AllAgents_AnyHumanReview — In AIDev agentic pull requests, All agents versus Human (baseline) on Any human review, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_AllAgents_AnyHumanReview_Main | main | Table 9, col Any human review, row All agents | Summary statistics |  | 18.3 |  |  | 32.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “All agents \| 58.2 \| 21.8 \| 9.1 \| 11.0 \| 32.8” | p. 11 ✓ “Agentic changes drew more human review: 32.8% of agentic pull requests received any human review against 18.3% of human ones, a factor of 1.8” |

*Why EST_E_T3_AllAgents_AnyHumanReview_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Codex_HumanOnly — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Human only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Codex_HumanOnly_Main | main | Table 9, col Human only, row OpenAI Codex | Summary statistics |  | 14.7 |  |  | 12.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “OpenAI Codex \| 66.8 \| 12.8 \| 15.0 \| 5.4 \| 18.2” |  |

*Why EST_E_T3_Codex_HumanOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Claude_HumanOnly — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Human only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Claude_HumanOnly_Main | main | Table 9, col Human only, row Claude Code | Summary statistics |  | 14.7 |  |  | 23.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Claude Code \| 53.5 \| 23.8 \| 12.9 \| 9.9 \| 33.7” |  |

*Why EST_E_T3_Claude_HumanOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Devin_HumanOnly — In AIDev agentic pull requests, Devin versus Human (baseline) on Human only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Devin_HumanOnly_Main | main | Table 9, col Human only, row Devin | Summary statistics |  | 14.7 |  |  | 33.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Devin \| 58.3 \| 33.2 \| 6.1 \| 2.5 \| 35.7” |  |

*Why EST_E_T3_Devin_HumanOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Cursor_HumanOnly — In AIDev agentic pull requests, Cursor versus Human (baseline) on Human only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Cursor_HumanOnly_Main | main | Table 9, col Human only, row Cursor | Summary statistics |  | 14.7 |  |  | 32.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Cursor \| 42.4 \| 32.6 \| 18.1 \| 6.9 \| 39.5” |  |

*Why EST_E_T3_Cursor_HumanOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Copilot_HumanOnly — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Human only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Copilot_HumanOnly_Main | main | Table 9, col Human only, row GitHub Copilot | Summary statistics |  | 14.7 |  |  | 15.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “GitHub Copilot \| 44.0 \| 15.7 \| 2.9 \| 37.4 \| 53.1” |  |

*Why EST_E_T3_Copilot_HumanOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_AllAgents_HumanOnly — In AIDev agentic pull requests, All agents versus Human (baseline) on Human only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_AllAgents_HumanOnly_Main | main | Table 9, col Human only, row All agents | Summary statistics |  | 14.7 |  |  | 21.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “All agents \| 58.2 \| 21.8 \| 9.1 \| 11.0 \| 32.8” |  |

*Why EST_E_T3_AllAgents_HumanOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Codex_BotOnly — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Bot only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Codex_BotOnly_Main | main | Table 9, col Bot only, row OpenAI Codex | Summary statistics |  | 6.4 |  |  | 15.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “OpenAI Codex \| 66.8 \| 12.8 \| 15.0 \| 5.4 \| 18.2” |  |

*Why EST_E_T3_Codex_BotOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Claude_BotOnly — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Bot only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Claude_BotOnly_Main | main | Table 9, col Bot only, row Claude Code | Summary statistics |  | 6.4 |  |  | 12.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Claude Code \| 53.5 \| 23.8 \| 12.9 \| 9.9 \| 33.7” |  |

*Why EST_E_T3_Claude_BotOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Devin_BotOnly — In AIDev agentic pull requests, Devin versus Human (baseline) on Bot only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Devin_BotOnly_Main | main | Table 9, col Bot only, row Devin | Summary statistics |  | 6.4 |  |  | 6.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Devin \| 58.3 \| 33.2 \| 6.1 \| 2.5 \| 35.7” |  |

*Why EST_E_T3_Devin_BotOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Cursor_BotOnly — In AIDev agentic pull requests, Cursor versus Human (baseline) on Bot only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Cursor_BotOnly_Main | main | Table 9, col Bot only, row Cursor | Summary statistics |  | 6.4 |  |  | 18.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Cursor \| 42.4 \| 32.6 \| 18.1 \| 6.9 \| 39.5” |  |

*Why EST_E_T3_Cursor_BotOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Copilot_BotOnly — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Bot only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Copilot_BotOnly_Main | main | Table 9, col Bot only, row GitHub Copilot | Summary statistics |  | 6.4 |  |  | 2.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “GitHub Copilot \| 44.0 \| 15.7 \| 2.9 \| 37.4 \| 53.1” |  |

*Why EST_E_T3_Copilot_BotOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_AllAgents_BotOnly — In AIDev agentic pull requests, All agents versus Human (baseline) on Bot only, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_AllAgents_BotOnly_Main | main | Table 9, col Bot only, row All agents | Summary statistics |  | 6.4 |  |  | 9.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “All agents \| 58.2 \| 21.8 \| 9.1 \| 11.0 \| 32.8” |  |

*Why EST_E_T3_AllAgents_BotOnly_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Codex_HumanAndBot — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Human and bot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Codex_HumanAndBot_Main | main | Table 9, col Human and bot, row OpenAI Codex | Summary statistics |  | 3.6 |  |  | 5.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “OpenAI Codex \| 66.8 \| 12.8 \| 15.0 \| 5.4 \| 18.2” |  |

*Why EST_E_T3_Codex_HumanAndBot_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Claude_HumanAndBot — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Human and bot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Claude_HumanAndBot_Main | main | Table 9, col Human and bot, row Claude Code | Summary statistics |  | 3.6 |  |  | 9.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Claude Code \| 53.5 \| 23.8 \| 12.9 \| 9.9 \| 33.7” |  |

*Why EST_E_T3_Claude_HumanAndBot_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Devin_HumanAndBot — In AIDev agentic pull requests, Devin versus Human (baseline) on Human and bot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Devin_HumanAndBot_Main | main | Table 9, col Human and bot, row Devin | Summary statistics |  | 3.6 |  |  | 2.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Devin \| 58.3 \| 33.2 \| 6.1 \| 2.5 \| 35.7” |  |

*Why EST_E_T3_Devin_HumanAndBot_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Cursor_HumanAndBot — In AIDev agentic pull requests, Cursor versus Human (baseline) on Human and bot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Cursor_HumanAndBot_Main | main | Table 9, col Human and bot, row Cursor | Summary statistics |  | 3.6 |  |  | 6.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “Cursor \| 42.4 \| 32.6 \| 18.1 \| 6.9 \| 39.5” |  |

*Why EST_E_T3_Cursor_HumanAndBot_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Copilot_HumanAndBot — In AIDev agentic pull requests, GitHub Copilot versus Human (baseline) on Human and bot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Copilot_HumanAndBot_Main | main | Table 9, col Human and bot, row GitHub Copilot | Summary statistics |  | 3.6 |  |  | 37.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “GitHub Copilot \| 44.0 \| 15.7 \| 2.9 \| 37.4 \| 53.1” |  |

*Why EST_E_T3_Copilot_HumanAndBot_Main is the main estimate:* Only estimate of this estimand.

### E_T3_AllAgents_HumanAndBot — In AIDev agentic pull requests, All agents versus Human (baseline) on Human and bot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_AllAgents_HumanAndBot_Main | main | Table 9, col Human and bot, row All agents | Summary statistics |  | 3.6 |  |  | 11.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 10 ✓ “All agents \| 58.2 \| 21.8 \| 9.1 \| 11.0 \| 32.8” |  |

*Why EST_E_T3_AllAgents_HumanAndBot_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Codex_Merged_100to500 — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Merged share, for repositories with 100 to 500 stars.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Codex_Merged_100to500_Main | main | text | Summary statistics |  |  |  |  | 87.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “Between repositories with 100 to 500 stars and those with 500 or more, the merged share fell for all five agents (Claude Code from 77% to 47%, Codex from 87% to 66%)” |  |

*Why EST_E_T3_Codex_Merged_100to500_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Claude_Merged_100to500 — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Merged share, for repositories with 100 to 500 stars.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Claude_Merged_100to500_Main | main | text | Summary statistics |  |  |  |  | 77.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “Between repositories with 100 to 500 stars and those with 500 or more, the merged share fell for all five agents (Claude Code from 77% to 47%, Codex from 87% to 66%)” |  |

*Why EST_E_T3_Claude_Merged_100to500_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Codex_Merged_500plus — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Merged share, for repositories with 500 or more stars.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E_T3_Codex_Merged_500plus_Main | main | text | Summary statistics |  |  |  |  | 66.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “Between repositories with 100 to 500 stars and those with 500 or more, the merged share fell for all five agents (Claude Code from 77% to 47%, Codex from 87% to 66%)” |  |

*Why EST_E_T3_Codex_Merged_500plus_Main is the main estimate:* Only estimate of this estimand.

### E_T3_Claude_Merged_500plus — In AIDev agentic pull requests, Claude Code versus Human (baseline) on Merged share, for repositories with 500 or more stars.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_Claude_Merged_500plus | main | text | Descriptive text statement |  |  |  |  | 47 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “Between repositories with 100 to 500 stars and those with 500 or more, the merged share fell for all five agents (Claude Code from 77% to 47%, Codex from 87% to 66%)” |  |

*Why Est_T3_Claude_Merged_500plus is the main estimate:* Only estimate of this subgroup's merged share.

### E_T3_Codex_Accept_100to500 — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Hours to accept, for repositories with 100 to 500 stars.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_Codex_Accept_100to500 | main | text | Descriptive text statement |  |  |  |  | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “and the Codex median time to accept rose from about 0.5 minutes to about 20 minutes.” |  |

*Why Est_T3_Codex_Accept_100to500 is the main estimate:* Only estimate of this subgroup's acceptance time.

### E_T3_Codex_Accept_500plus — In AIDev agentic pull requests, OpenAI Codex versus Human (baseline) on Hours to accept, for repositories with 500 or more stars.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_Codex_Accept_500plus | main | text | Descriptive text statement |  |  |  |  | 20 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “and the Codex median time to accept rose from about 0.5 minutes to about 20 minutes.” |  |

*Why Est_T3_Codex_Accept_500plus is the main estimate:* Only estimate of this subgroup's acceptance time.

### E_T1_METR_L1 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.5, Review size s = 1.0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L1 | main | Table 4, col METR (m = 1.19), row 0.5 \| 1.0 | Simulation (8 replications of 1,500 days) |  |  |  |  |  |  |  | +5.7% | 5.7 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Table 4. Simulated lead-time change versus the no-AI baseline (ungoverned)” |  |

*Why Est_T1_METR_L1 is the main estimate:* Main simulation result.

### E_T1_METR_L2 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.5, Review size s = 1.2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L2 | main | Table 4, col METR (m = 1.19), row 0.5 \| 1.2 | Simulation (8 replications of 1,500 days) |  |  |  |  |  |  |  | +7.8% | 7.8 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Table 4. Simulated lead-time change versus the no-AI baseline (ungoverned)” |  |

*Why Est_T1_METR_L2 is the main estimate:* Main simulation result.

### E_T1_METR_L3 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.6, Review size s = 1.0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L3 | main | Table 4, col METR (m = 1.19), row 0.6 \| 1.0 | Simulation (8 replications of 1,500 days) |  |  |  |  |  |  |  | +4.9% | 4.9 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Table 4. Simulated lead-time change versus the no-AI baseline (ungoverned)” |  |

*Why Est_T1_METR_L3 is the main estimate:* Main simulation result.

### E_T1_METR_L4 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.6, Review size s = 1.2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L4 | main | Table 4, col METR (m = 1.19), row 0.6 \| 1.2 | Simulation (8 replications of 1,500 days) |  |  |  |  |  |  |  | +8.9% | 8.9 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Table 4. Simulated lead-time change versus the no-AI baseline (ungoverned)” |  |

*Why Est_T1_METR_L4 is the main estimate:* Main simulation result.

### E_T1_METR_L5 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.7, Review size s = 1.0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L5 | main | Table 4, col METR (m = 1.19), row 0.7 \| 1.0 | Simulation (8 replications of 1,500 days) |  |  |  |  |  |  |  | +4.6% | 4.6 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Table 4. Simulated lead-time change versus the no-AI baseline (ungoverned)” |  |

*Why Est_T1_METR_L5 is the main estimate:* Main simulation result.

### E_T1_METR_L6 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L6_T4 | main | Table 4, col METR (m = 1.19), row 0.7 \| 1.2 | Simulation (8 replications of 1,500 days) |  |  |  |  |  |  |  | +12.1% | 12.1 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Table 4. Simulated lead-time change versus the no-AI baseline (ungoverned)” |  |
| Est_T1_METR_L6_T5 | robustness | Table 5, col Ungoverned, row 0.7 \| METR (m = 1.19) | Simulation with 16 replications per cell |  |  |  |  |  |  |  | +11.6% | 11.6 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_L6_T4 is the main estimate:* Main table for simulation results.

### E_T1_METR_L7 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.8, Review size s = 1.0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L7 | main | Table 4, col METR (m = 1.19), row 0.8 \| 1.0 | Simulation (8 replications of 1,500 days) |  |  |  |  |  |  |  | +2.2% | 2.2 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Table 4. Simulated lead-time change versus the no-AI baseline (ungoverned)” |  |

*Why Est_T1_METR_L7 is the main estimate:* Main simulation result.

### E_T1_METR_L8 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L8_T4 | main | Table 4, col METR (m = 1.19), row 0.8 \| 1.2 | Simulation (8 replications of 1,500 days) |  |  |  |  |  |  |  | +21.3% | 21.3 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Table 4. Simulated lead-time change versus the no-AI baseline (ungoverned)” |  |
| Est_T1_METR_L8_T5 | robustness | Table 5, col Ungoverned, row 0.8 \| METR (m = 1.19) | Simulation with 16 replications per cell |  |  |  |  |  |  |  | +21.3% | 21.3 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_L8_T4 is the main estimate:* Main table for simulation results.

### E_T1_METR_L9 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L9 | main | Table 5, col Pull gate (6), row 0.7 \| METR (m = 1.19) | Simulation with 16 replications per cell |  |  |  |  |  |  |  | +10.5% | 10.5 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_L9 is the main estimate:* Main result for governance option.

### E_T1_METR_L10 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L10 | main | Table 5, col +1 reviewer, row 0.7 \| METR (m = 1.19) | Simulation with 16 replications per cell |  |  |  |  |  |  |  | +3.4% | 3.4 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_L10 is the main estimate:* Main result for governance option.

### E_T1_METR_L11 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L11 | main | Table 5, col Pull gate (6), row 0.8 \| METR (m = 1.19) | Simulation with 16 replications per cell |  |  |  |  |  |  |  | +9.2% | 9.2 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_L11 is the main estimate:* Main result for governance option.

### E_T1_METR_L12 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Simulated lead-time change, for Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_L12 | main | Table 5, col +1 reviewer, row 0.8 \| METR (m = 1.19) | Simulation with 16 replications per cell |  |  |  |  |  |  |  | −1.4% | -1.4 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_L12 is the main estimate:* Main result for governance option.

### E_T1_METR_T1 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_T1 | main | Table 5, col Ungoverned, row 0.7 \| METR (m = 1.19) | Simulation with 16 replications per cell |  | 1.42 |  |  |  |  |  | −8% | -8 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_T1 is the main estimate:* Main simulation throughput result.

### E_T1_METR_T2 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_T2 | main | Table 5, col Pull gate (6), row 0.7 \| METR (m = 1.19) | Simulation with 16 replications per cell |  | 1.42 |  |  |  |  |  | −10% | -10 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_T2 is the main estimate:* Main result for governance option.

### E_T1_METR_T3 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_T3 | main | Table 5, col +1 reviewer, row 0.7 \| METR (m = 1.19) | Simulation with 16 replications per cell |  | 1.42 |  |  |  |  |  | −7% | -7 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_T3 is the main estimate:* Main result for governance option.

### E_T1_METR_T4 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_T4 | main | Table 5, col Ungoverned, row 0.8 \| METR (m = 1.19) | Simulation with 16 replications per cell |  | 1.42 |  |  |  |  |  | −8% | -8 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_T4 is the main estimate:* Main simulation throughput result.

### E_T1_METR_T5 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_T5 | main | Table 5, col Pull gate (6), row 0.8 \| METR (m = 1.19) | Simulation with 16 replications per cell |  | 1.42 |  |  |  |  |  | −13% | -13 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_T5 is the main estimate:* Main result for governance option.

### E_T1_METR_T6 — In Simulation experiment, METR (m = 1.19) versus No-AI baseline (simulated) on Throughput change, for Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_METR_T6 | main | Table 5, col +1 reviewer, row 0.8 \| METR (m = 1.19) | Simulation with 16 replications per cell |  | 1.42 |  |  |  |  |  | −7% | -7 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “Table 5. Governance options at s = 1.2” |  |

*Why Est_T1_METR_T6 is the main estimate:* Main result for governance option.

### E_T4_METR_20 — In Analytical schedule model, METR (m = 1.19) versus No-AI baseline (analytical) on Net lead-time change, for p = 20%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_METR_20 | main | Table 2, col METR 2025 (m = 1.19), row 20% | Analytical schedule model (Part A) |  |  |  |  |  |  |  | +3.8% | 3.8 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Table 2. Net lead-time change by coding share and evidence source (Part A)” |  |

*Why Est_T4_METR_20 is the main estimate:* Main analytical schedule model.

### E_T4_METR_30 — In Analytical schedule model, METR (m = 1.19) versus No-AI baseline (analytical) on Net lead-time change, for p = 30%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_METR_30 | main | Table 2, col METR 2025 (m = 1.19), row 30% | Analytical schedule model (Part A) |  |  |  |  |  |  |  | +5.7% | 5.7 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Table 2. Net lead-time change by coding share and evidence source (Part A)” |  |

*Why Est_T4_METR_30 is the main estimate:* Main analytical schedule model.

### E_T4_METR_40 — In Analytical schedule model, METR (m = 1.19) versus No-AI baseline (analytical) on Net lead-time change, for p = 40%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_METR_40 | main | Table 2, col METR 2025 (m = 1.19), row 40% | Analytical schedule model (Part A) |  |  |  |  |  |  |  | +7.6% | 7.6 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Table 2. Net lead-time change by coding share and evidence source (Part A)” |  |

*Why Est_T4_METR_40 is the main estimate:* Main analytical schedule model.

### E_T4_Google_20 — In Analytical schedule model, Google (m = 0.79) versus No-AI baseline (analytical) on Net lead-time change, for p = 20%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Google_20 | main | Table 2, col Google 2024 (m = 0.79), row 20% | Analytical schedule model (Part A) |  |  |  |  |  |  |  | −4.2% | -4.2 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Table 2. Net lead-time change by coding share and evidence source (Part A)” |  |

*Why Est_T4_Google_20 is the main estimate:* Main analytical schedule model.

### E_T4_Google_30 — In Analytical schedule model, Google (m = 0.79) versus No-AI baseline (analytical) on Net lead-time change, for p = 30%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Google_30 | main | Table 2, col Google 2024 (m = 0.79), row 30% | Analytical schedule model (Part A) |  |  |  |  |  |  |  | −6.3% | -6.3 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Table 2. Net lead-time change by coding share and evidence source (Part A)” |  |

*Why Est_T4_Google_30 is the main estimate:* Main analytical schedule model.

### E_T4_Google_40 — In Analytical schedule model, Google (m = 0.79) versus No-AI baseline (analytical) on Net lead-time change, for p = 40%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Google_40 | main | Table 2, col Google 2024 (m = 0.79), row 40% | Analytical schedule model (Part A) |  |  |  |  |  |  |  | −8.4% | -8.4 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Table 2. Net lead-time change by coding share and evidence source (Part A)” |  |

*Why Est_T4_Google_40 is the main estimate:* Main analytical schedule model.

### E_T4_Peng_20 — In Analytical schedule model, Peng (m = 0.442) versus No-AI baseline (analytical) on Net lead-time change, for p = 20%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Peng_20 | main | Table 2, col Peng 2023 (m = 0.442), row 20% | Analytical schedule model (Part A) |  |  |  |  |  |  |  | −11.2% | -11.2 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Table 2. Net lead-time change by coding share and evidence source (Part A)” |  |

*Why Est_T4_Peng_20 is the main estimate:* Main analytical schedule model.

### E_T4_Peng_30 — In Analytical schedule model, Peng (m = 0.442) versus No-AI baseline (analytical) on Net lead-time change, for p = 30%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Peng_30 | main | Table 2, col Peng 2023 (m = 0.442), row 30% | Analytical schedule model (Part A) |  |  |  |  |  |  |  | −16.7% | -16.7 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Table 2. Net lead-time change by coding share and evidence source (Part A)” |  |

*Why Est_T4_Peng_30 is the main estimate:* Main analytical schedule model.

### E_T4_Peng_40 — In Analytical schedule model, Peng (m = 0.442) versus No-AI baseline (analytical) on Net lead-time change, for p = 40%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Peng_40 | main | Table 2, col Peng 2023 (m = 0.442), row 40% | Analytical schedule model (Part A) |  |  |  |  |  |  |  | −22.3% | -22.3 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Table 2. Net lead-time change by coding share and evidence source (Part A)” |  |

*Why Est_T4_Peng_40 is the main estimate:* Main analytical schedule model.

### E_T4_Vol25_WF — In Analytical schedule model, +25% volume versus No-AI baseline (analytical) on Relative wait factor, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Vol25_WF | main | Table 3, col Relative wait factor, row +25% | Analytical review-saturation model |  | 1.5 |  |  | 3.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Table 3. Review waiting time under rising change volume (baseline ρ = 0.60, single-server approximation)” |  |

*Why Est_T4_Vol25_WF is the main estimate:* Main analytical schedule model for review waiting time.

### E_T4_Vol25_WC — In Analytical schedule model, +25% volume versus No-AI baseline (analytical) on Wait vs baseline, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Vol25_WC | main | Table 3, col Wait vs baseline, row +25% | Analytical review-saturation model |  | 1.0 |  |  |  |  |  | 2.0× | 2.0 | ratio | multiplier |  |  |  |  |  |  | p. 4 ✓ “Table 3. Review waiting time under rising change volume (baseline ρ = 0.60, single-server approximation)” |  |

*Why Est_T4_Vol25_WC is the main estimate:* Main analytical schedule model for review waiting time.

### E_T4_Vol50_WF — In Analytical schedule model, +50% volume versus No-AI baseline (analytical) on Relative wait factor, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Vol50_WF | main | Table 3, col Relative wait factor, row +50% | Analytical review-saturation model |  | 1.5 |  |  | 9.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Table 3. Review waiting time under rising change volume (baseline ρ = 0.60, single-server approximation)” |  |

*Why Est_T4_Vol50_WF is the main estimate:* Main analytical schedule model for review waiting time.

### E_T4_Vol50_WC — In Analytical schedule model, +50% volume versus No-AI baseline (analytical) on Wait vs baseline, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T4_Vol50_WC | main | Table 3, col Wait vs baseline, row +50% | Analytical review-saturation model |  | 1.0 |  |  |  |  |  | 6.0× | 6.0 | ratio | multiplier |  |  |  |  |  |  | p. 4 ✓ “Table 3. Review waiting time under rising change volume (baseline ρ = 0.60, single-server approximation)” |  |

*Why Est_T4_Vol50_WC is the main estimate:* Main analytical schedule model for review waiting time.

### E_T4_Vol66_WF — In Analytical schedule model, +66% volume versus No-AI baseline (analytical) on Relative wait factor, for full sample.

*No estimate mapped.*

### E_T4_Vol66_WC — In Analytical schedule model, +66% volume versus No-AI baseline (analytical) on Wait vs baseline, for full sample.

*No estimate mapped.*

### Estimands without a number

- E_T4_Vol66_WF: Table prints 'unbounded' instead of a numeric value
- E_T4_Vol66_WC: Table prints 'queue grows without limit' instead of a numeric value

### Effect estimates in the exhibits that belong to no estimand

- text, page 10: Lead time ≤ 30 days only (+136%)

*Pass c was asked in 3 request(s) of 40, 40, 36 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 2 ✓) |
| research_design | "observational" (p. 10 ✓) |
| identification_strategy | "regression_adjustment" (p. 8 ✓) |
| experimental_design | "not_applicable" (p. 10 ✓) |
| unit_of_analysis | "other" [proposed: pull requests] (p. 8 ✓) |
| data_source | ["online_platform_data"] (p. 8 ✓) |
| period_start_year | 2024 (p. 8 ✓) |
| period_start_month | 6 |
| period_end_year | 2026 (p. 8 ✓) |
| period_end_month | 10 |
| sample_size | -1 (p. 2 ✓) |
| preregistered | "not_stated" (p. 12 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 10 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper combines an analytical model, a discrete-event simulation, and two observational analyses of repositories." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Simulation experiment" |
| task_label | null |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | "This is a discrete-event simulation, not an empirical task with human participants." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI baseline (simulated)" |
| is_baseline | true |
| control_type | "other" (p. 6 ✓) |
| sample_population | "Simulated developers and reviewers" (p. 5 ✓) |
| sample_population_type | "other" [proposed: simulated agents] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "not_applicable" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Baseline simulation without AI speed-up." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "METR (m = 1.19)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Simulated developers and reviewers" (p. 5 ✓) |
| sample_population_type | "other" [proposed: simulated agents] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "not_applicable" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Simulation with coding time scaled by 1.19." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "METR (m = 1.19)" (p. 6 ✓) |
| ai_role | "other" [proposed: simulation parameter] (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "No coding effect (m = 1.00)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Simulated developers and reviewers" (p. 5 ✓) |
| sample_population_type | "other" [proposed: simulated agents] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "not_applicable" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Simulation with coding time scaled by 1.00." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "No coding effect (m = 1.00)" (p. 6 ✓) |
| ai_role | "other" [proposed: simulation parameter] (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Google (m = 0.79)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Simulated developers and reviewers" (p. 5 ✓) |
| sample_population_type | "other" [proposed: simulated agents] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "not_applicable" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Simulation with coding time scaled by 0.79." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Google (m = 0.79)" (p. 6 ✓) |
| ai_role | "other" [proposed: simulation parameter] (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Peng (m = 0.442)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Simulated developers and reviewers" (p. 5 ✓) |
| sample_population_type | "other" [proposed: simulated agents] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "not_applicable" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Simulation with coding time scaled by 0.442." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Peng (m = 0.442)" (p. 6 ✓) |
| ai_role | "other" [proposed: simulation parameter] (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "13 open-source repositories" |
| task_label | "programming" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Observational analysis of mined PRs." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Other merges" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "other merges" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 8385 (p. 8 ✓) |
| arm_description | "Pull requests without AI attribution." (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "AI-attributed pull requests" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "AI-attributed merges" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | 191 (p. 8 ✓) |
| arm_description | "Pull requests marked with an AI attribution trailer or notice." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "Anthropic or Cursor co-author address, a Claude Code or Copilot agent notice, Aider and similar tools" (p. 8 ✓) |
| ai_role | "other" [proposed: mixed tools] (p. 8 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | null (p. 8 ✓) |
| ai_measure | "observed_usage" (p. 8 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "AIDev agentic pull requests" |
| task_label | "programming" (p. 10 ✓) |
| soc_major_group | "15" (p. 10 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Secondary analysis of published dataset." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human (baseline)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "human pull requests" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 6618 (p. 10 ✓) |
| arm_description | "Pull requests opened by humans." (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "OpenAI Codex" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "OpenAI Codex pull requests" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 20993 (p. 10 ✓) |
| arm_description | "Pull requests opened by OpenAI Codex agent." (p. 10 ✓) |
| arm_notes | null |
| ai_model | "OpenAI Codex" (p. 10 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 10 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | true (p. 10 ✓) |
| ai_measure | "observed_usage" (p. 10 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Cursor" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "Cursor pull requests" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 1347 (p. 10 ✓) |
| arm_description | "Pull requests opened by Cursor agent." (p. 10 ✓) |
| arm_notes | null |
| ai_model | "Cursor" (p. 10 ✗) |
| ai_role | "ai_acts_human_oversees" (p. 10 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | true (p. 10 ✓) |
| ai_measure | "observed_usage" (p. 10 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Claude Code" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "Claude Code pull requests" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 380 (p. 10 ✓) |
| arm_description | "Pull requests opened by Claude Code agent." (p. 10 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 10 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 10 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | true (p. 10 ✓) |
| ai_measure | "observed_usage" (p. 10 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Devin" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "Devin pull requests" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 4673 (p. 10 ✓) |
| arm_description | "Pull requests opened by Devin agent." (p. 10 ✓) |
| arm_notes | null |
| ai_model | "Devin" (p. 10 ✗) |
| ai_role | "ai_acts_human_oversees" (p. 10 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | true (p. 10 ✓) |
| ai_measure | "observed_usage" (p. 10 ✓) |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "GitHub Copilot" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "GitHub Copilot pull requests" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 3891 (p. 10 ✓) |
| arm_description | "Pull requests opened by GitHub Copilot agent." (p. 10 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 10 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 10 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | true (p. 10 ✓) |
| ai_measure | "observed_usage" (p. 10 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "All agents" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "All agentic pull requests" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "mixed" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | 33596 (p. 10 ✓) |
| arm_description | "Pull requests opened by any of the coding agents." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "All agents" (p. 11 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 10 ✓) |
| ai_use_required | "optional" (p. 10 ✓) |
| is_agentic | true (p. 10 ✓) |
| ai_measure | "observed_usage" (p. 10 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Analytical schedule model" |
| task_label | null |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | "This is a mathematical calculation model, not a human task." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "No-AI baseline (analytical)" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "Mathematical scenarios" (p. 4 ✓) |
| sample_population_type | "other" [proposed: mathematical scenarios] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "not_applicable" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Baseline analytical parameters without AI." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "METR (m = 1.19)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Mathematical scenarios" (p. 4 ✓) |
| sample_population_type | "other" [proposed: mathematical scenarios] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "not_applicable" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Analytical calculation using m = 1.19." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "METR (m = 1.19)" (p. 4 ✓) |
| ai_role | "other" [proposed: model parameter] (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 4 ✓) |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "Google (m = 0.79)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Mathematical scenarios" (p. 4 ✓) |
| sample_population_type | "other" [proposed: mathematical scenarios] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "not_applicable" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Analytical calculation using m = 0.79." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Google (m = 0.79)" (p. 4 ✓) |
| ai_role | "other" [proposed: model parameter] (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 4 ✓) |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "Peng (m = 0.442)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Mathematical scenarios" (p. 4 ✓) |
| sample_population_type | "other" [proposed: mathematical scenarios] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "not_applicable" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Analytical calculation using m = 0.442." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Peng (m = 0.442)" (p. 4 ✓) |
| ai_role | "other" [proposed: model parameter] (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 4 ✓) |

**Arm T15**

| field | value |
|---|---|
| arm_id | "T15" |
| arm_label | "+25% volume" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Mathematical scenarios" (p. 4 ✓) |
| sample_population_type | "other" [proposed: mathematical scenarios] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "not_applicable" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Analytical calculation with +25% change volume." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "+25% volume" (p. 4 ✓) |
| ai_role | "other" [proposed: model parameter] (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 4 ✓) |

**Arm T16**

| field | value |
|---|---|
| arm_id | "T16" |
| arm_label | "+50% volume" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Mathematical scenarios" (p. 4 ✓) |
| sample_population_type | "other" [proposed: mathematical scenarios] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "not_applicable" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Analytical calculation with +50% change volume." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "+50% volume" (p. 4 ✓) |
| ai_role | "other" [proposed: model parameter] (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 4 ✓) |

**Arm T17**

| field | value |
|---|---|
| arm_id | "T17" |
| arm_label | "+66% volume" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Mathematical scenarios" (p. 4 ✓) |
| sample_population_type | "other" [proposed: mathematical scenarios] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "not_applicable" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Analytical calculation with +66% change volume." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "+66% volume" (p. 4 ✓) |
| ai_role | "other" [proposed: model parameter] (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | "other" (p. 4 ✓) |

## The assembled record and its checks

4 task(s), 21 arm(s), 193 result row(s) (59 reference-arm rows, 165 marked main). Quotes found: 577/597.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.5, Review size s = 1.0 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col METR (m = 1.19), row 0.5 \| 1.0 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.5, Review size s = 1.0 |  | main | ✓ |  |  |  | +5.7% |  |  | Table 4, col METR (m = 1.19), row 0.5 \| 1.0 |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.5, Review size s = 1.2 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col METR (m = 1.19), row 0.5 \| 1.2 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.5, Review size s = 1.2 |  | main | ✓ |  |  |  | +7.8% |  |  | Table 4, col METR (m = 1.19), row 0.5 \| 1.2 |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.6, Review size s = 1.0 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col METR (m = 1.19), row 0.6 \| 1.0 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.6, Review size s = 1.0 |  | main | ✓ |  |  |  | +4.9% |  |  | Table 4, col METR (m = 1.19), row 0.6 \| 1.0 |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.6, Review size s = 1.2 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col METR (m = 1.19), row 0.6 \| 1.2 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.6, Review size s = 1.2 |  | main | ✓ |  |  |  | +8.9% |  |  | Table 4, col METR (m = 1.19), row 0.6 \| 1.2 |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.7, Review size s = 1.0 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col METR (m = 1.19), row 0.7 \| 1.0 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.7, Review size s = 1.0 |  | main | ✓ |  |  |  | +4.6% |  |  | Table 4, col METR (m = 1.19), row 0.7 \| 1.0 |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned |  | reference | ✓ |  |  |  |  |  |  | Table 4, col METR (m = 1.19), row 0.7 \| 1.2 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned |  | main | ✓ |  |  |  | +12.1% |  |  | Table 4, col METR (m = 1.19), row 0.7 \| 1.2 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned |  | robustness |  |  |  |  | +11.6% |  |  | Table 5, col Ungoverned, row 0.7 \| METR (m = 1.19) |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.8, Review size s = 1.0 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col METR (m = 1.19), row 0.8 \| 1.0 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.8, Review size s = 1.0 |  | main | ✓ |  |  |  | +2.2% |  |  | Table 4, col METR (m = 1.19), row 0.8 \| 1.0 |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned |  | reference | ✓ |  |  |  |  |  |  | Table 4, col METR (m = 1.19), row 0.8 \| 1.2 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned |  | main | ✓ |  |  |  | +21.3% |  |  | Table 4, col METR (m = 1.19), row 0.8 \| 1.2 |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned |  | robustness |  |  |  |  | +21.3% |  |  | Table 5, col Ungoverned, row 0.8 \| METR (m = 1.19) |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6) |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Pull gate (6), row 0.7 \| METR (m = 1.19) |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6) |  | main | ✓ |  |  |  | +10.5% |  |  | Table 5, col Pull gate (6), row 0.7 \| METR (m = 1.19) |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer |  | reference | ✓ |  |  |  |  |  |  | Table 5, col +1 reviewer, row 0.7 \| METR (m = 1.19) |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer |  | main | ✓ |  |  |  | +3.4% |  |  | Table 5, col +1 reviewer, row 0.7 \| METR (m = 1.19) |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6) |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Pull gate (6), row 0.8 \| METR (m = 1.19) |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6) |  | main | ✓ |  |  |  | +9.2% |  |  | Table 5, col Pull gate (6), row 0.8 \| METR (m = 1.19) |
| T1 | C |  | Simulated lead-time change | Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer |  | reference | ✓ |  |  |  |  |  |  | Table 5, col +1 reviewer, row 0.8 \| METR (m = 1.19) |
| T1 | T1 | C | Simulated lead-time change | Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer |  | main | ✓ |  |  |  | −1.4% |  |  | Table 5, col +1 reviewer, row 0.8 \| METR (m = 1.19) |
| T1 | C |  | Throughput change | Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned |  | reference | ✓ |  | 1.42 |  |  |  |  | Table 5, col Ungoverned, row 0.7 \| METR (m = 1.19) |
| T1 | T1 | C | Throughput change | Baseline ρ₀ = 0.7, Review size s = 1.2, ungoverned |  | main | ✓ |  |  |  | −8% |  |  | Table 5, col Ungoverned, row 0.7 \| METR (m = 1.19) |
| T1 | C |  | Throughput change | Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6) |  | reference | ✓ |  | 1.42 |  |  |  |  | Table 5, col Pull gate (6), row 0.7 \| METR (m = 1.19) |
| T1 | T1 | C | Throughput change | Baseline ρ₀ = 0.7, Review size s = 1.2, Pull gate (6) |  | main | ✓ |  |  |  | −10% |  |  | Table 5, col Pull gate (6), row 0.7 \| METR (m = 1.19) |
| T1 | C |  | Throughput change | Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer |  | reference | ✓ |  | 1.42 |  |  |  |  | Table 5, col +1 reviewer, row 0.7 \| METR (m = 1.19) |
| T1 | T1 | C | Throughput change | Baseline ρ₀ = 0.7, Review size s = 1.2, +1 reviewer |  | main | ✓ |  |  |  | −7% |  |  | Table 5, col +1 reviewer, row 0.7 \| METR (m = 1.19) |
| T1 | C |  | Throughput change | Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned |  | reference | ✓ |  | 1.42 |  |  |  |  | Table 5, col Ungoverned, row 0.8 \| METR (m = 1.19) |
| T1 | T1 | C | Throughput change | Baseline ρ₀ = 0.8, Review size s = 1.2, ungoverned |  | main | ✓ |  |  |  | −8% |  |  | Table 5, col Ungoverned, row 0.8 \| METR (m = 1.19) |
| T1 | C |  | Throughput change | Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6) |  | reference | ✓ |  | 1.42 |  |  |  |  | Table 5, col Pull gate (6), row 0.8 \| METR (m = 1.19) |
| T1 | T1 | C | Throughput change | Baseline ρ₀ = 0.8, Review size s = 1.2, Pull gate (6) |  | main | ✓ |  |  |  | −13% |  |  | Table 5, col Pull gate (6), row 0.8 \| METR (m = 1.19) |
| T1 | C |  | Throughput change | Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer |  | reference | ✓ |  | 1.42 |  |  |  |  | Table 5, col +1 reviewer, row 0.8 \| METR (m = 1.19) |
| T1 | T1 | C | Throughput change | Baseline ρ₀ = 0.8, Review size s = 1.2, +1 reviewer |  | main | ✓ |  |  |  | −7% |  |  | Table 5, col +1 reviewer, row 0.8 \| METR (m = 1.19) |
| T2 | C2 |  | Lead time | full sample |  | reference |  | 8385 | 22.3 |  |  |  |  | Table 6, col Lead, AI (h), row All |
| T2 | T5 | C2 | Lead time | full sample |  | supporting |  | 191 | 111.7 |  |  |  |  | Table 6, col Lead, AI (h), row All |
| T2 | T5 | C2 | Lead time | full sample |  | robustness |  |  |  |  | +203% |  | < 0.001 | Table 7, col Estimate, row Unadjusted, repository effects |
| T2 | T5 | C2 | Lead time | full sample |  | supporting |  |  |  |  | +88% |  | < 0.001 | Table 7, col Estimate, row Adjusted for size and commit count |
| T2 | T5 | C2 | Lead time | full sample |  | main | ✓ |  |  |  | +93% |  | < 0.001 | Table 7, col Estimate, row Adjusted, plus quarter effects (primary) |
| T2 | T5 | C2 | Lead time | full sample |  | robustness |  |  |  |  | n/a |  | < 0.002 | Table 7, col Estimate, row Randomization test, same model (within repo × quarter): 0 of 1,000 shuffles as extreme |
| T2 | T5 | C2 | Lead time | full sample |  | robustness |  |  |  |  | n/a |  | < 0.002 | Table 7, col Estimate, row Randomization test, within repository only (no quarter) |
| T2 | T5 | C2 | Lead time | full sample |  | robustness |  |  |  |  | +82% |  | < 0.001 | Table 7, col Estimate, row Leave out moby (lowest leave-one-out estimate) |
| T2 | T5 | C2 | Lead time | full sample |  | robustness |  |  |  |  | +99% |  | < 0.001 | Table 7, col Estimate, row Leave out rails (previously dominant) |
| T2 | T5 | C2 | Lead time | full sample |  | robustness |  |  |  |  | +98% |  | < 0.001 | Table 7, col Estimate, row Leave out prestashop |
| T2 | T5 | C2 | Lead time | full sample |  | robustness |  |  |  |  | +89% |  | < 0.001 | Table 7, col Estimate, row Leave out vscode |
| T2 | T5 | C2 | Lead time | full sample |  | robustness |  |  |  |  | +158% |  | < 0.001 | Table 7, col Estimate, row Coarsened exact matching (54 cells, 191 AI matched) |
| T2 | C2 |  | Size | full sample |  | reference |  | 8385 | 31 |  |  |  |  | Table 6, col Size, AI (lines), row All |
| T2 | T5 | C2 | Size | full sample |  | supporting |  | 191 | 71 |  |  |  |  | Table 6, col Size, AI (lines), row All |
| T2 | T5 | C2 | Size | full sample |  | main | ✓ |  |  |  | −7% |  | 0.55 | Table 7, col Estimate, row Change size (lines), adjusted, AI vs other |
| T2 | C2 |  | Lead time | rails/rails |  | reference |  | 656 | 12.7 |  |  |  |  | Table 6, col Lead, AI (h), row rails/rails |
| T2 | T5 | C2 | Lead time | rails/rails |  | supporting |  | 62 | 46.8 |  |  |  |  | Table 6, col Lead, AI (h), row rails/rails |
| T2 | T5 | C2 | Lead time | rails/rails |  | main | ✓ |  |  |  | +36% |  | 0.241 | Table 7, col Estimate, row rails/rails alone (62 AI) |
| T2 | C2 |  | Size | rails/rails |  | reference | ✓ | 656 | 17 |  |  |  |  | Table 6, col Size, AI (lines), row rails/rails |
| T2 | T5 | C2 | Size | rails/rails |  | main | ✓ | 62 | 28 |  |  |  |  | Table 6, col Size, AI (lines), row rails/rails |
| T2 | C2 |  | Lead time | PrestaShop/PrestaShop |  | reference |  | 1361 | 68.0 |  |  |  |  | Table 6, col Lead, AI (h), row PrestaShop/PrestaShop |
| T2 | T5 | C2 | Lead time | PrestaShop/PrestaShop |  | supporting |  | 59 | 337.1 |  |  |  |  | Table 6, col Lead, AI (h), row PrestaShop/PrestaShop |
| T2 | T5 | C2 | Lead time | PrestaShop/PrestaShop |  | main | ✓ |  |  |  | +42% |  | 0.112 | Table 7, col Estimate, row PrestaShop/PrestaShop alone (59 AI) |
| T2 | C2 |  | Size | PrestaShop/PrestaShop |  | reference | ✓ | 1361 | 56 |  |  |  |  | Table 6, col Size, AI (lines), row PrestaShop/PrestaShop |
| T2 | T5 | C2 | Size | PrestaShop/PrestaShop |  | main | ✓ | 59 | 138 |  |  |  |  | Table 6, col Size, AI (lines), row PrestaShop/PrestaShop |
| T2 | C2 |  | Lead time | moby/moby |  | reference |  | 1454 | 20.2 |  |  |  |  | Table 6, col Lead, AI (h), row moby/moby |
| T2 | T5 | C2 | Lead time | moby/moby |  | supporting |  | 29 | 90.6 |  |  |  |  | Table 6, col Lead, AI (h), row moby/moby |
| T2 | T5 | C2 | Lead time | moby/moby |  | main | ✓ |  |  |  | +158% |  | 0.003 | Table 7, col Estimate, row moby/moby alone (29 AI) |
| T2 | C2 |  | Size | moby/moby |  | reference | ✓ | 1454 | 41 |  |  |  |  | Table 6, col Size, AI (lines), row moby/moby |
| T2 | T5 | C2 | Size | moby/moby |  | main | ✓ | 29 | 229 |  |  |  |  | Table 6, col Size, AI (lines), row moby/moby |
| T2 | C2 |  | Lead time | microsoft/vscode |  | reference |  | 1022 | 1.9 |  |  |  |  | Table 6, col Lead, AI (h), row microsoft/vscode |
| T2 | T5 | C2 | Lead time | microsoft/vscode |  | supporting |  | 13 | 19.9 |  |  |  |  | Table 6, col Lead, AI (h), row microsoft/vscode |
| T2 | T5 | C2 | Lead time | microsoft/vscode |  | main | ✓ |  |  |  | +120% |  | 0.242 | Table 7, col Estimate, row microsoft/vscode alone (13 AI) |
| T2 | C2 |  | Size | microsoft/vscode |  | reference | ✓ | 1022 | 35 |  |  |  |  | Table 6, col Size, AI (lines), row microsoft/vscode |
| T2 | T5 | C2 | Size | microsoft/vscode |  | main | ✓ | 13 | 154 |  |  |  |  | Table 6, col Size, AI (lines), row microsoft/vscode |
| T2 | C2 |  | Lead time | symfony/symfony |  | reference |  | 593 | 18.9 |  |  |  |  | Table 6, col Lead, AI (h), row symfony/symfony |
| T2 | T5 | C2 | Lead time | symfony/symfony |  | supporting |  | 12 | 12.4 |  |  |  |  | Table 6, col Lead, AI (h), row symfony/symfony |
| T2 | T5 | C2 | Lead time | symfony/symfony |  | main | ✓ |  |  |  | +33% |  | 0.629 | Table 7, col Estimate, row symfony/symfony alone (12 AI) |
| T2 | C2 |  | Size | symfony/symfony |  | reference | ✓ | 593 | 42 |  |  |  |  | Table 6, col Size, AI (lines), row symfony/symfony |
| T2 | T5 | C2 | Size | symfony/symfony |  | main | ✓ | 12 | 28 |  |  |  |  | Table 6, col Size, AI (lines), row symfony/symfony |
| T2 | C2 |  | Lead time | opencv/opencv |  | reference |  | 682 | 22.4 |  |  |  |  | Table 6, col Lead, AI (h), row opencv/opencv |
| T2 | T5 | C2 | Lead time | opencv/opencv |  | supporting |  | 8 | 32.4 |  |  |  |  | Table 6, col Lead, AI (h), row opencv/opencv |
| T2 | T5 | C2 | Lead time | opencv/opencv |  | main | ✓ |  |  |  | +55% |  | 0.32 | Table 7, col Estimate, row opencv/opencv alone (8 AI) |
| T2 | C2 |  | Size | opencv/opencv |  | reference | ✓ | 682 | 15 |  |  |  |  | Table 6, col Size, AI (lines), row opencv/opencv |
| T2 | T5 | C2 | Size | opencv/opencv |  | main | ✓ | 8 | 19 |  |  |  |  | Table 6, col Size, AI (lines), row opencv/opencv |
| T2 | C2 |  | Lead time | containerd/containerd |  | reference | ✓ | 1449 | 37.9 |  |  |  |  | Table 6, col Lead, AI (h), row containerd/containerd |
| T2 | T5 | C2 | Lead time | containerd/containerd |  | main | ✓ | 5 | 132.7 |  |  |  |  | Table 6, col Lead, AI (h), row containerd/containerd |
| T2 | C2 |  | Size | containerd/containerd |  | reference | ✓ | 1449 | 26 |  |  |  |  | Table 6, col Size, AI (lines), row containerd/containerd |
| T2 | T5 | C2 | Size | containerd/containerd |  | main | ✓ | 5 | 175 |  |  |  |  | Table 6, col Size, AI (lines), row containerd/containerd |
| T2 | C2 |  | Lead time | doctrine/orm |  | reference | ✓ | 420 | 60.9 |  |  |  |  | Table 6, col Lead, AI (h), row doctrine/orm |
| T2 | T5 | C2 | Lead time | doctrine/orm |  | main | ✓ | 2 | 225.6 |  |  |  |  | Table 6, col Lead, AI (h), row doctrine/orm |
| T2 | C2 |  | Size | doctrine/orm |  | reference | ✓ | 420 | 54 |  |  |  |  | Table 6, col Size, AI (lines), row doctrine/orm |
| T2 | T5 | C2 | Size | doctrine/orm |  | main | ✓ | 2 | 77 |  |  |  |  | Table 6, col Size, AI (lines), row doctrine/orm |
| T2 | C2 |  | Lead time | laravel/framework |  | reference | ✓ | 9 | 0.1 |  |  |  |  | Table 6, col Lead, AI (h), row laravel/framework |
| T2 | T5 | C2 | Lead time | laravel/framework |  | main | ✓ | 1 | 906.0 |  |  |  |  | Table 6, col Lead, AI (h), row laravel/framework |
| T2 | C2 |  | Size | laravel/framework |  | reference | ✓ | 9 | 6 |  |  |  |  | Table 6, col Size, AI (lines), row laravel/framework |
| T2 | T5 | C2 | Size | laravel/framework |  | main | ✓ | 1 | 413 |  |  |  |  | Table 6, col Size, AI (lines), row laravel/framework |
| T2 | C2 |  | Lead time | six repositories |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Estimate, row Random-effects meta-analysis, six repositories |
| T2 | T5 | C2 | Lead time | six repositories |  | main | ✓ |  |  |  | +60% |  | < 0.001 | Table 7, col Estimate, row Random-effects meta-analysis, six repositories |
| T2 | T5 | C2 | Lead time | six repositories |  | robustness |  |  |  |  | +60% |  | 0.017 | Table 7, col Estimate, row same, t-interval with 5 degrees of freedom |
| T2 | C2 |  | Lead time | Lead time ≤ 90 days only |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Estimate, row Lead time ≤ 90 days only (sensitivity) |
| T2 | T5 | C2 | Lead time | Lead time ≤ 90 days only |  | main | ✓ |  |  |  | +135% |  | < 0.001 | Table 7, col Estimate, row Lead time ≤ 90 days only (sensitivity) |
| T3 | C3 |  | Hours to accept | full sample |  | reference | ✓ | 5081 | 3.89 |  |  |  |  | Table 8, col Median hours to accept, row OpenAI Codex |
| T3 | T6 | C3 | Hours to accept | full sample |  | main | ✓ | 18004 | 0.014 |  |  |  | < 0.05 | Table 8, col Median hours to accept, row OpenAI Codex |
| T3 | T7 | C3 | Hours to accept | full sample |  | main | ✓ | 1005 | 0.64 |  |  |  | < 0.05 | Table 8, col Median hours to accept, row Cursor |
| T3 | T8 | C3 | Hours to accept | full sample |  | main | ✓ | 271 | 1.47 |  |  |  | < 0.05 | Table 8, col Median hours to accept, row Claude Code |
| T3 | T9 | C3 | Hours to accept | full sample |  | main | ✓ | 2595 | 2.27 |  |  |  | < 0.05 | Table 8, col Median hours to accept, row Devin |
| T3 | T10 | C3 | Hours to accept | full sample |  | main | ✓ | 2139 | 17.65 |  |  |  | < 0.05 | Table 8, col Median hours to accept, row GitHub Copilot |
| T3 | C3 |  | Merged share | full sample |  | reference | ✓ |  | 76.8 |  |  |  |  | Table 8, col Merged share, row OpenAI Codex |
| T3 | T6 | C3 | Merged share | full sample |  | main | ✓ |  | 82.6 |  |  |  |  | Table 8, col Merged share, row OpenAI Codex |
| T3 | T7 | C3 | Merged share | full sample |  | main | ✓ |  | 65.2 |  |  |  |  | Table 8, col Merged share, row Cursor |
| T3 | T8 | C3 | Merged share | full sample |  | main | ✓ |  | 59.0 |  |  |  |  | Table 8, col Merged share, row Claude Code |
| T3 | T9 | C3 | Merged share | full sample |  | main | ✓ |  | 53.8 |  |  |  |  | Table 8, col Merged share, row Devin |
| T3 | T10 | C3 | Merged share | full sample |  | main | ✓ |  | 43.0 |  |  |  |  | Table 8, col Merged share, row GitHub Copilot |
| T3 | C3 |  | Hours to reject | full sample |  | reference | ✓ | 1068 | 27.55 |  |  |  |  | Table 8, col Median hours to reject, row OpenAI Codex |
| T3 | T6 | C3 | Hours to reject | full sample |  | main | ✓ | 2989 | 1.65 |  |  |  |  | Table 8, col Median hours to reject, row OpenAI Codex |
| T3 | T7 | C3 | Hours to reject | full sample |  | main | ✓ | 342 | 5.8 |  |  |  |  | Table 8, col Median hours to reject, row Cursor |
| T3 | T8 | C3 | Hours to reject | full sample |  | main | ✓ | 109 | 8.26 |  |  |  |  | Table 8, col Median hours to reject, row Claude Code |
| T3 | T9 | C3 | Hours to reject | full sample |  | main | ✓ | 2078 | 94.04 |  |  |  |  | Table 8, col Median hours to reject, row Devin |
| T3 | T10 | C3 | Hours to reject | full sample |  | main | ✓ | 1752 | 7.33 |  |  |  |  | Table 8, col Median hours to reject, row GitHub Copilot |
| T3 | C3 |  | Closed-unmerged share | full sample |  | reference | ✓ |  | 16.1 |  |  |  |  | Table 8, col Closed-unmerged share, row OpenAI Codex |
| T3 | T6 | C3 | Closed-unmerged share | full sample |  | main | ✓ |  | 13.7 |  |  |  |  | Table 8, col Closed-unmerged share, row OpenAI Codex |
| T3 | T7 | C3 | Closed-unmerged share | full sample |  | main | ✓ |  | 22.2 |  |  |  |  | Table 8, col Closed-unmerged share, row Cursor |
| T3 | T8 | C3 | Closed-unmerged share | full sample |  | main | ✓ |  | 23.8 |  |  |  |  | Table 8, col Closed-unmerged share, row Claude Code |
| T3 | T9 | C3 | Closed-unmerged share | full sample |  | main | ✓ |  | 43.0 |  |  |  |  | Table 8, col Closed-unmerged share, row Devin |
| T3 | T10 | C3 | Closed-unmerged share | full sample |  | main | ✓ |  | 35.2 |  |  |  |  | Table 8, col Closed-unmerged share, row GitHub Copilot |
| T3 | C3 |  | Accept time vs human | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accept time vs human (Cliff’s δ), row OpenAI Codex |
| T3 | T6 | C3 | Accept time vs human | full sample |  | main | ✓ |  |  |  | −0.72 large |  | < 0.05 | Table 8, col Accept time vs human (Cliff’s δ), row OpenAI Codex |
| T3 | T7 | C3 | Accept time vs human | full sample |  | main | ✓ |  |  |  | −0.28 small |  | < 0.05 | Table 8, col Accept time vs human (Cliff’s δ), row Cursor |
| T3 | T8 | C3 | Accept time vs human | full sample |  | main | ✓ |  |  |  | −0.13 negligible |  | < 0.05 | Table 8, col Accept time vs human (Cliff’s δ), row Claude Code |
| T3 | T9 | C3 | Accept time vs human | full sample |  | main | ✓ |  |  |  | −0.06 negligible |  | < 0.05 | Table 8, col Accept time vs human (Cliff’s δ), row Devin |
| T3 | T10 | C3 | Accept time vs human | full sample |  | main | ✓ |  |  |  | +0.25 small |  | < 0.05 | Table 8, col Accept time vs human (Cliff’s δ), row GitHub Copilot |
| T3 | C3 |  | No explicit review | full sample |  | reference | ✓ |  | 75.3 |  |  |  |  | Table 9, col No explicit review, row OpenAI Codex |
| T3 | T6 | C3 | No explicit review | full sample |  | main | ✓ |  | 66.8 |  |  |  |  | Table 9, col No explicit review, row OpenAI Codex |
| T3 | T8 | C3 | No explicit review | full sample |  | main | ✓ |  | 53.5 |  |  |  |  | Table 9, col No explicit review, row Claude Code |
| T3 | T9 | C3 | No explicit review | full sample |  | main | ✓ |  | 58.3 |  |  |  |  | Table 9, col No explicit review, row Devin |
| T3 | T7 | C3 | No explicit review | full sample |  | main | ✓ |  | 42.4 |  |  |  |  | Table 9, col No explicit review, row Cursor |
| T3 | T10 | C3 | No explicit review | full sample |  | main | ✓ |  | 44.0 |  |  |  |  | Table 9, col No explicit review, row GitHub Copilot |
| T3 | T11 | C3 | No explicit review | full sample |  | main | ✓ |  | 58.2 |  |  |  |  | Table 9, col No explicit review, row All agents |
| T3 | C3 |  | Any human review | full sample |  | reference | ✓ |  | 18.3 |  |  |  |  | Table 9, col Any human review, row OpenAI Codex |
| T3 | T6 | C3 | Any human review | full sample |  | main | ✓ |  | 18.2 |  |  |  |  | Table 9, col Any human review, row OpenAI Codex |
| T3 | T8 | C3 | Any human review | full sample |  | main | ✓ |  | 33.7 |  |  |  |  | Table 9, col Any human review, row Claude Code |
| T3 | T9 | C3 | Any human review | full sample |  | main | ✓ |  | 35.7 |  |  |  |  | Table 9, col Any human review, row Devin |
| T3 | T7 | C3 | Any human review | full sample |  | main | ✓ |  | 39.5 |  |  |  |  | Table 9, col Any human review, row Cursor |
| T3 | T10 | C3 | Any human review | full sample |  | main | ✓ |  | 53.1 |  |  |  |  | Table 9, col Any human review, row GitHub Copilot |
| T3 | T11 | C3 | Any human review | full sample |  | main | ✓ |  | 32.8 |  |  |  |  | Table 9, col Any human review, row All agents |
| T3 | C3 |  | Human only | full sample |  | reference | ✓ |  | 14.7 |  |  |  |  | Table 9, col Human only, row OpenAI Codex |
| T3 | T6 | C3 | Human only | full sample |  | main | ✓ |  | 12.8 |  |  |  |  | Table 9, col Human only, row OpenAI Codex |
| T3 | T8 | C3 | Human only | full sample |  | main | ✓ |  | 23.8 |  |  |  |  | Table 9, col Human only, row Claude Code |
| T3 | T9 | C3 | Human only | full sample |  | main | ✓ |  | 33.2 |  |  |  |  | Table 9, col Human only, row Devin |
| T3 | T7 | C3 | Human only | full sample |  | main | ✓ |  | 32.6 |  |  |  |  | Table 9, col Human only, row Cursor |
| T3 | T10 | C3 | Human only | full sample |  | main | ✓ |  | 15.7 |  |  |  |  | Table 9, col Human only, row GitHub Copilot |
| T3 | T11 | C3 | Human only | full sample |  | main | ✓ |  | 21.8 |  |  |  |  | Table 9, col Human only, row All agents |
| T3 | C3 |  | Bot only | full sample |  | reference | ✓ |  | 6.4 |  |  |  |  | Table 9, col Bot only, row OpenAI Codex |
| T3 | T6 | C3 | Bot only | full sample |  | main | ✓ |  | 15.0 |  |  |  |  | Table 9, col Bot only, row OpenAI Codex |
| T3 | T8 | C3 | Bot only | full sample |  | main | ✓ |  | 12.9 |  |  |  |  | Table 9, col Bot only, row Claude Code |
| T3 | T9 | C3 | Bot only | full sample |  | main | ✓ |  | 6.1 |  |  |  |  | Table 9, col Bot only, row Devin |
| T3 | T7 | C3 | Bot only | full sample |  | main | ✓ |  | 18.1 |  |  |  |  | Table 9, col Bot only, row Cursor |
| T3 | T10 | C3 | Bot only | full sample |  | main | ✓ |  | 2.9 |  |  |  |  | Table 9, col Bot only, row GitHub Copilot |
| T3 | T11 | C3 | Bot only | full sample |  | main | ✓ |  | 9.1 |  |  |  |  | Table 9, col Bot only, row All agents |
| T3 | C3 |  | Human and bot | full sample |  | reference | ✓ |  | 3.6 |  |  |  |  | Table 9, col Human and bot, row OpenAI Codex |
| T3 | T6 | C3 | Human and bot | full sample |  | main | ✓ |  | 5.4 |  |  |  |  | Table 9, col Human and bot, row OpenAI Codex |
| T3 | T8 | C3 | Human and bot | full sample |  | main | ✓ |  | 9.9 |  |  |  |  | Table 9, col Human and bot, row Claude Code |
| T3 | T9 | C3 | Human and bot | full sample |  | main | ✓ |  | 2.5 |  |  |  |  | Table 9, col Human and bot, row Devin |
| T3 | T7 | C3 | Human and bot | full sample |  | main | ✓ |  | 6.9 |  |  |  |  | Table 9, col Human and bot, row Cursor |
| T3 | T10 | C3 | Human and bot | full sample |  | main | ✓ |  | 37.4 |  |  |  |  | Table 9, col Human and bot, row GitHub Copilot |
| T3 | T11 | C3 | Human and bot | full sample |  | main | ✓ |  | 11.0 |  |  |  |  | Table 9, col Human and bot, row All agents |
| T3 | C3 |  | Merged share | repositories with 100 to 500 stars |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C3 | Merged share | repositories with 100 to 500 stars |  | main | ✓ |  | 87.0 |  |  |  |  | text |
| T3 | T8 | C3 | Merged share | repositories with 100 to 500 stars |  | main | ✓ |  | 77.0 |  |  |  |  | text |
| T3 | C3 |  | Merged share | repositories with 500 or more stars |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C3 | Merged share | repositories with 500 or more stars |  | main | ✓ |  | 66.0 |  |  |  |  | text |
| T3 | T8 | C3 | Merged share | repositories with 500 or more stars |  | main | ✓ |  | 47 |  |  |  |  | text |
| T3 | C3 |  | Hours to accept | repositories with 100 to 500 stars |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C3 | Hours to accept | repositories with 100 to 500 stars |  | main | ✓ |  | 0.5 |  |  |  |  | text |
| T3 | C3 |  | Hours to accept | repositories with 500 or more stars |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T6 | C3 | Hours to accept | repositories with 500 or more stars |  | main | ✓ |  | 20 |  |  |  |  | text |
| T4 | C4 |  | Net lead-time change | p = 20% |  | reference | ✓ |  |  |  |  |  |  | Table 2, col METR 2025 (m = 1.19), row 20% |
| T4 | T12 | C4 | Net lead-time change | p = 20% |  | main | ✓ |  |  |  | +3.8% |  |  | Table 2, col METR 2025 (m = 1.19), row 20% |
| T4 | C4 |  | Net lead-time change | p = 30% |  | reference | ✓ |  |  |  |  |  |  | Table 2, col METR 2025 (m = 1.19), row 30% |
| T4 | T12 | C4 | Net lead-time change | p = 30% |  | main | ✓ |  |  |  | +5.7% |  |  | Table 2, col METR 2025 (m = 1.19), row 30% |
| T4 | C4 |  | Net lead-time change | p = 40% |  | reference | ✓ |  |  |  |  |  |  | Table 2, col METR 2025 (m = 1.19), row 40% |
| T4 | T12 | C4 | Net lead-time change | p = 40% |  | main | ✓ |  |  |  | +7.6% |  |  | Table 2, col METR 2025 (m = 1.19), row 40% |
| T4 | T13 | C4 | Net lead-time change | p = 20% |  | main | ✓ |  |  |  | −4.2% |  |  | Table 2, col Google 2024 (m = 0.79), row 20% |
| T4 | T13 | C4 | Net lead-time change | p = 30% |  | main | ✓ |  |  |  | −6.3% |  |  | Table 2, col Google 2024 (m = 0.79), row 30% |
| T4 | T13 | C4 | Net lead-time change | p = 40% |  | main | ✓ |  |  |  | −8.4% |  |  | Table 2, col Google 2024 (m = 0.79), row 40% |
| T4 | T14 | C4 | Net lead-time change | p = 20% |  | main | ✓ |  |  |  | −11.2% |  |  | Table 2, col Peng 2023 (m = 0.442), row 20% |
| T4 | T14 | C4 | Net lead-time change | p = 30% |  | main | ✓ |  |  |  | −16.7% |  |  | Table 2, col Peng 2023 (m = 0.442), row 30% |
| T4 | T14 | C4 | Net lead-time change | p = 40% |  | main | ✓ |  |  |  | −22.3% |  |  | Table 2, col Peng 2023 (m = 0.442), row 40% |
| T4 | C4 |  | Relative wait factor | full sample |  | reference | ✓ |  | 1.5 |  |  |  |  | Table 3, col Relative wait factor, row +25% |
| T4 | T15 | C4 | Relative wait factor | full sample |  | main | ✓ |  | 3.0 |  |  |  |  | Table 3, col Relative wait factor, row +25% |
| T4 | C4 |  | Wait vs baseline | full sample |  | reference | ✓ |  | 1.0 |  |  |  |  | Table 3, col Wait vs baseline, row +25% |
| T4 | T15 | C4 | Wait vs baseline | full sample |  | main | ✓ |  |  |  | 2.0× |  |  | Table 3, col Wait vs baseline, row +25% |
| T4 | T16 | C4 | Relative wait factor | full sample |  | main | ✓ |  | 9.0 |  |  |  |  | Table 3, col Relative wait factor, row +50% |
| T4 | T16 | C4 | Wait vs baseline | full sample |  | main | ✓ |  |  |  | 6.0× |  |  | Table 3, col Wait vs baseline, row +50% |

### Checks: 202 failing, 242 warnings

- **fail** `tasks[2].arms[2].ai_model` quote_not_found: quote not found in the PDF text (p. 10): "Cursor"
- **fail** `tasks[2].arms[4].ai_model` quote_not_found: quote not found in the PDF text (p. 10): "Devin"
- **fail** `tasks[1].results[0].stats` quote_not_found: quote not found in the PDF text (p. 8): "All"
- **fail** `tasks[1].results[1].stats` quote_not_found: quote not found in the PDF text (p. 8): "All"
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 8): "All"
- **fail** `tasks[1].results[12].stats` quote_not_found: quote not found in the PDF text (p. 8): "All"
- **fail** `tasks[1].results[13].stats` quote_not_found: quote not found in the PDF text (p. 8): "All"
- **fail** `tasks[1].results[13].effect` quote_not_found: quote not found in the PDF text (p. 8): "All"
- **fail** `tasks[2].results[2].stats` quote_not_found: quote not found in the PDF text (p. 10): "Cursor"
- **fail** `tasks[2].results[2].effect` quote_not_found: quote not found in the PDF text (p. 10): "Cursor"
- **fail** `tasks[2].results[4].stats` quote_not_found: quote not found in the PDF text (p. 10): "Devin"
- **fail** `tasks[2].results[4].effect` quote_not_found: quote not found in the PDF text (p. 10): "Devin"
- **fail** `tasks[2].results[8].stats` quote_not_found: quote not found in the PDF text (p. 10): "Cursor"
- **fail** `tasks[2].results[8].effect` quote_not_found: quote not found in the PDF text (p. 10): "Cursor"
- **fail** `tasks[2].results[10].stats` quote_not_found: quote not found in the PDF text (p. 10): "Devin"
- **fail** `tasks[2].results[10].effect` quote_not_found: quote not found in the PDF text (p. 10): "Devin"
- **fail** `tasks[2].results[14].stats` quote_not_found: quote not found in the PDF text (p. 10): "Cursor"
- **fail** `tasks[2].results[14].effect` quote_not_found: quote not found in the PDF text (p. 10): "Cursor"
- **fail** `tasks[2].results[20].stats` quote_not_found: quote not found in the PDF text (p. 10): "Cursor"
- **fail** `tasks[2].results[20].effect` quote_not_found: quote not found in the PDF text (p. 10): "Cursor"
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[2].arms[1].n_arm` number_not_in_quote: n_arm = 20993 does not appear in its quote
- **fail** `tasks[2].arms[2].n_arm` number_not_in_quote: n_arm = 1347 does not appear in its quote
- **fail** `tasks[2].arms[3].n_arm` number_not_in_quote: n_arm = 380 does not appear in its quote
- **fail** `tasks[2].arms[4].n_arm` number_not_in_quote: n_arm = 4673 does not appear in its quote
- **fail** `tasks[2].arms[5].n_arm` number_not_in_quote: n_arm = 3891 does not appear in its quote
- **fail** `tasks[0].results[1].effect:effect_value` number_not_in_quote: effect_value = 5.7 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = 7.8 does not appear in its quote
- **fail** `tasks[0].results[5].effect:effect_value` number_not_in_quote: effect_value = 4.9 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = 8.9 does not appear in its quote
- **fail** `tasks[0].results[9].effect:effect_value` number_not_in_quote: effect_value = 4.6 does not appear in its quote
- **fail** `tasks[0].results[11].effect:effect_value` number_not_in_quote: effect_value = 12.1 does not appear in its quote
- **fail** `tasks[0].results[12].effect:effect_value` number_not_in_quote: effect_value = 11.6 does not appear in its quote
- **fail** `tasks[0].results[14].effect:effect_value` number_not_in_quote: effect_value = 2.2 does not appear in its quote
- **fail** `tasks[0].results[16].effect:effect_value` number_not_in_quote: effect_value = 21.3 does not appear in its quote
- **fail** `tasks[0].results[17].effect:effect_value` number_not_in_quote: effect_value = 21.3 does not appear in its quote
- **fail** `tasks[0].results[19].effect:effect_value` number_not_in_quote: effect_value = 10.5 does not appear in its quote
- **fail** `tasks[0].results[21].effect:effect_value` number_not_in_quote: effect_value = 3.4 does not appear in its quote
- **fail** `tasks[0].results[23].effect:effect_value` number_not_in_quote: effect_value = 9.2 does not appear in its quote
- **fail** `tasks[0].results[25].effect:effect_value` number_not_in_quote: effect_value = -1.4 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = -8 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = -10 does not appear in its quote
- **fail** `tasks[0].results[31].effect:effect_value` number_not_in_quote: effect_value = -7 does not appear in its quote
- **fail** `tasks[0].results[33].effect:effect_value` number_not_in_quote: effect_value = -8 does not appear in its quote
- **fail** `tasks[0].results[35].effect:effect_value` number_not_in_quote: effect_value = -13 does not appear in its quote
- **fail** `tasks[0].results[37].effect:effect_value` number_not_in_quote: effect_value = -7 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 22.3 does not appear in its quote
- **fail** `tasks[1].results[1].stats:mean` number_not_in_quote: mean = 111.7 does not appear in its quote
- **fail** `tasks[1].results[12].stats:mean` number_not_in_quote: mean = 31 does not appear in its quote
- **fail** `tasks[1].results[13].stats:mean` number_not_in_quote: mean = 71 does not appear in its quote
- **fail** `tasks[1].results[15].stats:mean` number_not_in_quote: mean = 12.7 does not appear in its quote
- **fail** `tasks[1].results[16].stats:mean` number_not_in_quote: mean = 46.8 does not appear in its quote
- **fail** `tasks[1].results[17].effect:effect_value` number_not_in_quote: effect_value = 36 does not appear in its quote
- **fail** `tasks[1].results[18].stats:mean` number_not_in_quote: mean = 17 does not appear in its quote
- **fail** `tasks[1].results[19].stats:mean` number_not_in_quote: mean = 28 does not appear in its quote
- **fail** `tasks[1].results[20].stats:mean` number_not_in_quote: mean = 68.0 does not appear in its quote
- **fail** `tasks[1].results[21].stats:mean` number_not_in_quote: mean = 337.1 does not appear in its quote
- **fail** `tasks[1].results[22].effect:effect_value` number_not_in_quote: effect_value = 42 does not appear in its quote
- **fail** `tasks[1].results[23].stats:mean` number_not_in_quote: mean = 56 does not appear in its quote
- **fail** `tasks[1].results[24].stats:mean` number_not_in_quote: mean = 138 does not appear in its quote
- **fail** `tasks[1].results[25].stats:mean` number_not_in_quote: mean = 20.2 does not appear in its quote
- **fail** `tasks[1].results[26].stats:mean` number_not_in_quote: mean = 90.6 does not appear in its quote
- **fail** `tasks[1].results[27].effect:effect_value` number_not_in_quote: effect_value = 158 does not appear in its quote
- **fail** `tasks[1].results[28].stats:mean` number_not_in_quote: mean = 41 does not appear in its quote
- **fail** `tasks[1].results[29].stats:mean` number_not_in_quote: mean = 229 does not appear in its quote
- **fail** `tasks[1].results[30].stats:mean` number_not_in_quote: mean = 1.9 does not appear in its quote
- **fail** `tasks[1].results[31].stats:mean` number_not_in_quote: mean = 19.9 does not appear in its quote
- **fail** `tasks[1].results[32].effect:effect_value` number_not_in_quote: effect_value = 120 does not appear in its quote
- **fail** `tasks[1].results[33].stats:mean` number_not_in_quote: mean = 35 does not appear in its quote
- **fail** `tasks[1].results[34].stats:mean` number_not_in_quote: mean = 154 does not appear in its quote
- **fail** `tasks[1].results[35].stats:mean` number_not_in_quote: mean = 18.9 does not appear in its quote
- **fail** `tasks[1].results[36].stats:mean` number_not_in_quote: mean = 12.4 does not appear in its quote
- **fail** `tasks[1].results[37].effect:effect_value` number_not_in_quote: effect_value = 33 does not appear in its quote
- **fail** `tasks[1].results[38].stats:mean` number_not_in_quote: mean = 42 does not appear in its quote
- **fail** `tasks[1].results[39].stats:mean` number_not_in_quote: mean = 28 does not appear in its quote
- **fail** `tasks[1].results[40].stats:mean` number_not_in_quote: mean = 22.4 does not appear in its quote
- **fail** `tasks[1].results[41].stats:mean` number_not_in_quote: mean = 32.4 does not appear in its quote
- **fail** `tasks[1].results[42].effect:effect_value` number_not_in_quote: effect_value = 55 does not appear in its quote
- **fail** `tasks[1].results[43].stats:mean` number_not_in_quote: mean = 15 does not appear in its quote
- **fail** `tasks[1].results[44].stats:mean` number_not_in_quote: mean = 19 does not appear in its quote
- **fail** `tasks[1].results[45].stats:mean` number_not_in_quote: mean = 37.9 does not appear in its quote
- **fail** `tasks[1].results[46].stats:mean` number_not_in_quote: mean = 132.7 does not appear in its quote
- **fail** `tasks[1].results[47].stats:mean` number_not_in_quote: mean = 26 does not appear in its quote
- **fail** `tasks[1].results[48].stats:mean` number_not_in_quote: mean = 175 does not appear in its quote
- **fail** `tasks[1].results[49].stats:mean` number_not_in_quote: mean = 60.9 does not appear in its quote
- **fail** `tasks[1].results[50].stats:mean` number_not_in_quote: mean = 225.6 does not appear in its quote
- **fail** `tasks[1].results[51].stats:mean` number_not_in_quote: mean = 54 does not appear in its quote
- **fail** `tasks[1].results[52].stats:mean` number_not_in_quote: mean = 77 does not appear in its quote
- **fail** `tasks[1].results[53].stats:mean` number_not_in_quote: mean = 0.1 does not appear in its quote
- **fail** `tasks[1].results[54].stats:mean` number_not_in_quote: mean = 906.0 does not appear in its quote
- **fail** `tasks[1].results[55].stats:mean` number_not_in_quote: mean = 6 does not appear in its quote
- **fail** `tasks[1].results[56].stats:mean` number_not_in_quote: mean = 413 does not appear in its quote
- **fail** `tasks[1].results[59].effect:effect_value` number_not_in_quote: effect_value = 60 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 3.89 does not appear in its quote
- **fail** `tasks[2].results[1].stats:mean` number_not_in_quote: mean = 0.014 does not appear in its quote
- **fail** `tasks[2].results[2].stats:mean` number_not_in_quote: mean = 0.64 does not appear in its quote
- **fail** `tasks[2].results[3].stats:mean` number_not_in_quote: mean = 1.47 does not appear in its quote
- **fail** `tasks[2].results[4].stats:mean` number_not_in_quote: mean = 2.27 does not appear in its quote
- **fail** `tasks[2].results[5].stats:mean` number_not_in_quote: mean = 17.65 does not appear in its quote
- **fail** `tasks[2].results[6].stats:mean` number_not_in_quote: mean = 76.8 does not appear in its quote
- **fail** `tasks[2].results[7].stats:mean` number_not_in_quote: mean = 82.6 does not appear in its quote
- **fail** `tasks[2].results[8].stats:mean` number_not_in_quote: mean = 65.2 does not appear in its quote
- **fail** `tasks[2].results[9].stats:mean` number_not_in_quote: mean = 59.0 does not appear in its quote
- **fail** `tasks[2].results[10].stats:mean` number_not_in_quote: mean = 53.8 does not appear in its quote
- **fail** `tasks[2].results[12].stats:mean` number_not_in_quote: mean = 27.55 does not appear in its quote
- **fail** `tasks[2].results[13].stats:mean` number_not_in_quote: mean = 1.65 does not appear in its quote
- **fail** `tasks[2].results[14].stats:mean` number_not_in_quote: mean = 5.8 does not appear in its quote
- **fail** `tasks[2].results[15].stats:mean` number_not_in_quote: mean = 8.26 does not appear in its quote
- **fail** `tasks[2].results[16].stats:mean` number_not_in_quote: mean = 94.04 does not appear in its quote
- **fail** `tasks[2].results[17].stats:mean` number_not_in_quote: mean = 7.33 does not appear in its quote
- **fail** `tasks[2].results[18].stats:mean` number_not_in_quote: mean = 16.1 does not appear in its quote
- **fail** `tasks[2].results[19].stats:mean` number_not_in_quote: mean = 13.7 does not appear in its quote
- **fail** `tasks[2].results[20].stats:mean` number_not_in_quote: mean = 22.2 does not appear in its quote
- **fail** `tasks[2].results[21].stats:mean` number_not_in_quote: mean = 23.8 does not appear in its quote
- **fail** `tasks[2].results[30].stats:mean` number_not_in_quote: mean = 75.3 does not appear in its quote
- **fail** `tasks[2].results[37].stats:mean` number_not_in_quote: mean = 18.3 does not appear in its quote
- **fail** `tasks[2].results[44].stats:mean` number_not_in_quote: mean = 14.7 does not appear in its quote
- **fail** `tasks[2].results[51].stats:mean` number_not_in_quote: mean = 6.4 does not appear in its quote
- **fail** `tasks[2].results[58].stats:mean` number_not_in_quote: mean = 3.6 does not appear in its quote
- **fail** `tasks[3].results[1].effect:effect_value` number_not_in_quote: effect_value = 3.8 does not appear in its quote
- **fail** `tasks[3].results[3].effect:effect_value` number_not_in_quote: effect_value = 5.7 does not appear in its quote
- **fail** `tasks[3].results[5].effect:effect_value` number_not_in_quote: effect_value = 7.6 does not appear in its quote
- **fail** `tasks[3].results[6].effect:effect_value` number_not_in_quote: effect_value = -4.2 does not appear in its quote
- **fail** `tasks[3].results[7].effect:effect_value` number_not_in_quote: effect_value = -6.3 does not appear in its quote
- **fail** `tasks[3].results[8].effect:effect_value` number_not_in_quote: effect_value = -8.4 does not appear in its quote
- **fail** `tasks[3].results[9].effect:effect_value` number_not_in_quote: effect_value = -11.2 does not appear in its quote
- **fail** `tasks[3].results[10].effect:effect_value` number_not_in_quote: effect_value = -16.7 does not appear in its quote
- **fail** `tasks[3].results[11].effect:effect_value` number_not_in_quote: effect_value = -22.3 does not appear in its quote
- **fail** `tasks[3].results[15].effect:effect_value` number_not_in_quote: effect_value = 2.0 does not appear in its quote
- **fail** `tasks[3].results[16].stats:mean` number_not_in_quote: mean = 9.0 does not appear in its quote
- **fail** `tasks[3].results[17].effect:effect_value` number_not_in_quote: effect_value = 6.0 does not appear in its quote
- **fail** `tasks[0].arms[0].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[0].arms[1].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[0].arms[1].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `tasks[0].arms[2].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[0].arms[2].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `tasks[0].arms[3].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[0].arms[3].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `tasks[0].arms[4].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[0].arms[4].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `tasks[2].results[30].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[31].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[32].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[33].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[34].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[35].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[36].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[37].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[38].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[39].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[40].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[41].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[42].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[43].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[44].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[45].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[46].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[47].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[48].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[49].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[50].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[51].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[52].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[53].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[54].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[55].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[56].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[57].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[58].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[59].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[60].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[61].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[62].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[63].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[2].results[64].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[3].arms[0].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[3].arms[1].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[3].arms[1].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `tasks[3].arms[2].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[3].arms[2].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `tasks[3].arms[3].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[3].arms[3].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `tasks[3].arms[4].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[3].arms[4].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `tasks[3].arms[5].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[3].arms[5].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `tasks[3].arms[6].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[3].arms[6].ai_measure` not_in_options: 'other' is not a category of ai_measure
- **fail** `estimates[Est_T1_METR_L2]` source_cell_mismatch: effect 7.8 is not printed in the cited cell “+5.7%” (Table 4, row “0.5”, column “METR (m = 1.19)”)
- **fail** `estimates[Est_T1_METR_L4]` source_cell_mismatch: effect 8.9 is not printed in the cited cell “+4.9%” (Table 4, row “0.6”, column “METR (m = 1.19)”)
- **fail** `estimates[Est_T1_METR_L6_T4]` source_cell_mismatch: effect 12.1 is not printed in the cited cell “+4.6%” (Table 4, row “0.7”, column “METR (m = 1.19)”)
- **fail** `estimates[Est_T1_METR_L8_T4]` source_cell_mismatch: effect 21.3 is not printed in the cited cell “+2.2%” (Table 4, row “0.8”, column “METR (m = 1.19)”)
- **fail** `estimates[Est_T1_METR_L1]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 0, column 2): Est_T1_METR_L1, Est_T1_METR_L2
- **fail** `estimates[Est_T1_METR_L3]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 2, column 2): Est_T1_METR_L3, Est_T1_METR_L4
- **fail** `estimates[Est_T1_METR_L5]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 4, column 2): Est_T1_METR_L5, Est_T1_METR_L6_T4
- **fail** `estimates[Est_T1_METR_L6_T5]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 0, column 2): Est_T1_METR_L6_T5, Est_T1_METR_T1
- **fail** `estimates[Est_T1_METR_L7]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 6, column 2): Est_T1_METR_L7, Est_T1_METR_L8_T4
- **fail** `estimates[Est_T1_METR_L8_T5]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 4, column 2): Est_T1_METR_L8_T5, Est_T1_METR_T4
- **fail** `estimates[Est_T1_METR_L9]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 0, column 3): Est_T1_METR_L9, Est_T1_METR_T2
- **fail** `estimates[Est_T1_METR_L10]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 0, column 4): Est_T1_METR_L10, Est_T1_METR_T3
- **fail** `estimates[Est_T1_METR_L11]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 4, column 3): Est_T1_METR_L11, Est_T1_METR_T5
- **fail** `estimates[Est_T1_METR_L12]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 4, column 4): Est_T1_METR_L12, Est_T1_METR_T6
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 8385 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 191 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].stats:n` number_on_page_not_in_quote: n = 8385 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].stats:n` number_on_page_not_in_quote: n = 191 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].stats:n` number_on_page_not_in_quote: n = 656 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].stats:n` number_on_page_not_in_quote: n = 62 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:ci_low` number_on_page_not_in_quote: ci_low = -19 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:ci_high` number_on_page_not_in_quote: ci_high = 126 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:p_value` number_on_page_not_in_quote: p_value = 0.241 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].stats:n` number_on_page_not_in_quote: n = 656 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].stats:n` number_on_page_not_in_quote: n = 62 is on the cited page but not in the quote
- **warn** `tasks[1].results[20].stats:n` number_on_page_not_in_quote: n = 1361 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].stats:n` number_on_page_not_in_quote: n = 59 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:ci_low` number_on_page_not_in_quote: ci_low = -8 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:ci_high` number_on_page_not_in_quote: ci_high = 120 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:p_value` number_on_page_not_in_quote: p_value = 0.112 is on the cited page but not in the quote
- **warn** `tasks[1].results[23].stats:n` number_on_page_not_in_quote: n = 1361 is on the cited page but not in the quote
- **warn** `tasks[1].results[24].stats:n` number_on_page_not_in_quote: n = 59 is on the cited page but not in the quote
- **warn** `tasks[1].results[25].stats:n` number_on_page_not_in_quote: n = 1454 is on the cited page but not in the quote
- **warn** `tasks[1].results[26].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:ci_low` number_on_page_not_in_quote: ci_low = 39 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:ci_high` number_on_page_not_in_quote: ci_high = 378 is on the cited page but not in the quote
- **warn** `tasks[1].results[27].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `tasks[1].results[28].stats:n` number_on_page_not_in_quote: n = 1454 is on the cited page but not in the quote
- **warn** `tasks[1].results[29].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[1].results[30].stats:n` number_on_page_not_in_quote: n = 1022 is on the cited page but not in the quote
- **warn** `tasks[1].results[31].stats:n` number_on_page_not_in_quote: n = 13 is on the cited page but not in the quote
- **warn** `tasks[1].results[32].effect:ci_low` number_on_page_not_in_quote: ci_low = -41 is on the cited page but not in the quote
- **warn** `tasks[1].results[32].effect:ci_high` number_on_page_not_in_quote: ci_high = 721 is on the cited page but not in the quote
- **warn** `tasks[1].results[32].effect:p_value` number_on_page_not_in_quote: p_value = 0.242 is on the cited page but not in the quote
- **warn** `tasks[1].results[33].stats:n` number_on_page_not_in_quote: n = 1022 is on the cited page but not in the quote
- **warn** `tasks[1].results[34].stats:n` number_on_page_not_in_quote: n = 13 is on the cited page but not in the quote
- **warn** `tasks[1].results[35].stats:n` number_on_page_not_in_quote: n = 593 is on the cited page but not in the quote
- **warn** `tasks[1].results[36].stats:n` number_on_page_not_in_quote: n = 12 is on the cited page but not in the quote
- **warn** `tasks[1].results[37].effect:ci_low` number_on_page_not_in_quote: ci_low = -58 is on the cited page but not in the quote
- **warn** `tasks[1].results[37].effect:ci_high` number_on_page_not_in_quote: ci_high = 327 is on the cited page but not in the quote
- **warn** `tasks[1].results[37].effect:p_value` number_on_page_not_in_quote: p_value = 0.629 is on the cited page but not in the quote
- **warn** `tasks[1].results[38].stats:n` number_on_page_not_in_quote: n = 593 is on the cited page but not in the quote
- **warn** `tasks[1].results[39].stats:n` number_on_page_not_in_quote: n = 12 is on the cited page but not in the quote
- **warn** `tasks[1].results[40].stats:n` number_on_page_not_in_quote: n = 682 is on the cited page but not in the quote
- **warn** `tasks[1].results[41].stats:n` number_on_page_not_in_quote: n = 8 is on the cited page but not in the quote
- **warn** `tasks[1].results[42].effect:ci_low` number_on_page_not_in_quote: ci_low = -35 is on the cited page but not in the quote
- **warn** `tasks[1].results[42].effect:ci_high` number_on_page_not_in_quote: ci_high = 268 is on the cited page but not in the quote
- **warn** `tasks[1].results[42].effect:p_value` number_on_page_not_in_quote: p_value = 0.32 is on the cited page but not in the quote
- **warn** `tasks[1].results[43].stats:n` number_on_page_not_in_quote: n = 682 is on the cited page but not in the quote
- **warn** `tasks[1].results[44].stats:n` number_on_page_not_in_quote: n = 8 is on the cited page but not in the quote
- **warn** `tasks[1].results[45].stats:n` number_on_page_not_in_quote: n = 1449 is on the cited page but not in the quote
- **warn** `tasks[1].results[46].stats:n` number_on_page_not_in_quote: n = 5 is on the cited page but not in the quote
- **warn** `tasks[1].results[47].stats:n` number_on_page_not_in_quote: n = 1449 is on the cited page but not in the quote
- **warn** `tasks[1].results[48].stats:n` number_on_page_not_in_quote: n = 5 is on the cited page but not in the quote
- **warn** `tasks[1].results[49].stats:n` number_on_page_not_in_quote: n = 420 is on the cited page but not in the quote
- **warn** `tasks[1].results[50].stats:n` number_on_page_not_in_quote: n = 2 is on the cited page but not in the quote
- **warn** `tasks[1].results[51].stats:n` number_on_page_not_in_quote: n = 420 is on the cited page but not in the quote
- **warn** `tasks[1].results[52].stats:n` number_on_page_not_in_quote: n = 2 is on the cited page but not in the quote
- **warn** `tasks[1].results[53].stats:n` number_on_page_not_in_quote: n = 9 is on the cited page but not in the quote
- **warn** `tasks[1].results[54].stats:n` number_on_page_not_in_quote: n = 1 is on the cited page but not in the quote
- **warn** `tasks[1].results[55].stats:n` number_on_page_not_in_quote: n = 9 is on the cited page but not in the quote
- **warn** `tasks[1].results[56].stats:n` number_on_page_not_in_quote: n = 1 is on the cited page but not in the quote
- **warn** `tasks[1].results[59].effect:ci_low` number_on_page_not_in_quote: ci_low = 13 is on the cited page but not in the quote
- **warn** `tasks[1].results[59].effect:ci_high` number_on_page_not_in_quote: ci_high = 126 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 21 of 21; outcomes 17 of 17
- estimands: 116 in both runs, 0 only here, 0 only in r2
- estimates: 134 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 14/16, arms 104/168
- design cells over 0 runs and the primary: 123 agree, 50 settled by a majority (uncertainty marker), 13 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'observational' by 2 of 3 readings; also other (1)
- `study.experimental_design`: 'across_person' by 2 of 3 readings; also not_applicable (1)
- `study.preregistered`: 'not_stated' by 2 of 3 readings; also no (1)
- `tasks[0].task_label`: None by 2 of 3 readings; also programming (1)
- `tasks[0].soc_major_group`: '15' by 2 of 3 readings; also None (1)
- `tasks[0].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[0].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[0].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also ai_alone (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also ai_alone (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[1].ai_measure`: 'other' by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].sample_population_type`: 'other' by 2 of 3 readings; also ai_alone (1)
- `tasks[0].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[2].ai_measure`: 'other' by 2 of 3 readings; also None (1)
- `tasks[0].arms[3].sample_population_type`: 'other' by 2 of 3 readings; also ai_alone (1)
- `tasks[0].arms[3].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[3].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[3].ai_measure`: 'other' by 2 of 3 readings; also None (1)
- `tasks[0].arms[4].sample_population_type`: 'other' by 2 of 3 readings; also ai_alone (1)
- `tasks[0].arms[4].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[4].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[0].arms[4].ai_measure`: 'other' by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
- `tasks[2].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[2].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also mixed (1)
- `tasks[2].arms[1].sample_population_type`: 3 readings, no majority: general_population (1), ai_alone (1), professionals_in_domain (1)
- `tasks[2].arms[1].sample_expertise`: 3 readings, no majority: mixed (1), not_applicable (1), expert (1)
- `tasks[2].arms[2].sample_population_type`: 3 readings, no majority: general_population (1), ai_alone (1), professionals_in_domain (1)
- `tasks[2].arms[2].sample_expertise`: 3 readings, no majority: mixed (1), not_applicable (1), expert (1)
- `tasks[2].arms[3].sample_population_type`: 3 readings, no majority: general_population (1), ai_alone (1), professionals_in_domain (1)
- `tasks[2].arms[3].sample_expertise`: 3 readings, no majority: mixed (1), not_applicable (1), expert (1)
- `tasks[2].arms[4].sample_population_type`: 3 readings, no majority: general_population (1), ai_alone (1), professionals_in_domain (1)
- `tasks[2].arms[4].sample_expertise`: 3 readings, no majority: mixed (1), not_applicable (1), expert (1)
- `tasks[2].arms[5].sample_population_type`: 3 readings, no majority: general_population (1), ai_alone (1), professionals_in_domain (1)
- `tasks[2].arms[5].sample_expertise`: 3 readings, no majority: mixed (1), not_applicable (1), expert (1)
- `tasks[2].arms[6].sample_population_type`: 3 readings, no majority: general_population (1), ai_alone (1), professionals_in_domain (1)
- `tasks[2].arms[6].sample_expertise`: 3 readings, no majority: mixed (1), not_applicable (1), expert (1)
- `tasks[3].task_label`: None by 2 of 3 readings; also other (1)
- `tasks[3].soc_major_group`: 3 readings, no majority: None (1), 15 (1), not_applicable (1)
- `tasks[3].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[3].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[3].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].arms[1].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[3].arms[1].ai_measure`: 'other' by 2 of 3 readings; also None (1)
- `tasks[3].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].arms[2].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[3].arms[2].ai_measure`: 'other' by 2 of 3 readings; also None (1)
- `tasks[3].arms[3].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].arms[3].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[3].arms[3].ai_measure`: 'other' by 2 of 3 readings; also None (1)
- `tasks[3].arms[4].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].arms[4].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[3].arms[4].ai_measure`: 'other' by 2 of 3 readings; also None (1)
- `tasks[3].arms[5].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].arms[5].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[3].arms[5].ai_measure`: 'other' by 2 of 3 readings; also None (1)
- `tasks[3].arms[6].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].arms[6].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[3].arms[6].ai_measure`: 'other' by 2 of 3 readings; also None (1)
