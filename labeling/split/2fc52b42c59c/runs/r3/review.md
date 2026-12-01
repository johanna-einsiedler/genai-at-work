# Split extraction, a trial — AI Writes Faster Than Humans Can Review: A Longitudinal Study of an Enterprise 2x Mandate (2fc52b42c59c)

Four passes run 2026-11-30 23:43 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 45,940 input and 10,667 output tokens, about $0.22. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Regular software engineering work | Developers' regular work observed over a period, authoring and reviewing pull requests in a corporate setting. | 802 developers and 196,212 PRs from January 2024 to April 2026 | p. 1 ✓ “we build a panel of 802 developers and 196,212 PRs from January 2024 to April 2026.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-adoption baseline | Months before a developer starts using AI tools | Developers in the panel | 564 | p. 14 ✓ “estimation sample (≥3 active months) 564” | p. 1 ✓ “comparing each developer’s monthly PR throughput after they start using AI tools with their own throughput before” |
| T1 | T1 |  |  | AI Adopted | Developer has started using AI coding tools (Cursor or Claude Code) | Developers in the panel | 451 | p. 14 ✓ “AI-tool adopters / never-adopters 451 / 113” | p. 4 ✓ “Adopted it equals one in months when developer i uses Cursor or Claude Code in the telemetry” |
| C2 | T1 | yes | no_ai_concurrent | Other PRs | Pull requests without the created-by-ai label | Pull requests (non-bot) |  |  | p. 9 ✓ “comparing AI-authored and other PRs within author and month, controlling for change size” |
| T2 | T1 |  |  | AI-authored PRs | Pull requests with the created-by-ai label | Pull requests (non-bot) |  |  | p. 4 ✓ “We use the company’s own created-by-ai PR label, an internal convention for PRs that the company attributes to AI” |
| C3 | T1 | yes | other | Lower accumulated AI use | Lower cumulative lines written by AI tools | Developers in the panel |  |  | p. 6 ✓ “how much throughput increases with accumulated AI use once the model-release jumps are held separate.” |
| T3 | T1 |  |  | Higher accumulated AI use | Higher cumulative lines written by AI tools | Developers in the panel |  |  | p. 6 ✓ “a developer’s total AI-written lines through the previous month” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | log(Monthly PRs) | log points | up | performance | output_count | productivity_time | worker | count of authored PRs per month (log transformed) | p. 4 ✓ “where y it is the number of PRs authored by developer i in month t” |
| o2 | log(1+Avg PR Size) | log points | neutral | performance | other | other | output | lines changed per PR (log transformed) | p. 7 ✓ “Median PR size nearly doubled from the baseline to April 2026 (35 to 61 lines)” |
| o3 | log(1+Avg Review Time) | log points | down | performance | duration | productivity_time | worker | average time for reviews (log transformed) | p. 7 ✓ “TABLE I: Developer-level difference-in-differences (Eq. 1). Outcome AI Adopted Post Mandate ... log(1+Avg Review Time)” |
| o4 | log(1+Avg Review Comments) | log points | neutral | performance | rating | productivity_quality | output | average comments per review (log transformed) | p. 7 ✓ “TABLE I: Developer-level difference-in-differences (Eq. 1). Outcome AI Adopted ... log(1+Avg Review Comments)” |
| o5 | Merge Rate | probability | up | performance | pass_rate | productivity_quality | output | share of PRs that merge | p. 6 ✓ “the merge rate drifts down only slightly (from 91% to 85%).” |
| o6 | Revert Rate | probability | down | performance | error_count | productivity_quality | output | share of PRs that are reverted | p. 9 ✓ “the share of a developer’s PRs that are reverts does not increase with adoption” |
| o7 | P(merged) | probability | up | performance | pass_rate | productivity_quality | output | whether a PR is merged | p. 9 ✓ “AI-authored PRs merge at the same rate as other PRs, even though they are larger” |
| o8 | P(is a revert) | probability | down | performance | error_count | productivity_quality | output | whether a PR is a revert | p. 9 ✓ “the share of PRs that are reverts declined slightly company-wide (Figure 8)” |
| o9 | log(1+Comments) | log points | neutral | performance | error_count | productivity_quality | output | number of comments on a PR (log transformed) | p. 9 ✓ “AI-authored PRs receive about 9% more human comments post-mandate.” |
| o10 | log(1+Review Lead) | log points | down | performance | duration | productivity_time | output | time from first human review to merge or close | p. 3 ✓ “review lead, from the first human review to merge or close.” |
| o11 | log(1+Total Cycle) | log points | down | performance | duration | productivity_time | output | time from first commit to merge or close | p. 3 ✓ “total cycle time, from first commit to merge or close” |
| o12 | Review Rounds (Poisson) | rounds | down | performance | error_count | productivity_quality | output | number of review rounds per PR | p. 9 ✓ “buggier PRs would go through more review rounds, and PRs merged with less scrutiny would draw less human review, yet review rounds are flat” |
| o13 | Human Review Coverage (LPM) | probability | neutral | behaviour |  | other | output | whether a PR receives any human review | p. 9 ✓ “AI-authored PRs are no less likely to receive a human review (Table IV).” |
| o14 | log(1+Coding Lead) | log points | down | performance | duration | productivity_time | output | time from first commit to PR opened | p. 14 ✓ “coding lead (first commit to PR opened)” |
| o15 | log(1+Pickup) | log points | down | performance | duration | productivity_time | output | time from opened to first human review | p. 14 ✓ “pickup (opened to first human review)” |
| o16 | Lines changed | lines | up | performance | output_count | productivity_time | worker | monthly count of lines changed per developer | p. 7 ✓ “Lines changed per developer-month also increased faster than PR counts” |
| o17 | Files changed | files | up | performance | output_count | productivity_time | worker | monthly count of files changed per developer | p. 7 ✓ “files and commits per PR stayed unchanged.” |
| o18 | Commits | commits | up | performance | output_count | productivity_time | worker | monthly count of commits per developer | p. 17 ✓ “Commits; Shape of a developer’s PRs; log(1+lines/PR); log(1+files/PR); log(1+commits/PR)” |
| o19 | log(1+lines/PR) | log points | neutral | performance | other | other | output | lines per PR | p. 17 ✓ “log(1+lines/PR); log(1+files/PR); log(1+commits/PR); Share≤10lines; Share≥500lines” |
| o20 | log(1+files/PR) | log points | neutral | performance | other | other | output | files per PR | p. 17 ✓ “log(1+files/PR); log(1+commits/PR); Share≤10lines; Share≥500lines” |
| o21 | log(1+commits/PR) | log points | neutral | performance | other | other | output | commits per PR | p. 17 ✓ “log(1+commits/PR); Share≤10lines; Share≥500lines” |
| o22 | Share ≤ 10 lines | share | neutral | performance | other | other | output | share of PRs with 10 lines or fewer | p. 7 ✓ “the share of PRs with 10 lines or fewer decreased by nine percentage points.” |
| o23 | Share ≥ 500 lines | share | neutral | performance | other | other | output | share of PRs with 500 lines or more | p. 17 ✓ “Share≤10lines; Share≥500lines” |
| o24 | Feature PRs | count | up | performance | output_count | productivity_time | worker | monthly count of feature PRs per developer | p. 7 ✓ “feature PRs per developer grow 2.1× and bug-fix PRs 2.6× at April 2026 usage” |
| o25 | Bug fix PRs | count | up | performance | output_count | productivity_time | worker | monthly count of bug fix PRs per developer | p. 7 ✓ “bug-fix PRs 2.6× at April 2026 usage, compared with 1.8× for all PRs” |
| o26 | Maintenance PRs | count | up | performance | output_count | productivity_time | worker | monthly count of maintenance PRs per developer | p. 7 ✓ “maintenance PRs (dependency updates, tests, documentation, and cleanup) grow at the overall rate.” |
| o27 | Revert PRs | count | down | performance | error_count | productivity_quality | worker | monthly count of revert PRs per developer | p. 9 ✓ “Revert PRs per developer do increase, but more slowly than all PRs” |
| o28 | Other PRs | count | up | performance | output_count | productivity_time | worker | monthly count of other PRs per developer | p. 17 ✓ “In total, 33% of PRs do not match any of the patterns and are labeled other.” |
| o29 | Active days / month | days | neutral | behaviour |  | other | worker | active days per month per developer based on timestamps | p. 7 ✓ “Developers gain about one active day per month (14.1 to 15.2), and off-hours activity rises” |
| o30 | Weekend days / month | days | neutral | behaviour |  | other | worker | weekend days per month per developer based on timestamps | p. 18 ✓ “Weekend activity increases slightly in absolute terms (0.3 to 0.6 active weekend days per month)” |
| o31 | Off-hours share | share | neutral | behaviour |  | other | worker | share of events more than five hours from developer's reference hour | p. 7 ✓ “off-hours activity rises from 7% to 11%.” |
| o32 | Daily span, hours | hours | neutral | behaviour |  | other | worker | daily span from first to last event | p. 18 ✓ “the daily span from first to last event lengthens by about 40 minutes.” |
| o33 | PRs / active day (offset) | count per day | up | performance | throughput | productivity_time | worker | PR counts with log(active days) as offset | p. 18 ✓ “PRs per active day as a Poisson model of PR counts with log(active days) as an offset” |
| o34 | Substantive reviews / month | count | neutral | behaviour |  | other | worker | monthly count of commented reviews per reviewer | p. 8 ✓ “We distinguish substantive reviews, which include a human-written comment” |
| o35 | Silent approvals / month | count | neutral | behaviour |  | other | worker | monthly count of approve-only reviews per reviewer | p. 8 ✓ “from silent approvals, which do not.” |
| o36 | Review activity | count | neutral | behaviour |  | other | worker | median reviews per reviewer per month | p. 8 ✗ “median reviews per reviewer per month, and within-developer event study.” |
| o37 | Follow-up fix PR within 7 days | probability | down | performance | error_count | productivity_quality | output | whether the same author opened a bug-fix PR in the same repository within 7 days | p. 18 ✓ “whether the same author opened a bug-fix PR in the same repository within 7 or 14 days” |
| o38 | Follow-up fix PR within 14 days | probability | down | performance | error_count | productivity_quality | output | whether the same author opened a bug-fix PR in the same repository within 14 days | p. 18 ✓ “AI-labeled PRs are followed by a fix 5.3 percentage points more often within 7 days” |
| o39 | Follow-up feature PR within 7 days | probability | up | performance | output_count | productivity_time | output | whether the same author opened a new-feature PR in the same repository within 7 days | p. 18 ✓ “use follow-up feature PRs as a placebo outcome that defect-driven rework should not affect.” |
| o40 | Follow-up feature PR within 14 days | probability | up | performance | output_count | productivity_time | output | whether the same author opened a new-feature PR in the same repository within 14 days | p. 18 ✓ “by a feature PR 4.8 points more often (base 58.0%).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1 | full sample |  | pre_vs_post |  | Table I, Table VII, Table VIII, Table IX, Table X, Figure 14 | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs) | p. 7 ✓ “TABLE I: Developer-level difference-in-differences (Eq. 1). Developer fixed” |
| e2 | T1 | T1 vs C | o2 | full sample |  | pre_vs_post |  | Table I | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+Avg PR Size) | p. 7 ✓ “log(1+Avg PR Size)” |
| e3 | T1 | T1 vs C | o3 | full sample |  | pre_vs_post |  | Table I | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+Avg Review Time) | p. 7 ✓ “log(1+Avg Review Time)” |
| e4 | T1 | T1 vs C | o4 | full sample |  | pre_vs_post |  | Table I | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+Avg Review Comments) | p. 7 ✓ “log(1+Avg Review Comments)” |
| e5 | T1 | T1 vs C | o5 | full sample |  | pre_vs_post |  | Table I | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Merge Rate | p. 7 ✓ “Merge Rate” |
| e6 | T1 | T1 vs C | o6 | full sample |  | pre_vs_post |  | Table I | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Revert Rate | p. 7 ✓ “Revert Rate” |
| e7 | T1 | T1 vs C | o1 | full sample | April 2026 usage | pre_vs_post |  | Table II, Table VIII, Table IX, Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), at April 2026 usage | p. 7 ✓ “Total (within-developer change)” |
| e8 | T1 | T1 vs C | o1 | IC |  | pre_vs_post |  | Table III | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for IC | p. 8 ✗ “IC” |
| e9 | T1 | T1 vs C | o1 | Senior |  | pre_vs_post |  | Table III | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Senior | p. 8 ✗ “Senior” |
| e10 | T1 | T1 vs C | o1 | Staff |  | pre_vs_post |  | Table III | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Staff | p. 8 ✗ “Staff” |
| e11 | T1 | T1 vs C | o1 | Principal |  | pre_vs_post |  | Table III | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Principal | p. 8 ✓ “Principal” |
| e12 | T1 | T1 vs C | o1 | Management |  | pre_vs_post |  | Table III | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Management | p. 8 ✓ “Management” |
| e13 | T1 | T1 vs C | o1 | Pre-2022 (legacy) |  | pre_vs_post |  | Table III | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Pre-2022 (legacy) | p. 8 ✓ “Pre-2022 (legacy)” |
| e14 | T1 | T1 vs C | o1 | 2022+ (newer) |  | pre_vs_post |  | Table III | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for 2022+ (newer) | p. 8 ✓ “2022+ (newer)” |
| e15 | T1 | T2 vs C2 | o7 | full sample |  | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on P(merged) | p. 9 ✓ “Quality (linear probability); P(merged)” |
| e16 | T1 | T2 vs C2 | o8 | full sample |  | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on P(is a revert) | p. 9 ✓ “P(is a revert)” |
| e17 | T1 | T2 vs C2 | o9 | full sample |  | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Comments) | p. 9 ✓ “log(1+Comments)” |
| e18 | T1 | T2 vs C2 | o10 | full sample |  | ai_vs_no_ai |  | Table IV, Table VI | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Review Lead) | p. 9 ✓ “log(1+Review Lead)” |
| e19 | T1 | T2 vs C2 | o11 | full sample |  | ai_vs_no_ai |  | Table IV, Table VI | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Total Cycle) | p. 9 ✓ “log(1+Total Cycle)” |
| e20 | T1 | T2 vs C2 | o12 | full sample |  | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on Review Rounds (Poisson) | p. 9 ✓ “Review Rounds (Poisson)” |
| e21 | T1 | T2 vs C2 | o13 | full sample |  | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on Human Review Coverage (LPM) | p. 9 ✓ “Human Review Coverage (LPM)” |
| e22 | T1 | T2 vs C2 | o7 | full sample | Post-mandate | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on P(merged), at Post-mandate | p. 9 ✓ “TABLE IV: Per-PR effects of thecreated-by-ailabel (Eq. 4). columns: Outcome \| Pooled \| Post-mandate rows: Quality (linear probability); P(merged)” |
| e23 | T1 | T2 vs C2 | o8 | full sample | Post-mandate | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on P(is a revert), at Post-mandate | p. 9 ✗ “P(is a revert) Post-mandate” |
| e24 | T1 | T2 vs C2 | o9 | full sample | Post-mandate | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Comments), at Post-mandate | p. 9 ✓ “human comments post-mandate” |
| e25 | T1 | T2 vs C2 | o10 | full sample | Post-mandate | ai_vs_no_ai |  | Table IV, Table VI, Figure 11 | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Review Lead), at Post-mandate | p. 9 ✓ “log(1+Review Lead) Post-mandate” |
| e26 | T1 | T2 vs C2 | o11 | full sample | Post-mandate | ai_vs_no_ai |  | Table IV, Table VI, Figure 11 | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Total Cycle), at Post-mandate | p. 9 ✓ “log(1+Total Cycle) Post-mandate” |
| e27 | T1 | T2 vs C2 | o12 | full sample | Post-mandate | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on Review Rounds (Poisson), at Post-mandate | p. 9 ✗ “Review Rounds (Poisson) Post-mandate” |
| e28 | T1 | T2 vs C2 | o13 | full sample | Post-mandate | ai_vs_no_ai |  | Table IV | In Regular software engineering work, AI-authored PRs versus Other PRs on Human Review Coverage (LPM), at Post-mandate | p. 9 ✗ “Human Review Coverage (LPM) Post-mandate” |
| e29 | T1 | T2 vs C2 | o14 | full sample |  | ai_vs_no_ai |  | Table VI | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Coding Lead) | p. 15 ✓ “log(1+Coding Lead)” |
| e30 | T1 | T2 vs C2 | o15 | full sample |  | ai_vs_no_ai |  | Table VI | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Pickup) | p. 15 ✓ “log(1+Pickup)” |
| e31 | T1 | T2 vs C2 | o14 | full sample | Post-mandate | ai_vs_no_ai |  | Table VI, Figure 11 | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Coding Lead), at Post-mandate | p. 15 ✓ “log(1+Coding Lead) Post-mandate” |
| e32 | T1 | T2 vs C2 | o15 | full sample | Post-mandate | ai_vs_no_ai |  | Table VI, Figure 11 | In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Pickup), at Post-mandate | p. 15 ✓ “log(1+Pickup) Post-mandate” |
| e35 | T1 | T1 vs C | o16 | full sample |  | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Lines changed | p. 17 ✓ “Lines changed” |
| e36 | T1 | T1 vs C | o17 | full sample |  | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Files changed | p. 17 ✓ “Files changed” |
| e37 | T1 | T1 vs C | o18 | full sample |  | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Commits | p. 17 ✗ “Commits” |
| e38 | T1 | T1 vs C | o19 | full sample |  | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+lines/PR) | p. 17 ✓ “log(1+lines/PR)” |
| e39 | T1 | T1 vs C | o20 | full sample |  | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+files/PR) | p. 17 ✓ “log(1+files/PR)” |
| e40 | T1 | T1 vs C | o21 | full sample |  | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+commits/PR) | p. 17 ✓ “log(1+commits/PR)” |
| e41 | T1 | T1 vs C | o22 | full sample |  | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Share ≤ 10 lines | p. 17 ✓ “Share≤10lines” |
| e42 | T1 | T1 vs C | o23 | full sample |  | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Share ≥ 500 lines | p. 17 ✓ “Share≥500lines” |
| e44 | T1 | T1 vs C | o16 | full sample | April 2026 usage | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Lines changed, at April 2026 usage | p. 7 ✓ “Lines changed per developer” |
| e45 | T1 | T1 vs C | o17 | full sample | April 2026 usage | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Files changed, at April 2026 usage | p. 17 ✓ “Files changed Apr 26 use” |
| e46 | T1 | T1 vs C | o18 | full sample | April 2026 usage | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Commits, at April 2026 usage | p. 17 ✓ “Commits Apr 26 use” |
| e47 | T1 | T1 vs C | o19 | full sample | April 2026 usage | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+lines/PR), at April 2026 usage | p. 17 ✓ “log(1+lines/PR) Apr 26 use” |
| e48 | T1 | T1 vs C | o20 | full sample | April 2026 usage | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+files/PR), at April 2026 usage | p. 17 ✓ “log(1+files/PR) Apr 26 use” |
| e49 | T1 | T1 vs C | o21 | full sample | April 2026 usage | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+commits/PR), at April 2026 usage | p. 17 ✓ “log(1+commits/PR) Apr 26 use” |
| e50 | T1 | T1 vs C | o22 | full sample | April 2026 usage | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Share ≤ 10 lines, at April 2026 usage | p. 17 ✓ “Share≤10lines Apr 26 use” |
| e51 | T1 | T1 vs C | o23 | full sample | April 2026 usage | pre_vs_post |  | Table VIII | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Share ≥ 500 lines, at April 2026 usage | p. 17 ✓ “Share≥500lines Apr 26 use” |
| e52 | T1 | T1 vs C | o24 | full sample |  | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Feature PRs | p. 17 ✗ “Feature” |
| e53 | T1 | T1 vs C | o25 | full sample |  | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Bug fix PRs | p. 17 ✗ “Bug fix” |
| e54 | T1 | T1 vs C | o26 | full sample |  | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Maintenance PRs | p. 17 ✓ “Maintenance” |
| e55 | T1 | T1 vs C | o27 | full sample |  | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Revert PRs | p. 17 ✗ “Revert” |
| e56 | T1 | T1 vs C | o28 | full sample |  | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Other PRs | p. 17 ✗ “Other” |
| e57 | T1 | T1 vs C | o24 | full sample | April 2026 usage | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Feature PRs, at April 2026 usage | p. 17 ✓ “Feature Apr 26 use” |
| e58 | T1 | T1 vs C | o25 | full sample | April 2026 usage | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Bug fix PRs, at April 2026 usage | p. 17 ✓ “Bug fix Apr 26 use” |
| e59 | T1 | T1 vs C | o26 | full sample | April 2026 usage | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Maintenance PRs, at April 2026 usage | p. 17 ✓ “Maintenance Apr 26 use” |
| e60 | T1 | T1 vs C | o27 | full sample | April 2026 usage | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Revert PRs, at April 2026 usage | p. 17 ✓ “Revert Apr 26 use” |
| e61 | T1 | T1 vs C | o28 | full sample | April 2026 usage | pre_vs_post |  | Table IX | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Other PRs, at April 2026 usage | p. 17 ✓ “Other Apr 26 use” |
| e62 | T1 | T1 vs C | o29 | full sample |  | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Active days / month | p. 18 ✓ “Active days / month” |
| e63 | T1 | T1 vs C | o30 | full sample |  | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Weekend days / month | p. 18 ✓ “Weekend days / month” |
| e64 | T1 | T1 vs C | o31 | full sample |  | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Off-hours share | p. 18 ✓ “Off-hours share” |
| e65 | T1 | T1 vs C | o32 | full sample |  | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Daily span, hours | p. 18 ✓ “Daily span, hours” |
| e66 | T1 | T1 vs C | o33 | full sample |  | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on PRs / active day (offset) | p. 18 ✓ “PRs / active day (offset)” |
| e67 | T1 | T1 vs C | o29 | full sample | April 2026 usage | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Active days / month, at April 2026 usage | p. 18 ✓ “Active days / month Apr 26 use” |
| e68 | T1 | T1 vs C | o30 | full sample | April 2026 usage | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Weekend days / month, at April 2026 usage | p. 18 ✓ “Weekend days / month 0.29” |
| e69 | T1 | T1 vs C | o31 | full sample | April 2026 usage | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Off-hours share, at April 2026 usage | p. 18 ✓ “Off-hours share Apr 26 use” |
| e70 | T1 | T1 vs C | o32 | full sample | April 2026 usage | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Daily span, hours, at April 2026 usage | p. 18 ✓ “Daily span, hours Apr 26 use” |
| e71 | T1 | T1 vs C | o33 | full sample | April 2026 usage | pre_vs_post |  | Table X | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on PRs / active day (offset), at April 2026 usage | p. 18 ✓ “PRs / active day (offset) Apr 26 use” |
| e72 | T1 | T3 vs C3 | o1 | full sample |  | dose |  | Table II, Table XI | In Regular software engineering work, Higher accumulated AI use versus Lower accumulated AI use on log(Monthly PRs) | p. 19 ✓ “Accumulated use (β)” |
| e73 | T1 | T1 vs C | o1 | Heavy |  | pre_vs_post |  | Figure 5 | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Heavy | p. 7 ✓ “heavy users (top usage quartile) pull sharply away from average and light users” |
| e74 | T1 | T1 vs C | o1 | Average |  | pre_vs_post |  | Figure 5 | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Average | p. 7 ✓ “average and light users after adoption” |
| e75 | T1 | T1 vs C | o1 | Light |  | pre_vs_post |  | Figure 5 | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Light | p. 7 ✓ “light users after adoption” |
| e76 | T1 | T1 vs C | o34 | full sample |  | pre_vs_post |  | Figure 7 | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Substantive reviews / month | p. 8 ✓ “substantive” |
| e78 | T1 | T1 vs C | o36 | full sample |  | pre_vs_post |  | Figure 7 | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Review activity | p. 8 ✓ “all reviews” |
| e80 | T1 | T1 vs C | o1 | full sample | 3 months post-adoption | pre_vs_post |  | Figure 14 | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), at 3 months post-adoption | p. 7 ✓ “the adoption effect rises from 1.51× at three months to 1.55× at six” |
| e81 | T1 | T1 vs C | o1 | full sample | 6 months post-adoption | pre_vs_post |  | Figure 14 | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), at 6 months post-adoption | p. 7 ✓ “to 1.55× at six and 1.99× at nine” |
| e82 | T1 | T1 vs C | o1 | full sample | 9 months post-adoption | pre_vs_post |  | Figure 14 | In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), at 9 months post-adoption | p. 7 ✓ “and 1.99× at nine (Suppl. Figure 14).” |
| e83 | T1 | T2 vs C2 | o37 | full sample |  | ai_vs_no_ai |  |  | In Regular software engineering work, AI-authored PRs versus Other PRs on Follow-up fix PR within 7 days | p. 18 ✓ “AI-labeled PRs are followed by a fix 5.3 percentage points more often within 7 days” |
| e84 | T1 | T2 vs C2 | o38 | full sample |  | ai_vs_no_ai |  |  | In Regular software engineering work, AI-authored PRs versus Other PRs on Follow-up fix PR within 14 days | p. 18 ✓ “whether the same author opened a bug-fix PR in the same repository within 7 or 14 days” |
| e85 | T1 | T2 vs C2 | o39 | full sample |  | ai_vs_no_ai |  |  | In Regular software engineering work, AI-authored PRs versus Other PRs on Follow-up feature PR within 7 days | p. 18 ✓ “use follow-up feature PRs as a placebo outcome that defect-driven rework should not affect.” |
| e86 | T1 | T2 vs C2 | o40 | full sample |  | ai_vs_no_ai |  |  | In Regular software engineering work, AI-authored PRs versus Other PRs on Follow-up feature PR within 14 days | p. 18 ✓ “by a feature PR 4.8 points more often (base 58.0%).” |

## b. The exhibits as printed

### Table I (p. 7) — TABLE I: Developer-level difference-in-differences (Eq. 1).

Cells found on the page: 15/15 (table_cells).

| Outcome | AI Adopted | Post Mandate |
|---|---|---|
| log(Monthly PRs) | +0.354 ∗∗∗ | +0.093∗ |
| log(1+Avg PR Size) | +0.317 ∗∗∗ | +0.286∗∗∗ |
| log(1+Avg Review Time) | +0.111 ∗ | −0.029 |
| log(1+Avg Review Comments) | +0.037 + | +0.340∗∗∗ |
| Merge Rate | +0.006 | −0.013 ∗ |
| Revert Rate | −0.004 + | +0.003 |

*Notes:* Developer fixed effects; standard errors clustered by developer. Log-point coefficients; approximate percentages viaexp( ˆβ)− 1. +p<0.10, ∗p<0.05, ∗∗p<0.01, ∗∗∗p<0.001.

### Table II (p. 7) — TABLE II: Decomposing the within-developer throughput gain (Eq. 3).

Cells found on the page: 8/8 (table_cells).

| Term | Coefficient | Contribution (log pts) |
|---|---|---|
| Adoption jump (β 1) | +0.143 ∗∗∗ | +0.14 |
| Accumulated use (β) | +0.041 ∗∗∗ | +0.45 |
| Residual mandate (θ) | −0.05 | −0.05 |
| Total (within-developer change) |  | +0.54 |

*Notes:* Coefficients onlog(Monthly PRs)with developer fixed effects, standard errors clustered by developer. The contribution column gives each term’s value at the April 2026 usage level; the total is the implied within-developer change.

### Table III (p. 8) — TABLE III: Heterogeneity in the AI adoption effect.

Cells found on the page: 23/23 (table_cells).

**Panel Seniority tier**

**Seniority tier**
| Group | n | AI Adopted | approx. % |
|---|---|---|---|
| IC | 163 | +0.235 ∗∗∗ | +27% |
| Senior | 110 | +0.352 ∗∗∗ | +42% |
| Staff | 55 | +0.330 ∗∗∗ | +39% |
| Principal | 16 | +0.323 + | +38% |
| Management | 42 | +0.619 ∗∗∗ | +86% |

**Panel Repository cohort**

**Repository cohort**
| Group | n | AI Adopted | approx. % |
|---|---|---|---|
| Pre-2022 (legacy) | 2,763 | +0.117 | +12% |
| 2022+ (newer) | 8,121 | +0.364 ∗∗∗ | +44% |

### Table IV (p. 9) — TABLE IV: Per-PR effects of thecreated-by-ailabel (Eq. 4).

Cells found on the page: 17/17 (table_cells).

| Outcome | Pooled | Post-mandate |
|---|---|---|
| Quality (linear probability) |  |  |
| P(merged) | +0.006 | +0.011 + |
| P(is a revert) | −0.059 ∗∗∗ | −0.067∗∗∗ |
| Review process |  |  |
| log(1+Comments) | +0.073 ∗∗∗ | +0.083∗∗∗ |
| log(1+Review Lead) | +0.140 ∗∗∗ | +0.181∗∗∗ |
| log(1+Total Cycle) | +0.154 ∗∗∗ | +0.202∗∗∗ |
| Review Rounds (Poisson) | −0.014 | −0.007 |
| Human Review Coverage (LPM) | −0.016 | −0.002 |

*Notes:* Author and month fixed effects, controlling for log size and files; author-clustered SEs. Quality and coverage rows are linear probabilities, review rounds Poisson, and review-time rows log-point coefficients (exp( ˆβ)−1for percentages). Significance levels as in Table I.

### Table V (p. 14) — TABLE V: Summary of our datasets (Jan 2024–Apr 2026).

Cells found on the page: 7/7 (table_cells).

| Quantity | Value |
|---|---|
| Developers (panel) | 802 |
| estimation sample (≥3 active months) | 564 |
| AI-tool adopters / never-adopters | 451 / 113 |
| Pull requests (non-bot) | 196,212 |
| AI-authored (created-by-ai) | 30.2% |
| Repositories (active) | 364 |

### Table VI (p. 15) — TABLE VI: Per-PR effect of AI authorship by cycle-time phase (Eq. 4);

Cells found on the page: 12/12 (table_cells).

| Phase | Pooled | Post-mandate |
|---|---|---|
| log(1+Coding Lead) | −0.042 ∗∗ | −0.028∗ |
| log(1+Pickup) | +0.112 ∗∗∗ | +0.139∗∗∗ |
| log(1+Review Lead) | +0.140 ∗∗∗ | +0.181∗∗∗ |
| log(1+Total Cycle) | +0.154 ∗∗∗ | +0.202∗∗∗ |

*Notes:* log-point coefficients, author and month fixed effects, size controls, author-clustered SEs. Significance as in Table I.

### Table VII (p. 17) — TABLE VII: Throughput robustness: AI-adoption coefficient onlog(Monthly PRs)across estimators.

Cells found on the page: 5/5 (table_cells).

|  | TWFE | +Mo. FE | Drop never | C&S | Borusyak |
|---|---|---|---|---|---|
| log(PRs) | +0.354 ∗∗∗ | +0.201∗∗∗ | +0.369∗∗∗ | +0.162 | +0.132 + |

*Notes:* TWFE is the baseline two-way fixed-effects model of Eq. 1; +Month FE replaces its Post t term with calendar-month fixed effects (which ab- sorb Post t); Drop never drops never-adopters; C&S is the Callaway–Sant’Anna average effect on adopters with not-yet- adopted controls; Borusyak is the imputation estimator with developer and month fixed effects. Significance as in Table I.

### Table VIII (p. 17) — TABLE VIII: Pull-request splitting: within-developer effects of AI adoption on monthly volume and PR shape.

Cells found on the page: 50/50 (table_cells).

| Outcome | Base | Apr 26 | Adopt. | +Mo. FE | Apr 26 use |
|---|---|---|---|---|---|
| Monthly volume per developer |  |  |  |  |  |
| PRs | 21.2 | 43.4 | +0.31 ∗∗∗ | +0.14∗∗∗ | +0.57 |
| Lines changed | 5,246 | 12,505 | +0.36 ∗∗∗ | +0.06 | +0.81 |
| Files changed | 120 | 244 | +0.29 ∗∗∗ | +0.10 | +0.58 |
| Commits | 79 | 150 | +0.32 ∗∗∗ | +0.13 | +0.41 |
| Shape of a developer’s PRs |  |  |  |  |  |
| log(1+lines/PR) | 4.78 | 5.28 | +0.28 ∗∗∗ | +0.11+ | +0.67 |
| log(1+files/PR) | 1.69 | 1.75 | +0.04 | −0.00 | +0.10 |
| log(1+commits/PR) | 1.40 | 1.40 | +0.00 | +0.01 | −0.02 |
| Share≤10lines | 0.31 | 0.22 | −0.03 ∗∗∗ | −0.01 | −0.11 |
| Share≥500lines | 0.10 | 0.14 | +0.01 | −0.00 | +0.05 |

*Notes:* Volume rows are Poisson (log points); shape rows are OLS on the developer-month average. Base and April 2026 columns are means over the estimation sample. Significance as in Table I.

### Table IX (p. 17) — TABLE IX: Pull requests by type: within-developer Poisson effects of AI adoption on the monthly count of each type.

Cells found on the page: 24/24 (table_cells).

| Type | Base | Adopt. | +Mo. FE | Apr 26 use |
|---|---|---|---|---|
| All PRs | 21.2 | +0.31 ∗∗∗ | +0.14∗∗∗ | +0.58(1.8×) |
| Feature | 5.8 | +0.36 ∗∗∗ | +0.17∗∗ | +0.76(2.1×) |
| Bug fix | 2.9 | +0.48 ∗∗∗ | +0.22∗∗ | +0.96(2.6×) |
| Maintenance | 3.5 | +0.31 ∗∗∗ | +0.14∗ | +0.62(1.9×) |
| Revert | 0.7 | +0.23 ∗∗ | +0.06 | +0.36(1.4×) |
| Other | 8.3 | +0.19 ∗∗∗ | +0.10∗ | +0.21(1.2×) |

*Notes:* Base is the pre-mandate mean count per developer-month, and significance levels are as in Table I.

### Table X (p. 18) — TABLE X: Working time: within-developer effects of AI adoption on activity-timestamp measures.

Cells found on the page: 30/30 (table_cells).

| Outcome | Base | Apr 26 | Adopt. | +Mo. FE | Apr 26 use |
|---|---|---|---|---|---|
| Active days / month | 14.1 | 15.2 | +0.10 ∗∗∗ | +0.08∗∗∗ | +0.13 |
| Weekend days / month | 0.29 | 0.59 | +0.47 ∗∗∗ | +0.27∗∗ | +0.64 |
| Off-hours share | 0.07 | 0.11 | +0.02 ∗∗∗ | +0.02∗∗∗ | +0.03 |
| Daily span, hours | 4.7 | 5.6 | +0.63 ∗∗∗ | +0.34∗∗∗ | +1.10 |
| PRs / month | 21.2 | 43.4 | +0.31 ∗∗∗ | +0.14∗∗∗ | +0.57 |
| PRs / active day (offset) | 1.4 | 2.5 | +0.23 ∗∗∗ | +0.08∗ | +0.46 |

*Notes:* Count rows are Poisson (log points); share and span rows are OLS. Base and April 2026 columns are means over the estimation sample. Significance levels as in Table I.

### Table XI (p. 19) — TABLE XI: Model-release steps (each step is incremental on the previous) versus a developer’s accumulated use.

Cells found on the page: 14/14 (table_cells).

| Term | Releases | + Month-of-year FE |
|---|---|---|
| Sonnet 4.5 (γ S) | −0.123 ∗∗ | −0.031 |
| Opus 4.5, incr. (γ O) | −0.208 ∗∗∗ | −0.116∗ |
| 4.6 generation, incr. (γ 46) | +0.613 ∗∗∗ | +0.421∗∗∗ |
| Accumulated use (β) | +0.039 ∗∗∗ | +0.041∗∗∗ |
| Post mandate (θ) | +0.051 | — |
| Placebo (Aug 2025) | −0.236 ∗∗∗ | — |

### Figure 1 (p. 3) — Fig. 1: Monthly AI tool users.Inset: Claude Code token spend.

Monthly AI tool users and Claude token spend over time.

| label | value |
|---|---|
| y-axis tool users | 0 |
| y-axis tool users | 200 |
| y-axis tool users | 400 |
| y-axis tool users | 600 |
| y-axis token spend | $0 |
| y-axis token spend | $200K |
| y-axis token spend | $400K |

Numbers found on the page: 7/7.

### Figure 2 (p. 4) — Fig. 2: The share of AI-authored PRs climbs from near zero to∼90%, with the steepest rise after the Opus 4.5 release.

Share of AI-authored PRs over time.

| label | value |
|---|---|
| y-axis share | 0% |
| y-axis share | 30% |
| y-axis share | 60% |
| y-axis share | 90% |
| y-axis share | 120% |
| annotation peak | 91% |

Numbers found on the page: 6/6.

### Figure 3 (p. 5) — Fig. 3: The logic of our design, on simulated data for six developers in four adoption cohorts (colors); open circles mark each developer’s first AI use.

Logic of study design showing simulated data on staggered adoption.

| label | value |
|---|---|
| y-axis PRs/month | 10 |
| y-axis PRs/month | 15 |
| y-axis PRs/month | 20 |
| y-axis PRs/month | 25 |
| y-axis PRs/month | 30 |
| y-axis PRs/month | 35 |
| x-axis months relative | -10 |
| x-axis months relative | -5 |
| x-axis months relative | 0 |
| x-axis months relative | 5 |
| x-axis months relative | 10 |
| y-axis mean PRs/month | 0 |
| y-axis mean PRs/month | 3 |
| y-axis mean PRs/month | 6 |
| y-axis mean PRs/month | 9 |

Numbers found on the page: 15/15.

### Figure 4 (p. 6) — Fig. 4: Per-developer throughput (navy, left) grows≈2×over the pre-mandate baseline (Jan–Apr 2025), while the company-wide PR volume (gray area, right) grows3.1×.

Per-developer PR throughput and total PR volume.

| label | value |
|---|---|
| left y-axis per-dev PRs | 0 |
| left y-axis per-dev PRs | 10 |
| left y-axis per-dev PRs | 20 |
| left y-axis per-dev PRs | 30 |
| left y-axis per-dev PRs | 40 |
| left y-axis per-dev PRs | 50 |
| right y-axis total PRs | 0 |
| right y-axis total PRs | 5K |
| right y-axis total PRs | 10K |
| right y-axis total PRs | 15K |
| right y-axis total PRs | 20K |
| annotation multiple | 2.1× |
| annotation multiple | 3.1× |

Numbers found on the page: 13/13.

### Figure 5 (p. 8) — Fig. 5: PR throughput rises more for developers who use AI more heavily (a descriptive dose–response; Section IV-A).

Effect on log(PRs) relative to first AI tool use.

| label | value |
|---|---|
| y-axis effect log(PRs) | -2 |
| y-axis effect log(PRs) | -1 |
| y-axis effect log(PRs) | 0 |
| y-axis effect log(PRs) | 1 |
| y-axis effect log(PRs) | 2 |
| x-axis months | -6 |
| x-axis months | -4 |
| x-axis months | -2 |
| x-axis months | 0 |
| x-axis months | 2 |
| x-axis months | 4 |
| x-axis months | 6 |

Numbers found on the page: 12/12.

### Figure 6 (p. 8) — Fig. 6: The share of PRs receivinganyhuman review (black) falls to 68%, andautomatedreview—AI review bots (purple)—exceeds it shortly after the mandate, reaching 84%.

Share of PRs receiving human vs automated review over time.

| label | value |
|---|---|
| y-axis share | 0% |
| y-axis share | 25% |
| y-axis share | 50% |
| y-axis share | 75% |
| y-axis share | 100% |
| annotation fall | 68% |
| annotation rise | 85% |

Numbers found on the page: 7/7.

### Figure 7 (p. 8) — Fig. 7: Review activity rises after adoption, faster in light-touch (approve-only) than substantive review.Inset:a within-developer event study...

Median reviews per reviewer per month, and within-developer event study.

| label | value |
|---|---|
| y-axis reviews | 0 |
| y-axis reviews | 4 |
| y-axis reviews | 8 |
| y-axis reviews | 12 |
| y-axis reviews | 16 |
| inset y-axis | 0.0 |
| inset y-axis | 0.5 |
| inset y-axis | 1.0 |
| inset x-axis | -6 |
| inset x-axis | 0 |
| inset x-axis | 6 |

Numbers found on the page: 11/11.

### Figure 8 (p. 9) — Fig. 8: Merge and revert rates stayed stable as review was automated.

Merge and revert rates over time.

| label | value |
|---|---|
| y-axis merge rate | 0% |
| y-axis merge rate | 25% |
| y-axis merge rate | 50% |
| y-axis merge rate | 75% |
| y-axis merge rate | 100% |
| y-axis revert rate | 0% |
| y-axis revert rate | 1% |
| y-axis revert rate | 2% |
| y-axis revert rate | 3% |
| y-axis revert rate | 4% |
| y-axis revert rate | 5% |

Numbers found on the page: 11/11.

### Figure 9 (p. 14) — Fig. 9: Mean reviews per reviewer, decomposed into commented reviews and silent approvals.

Mean reviews per reviewer decomposed into commented and silent approvals.

| label | value |
|---|---|
| y-axis reviews | 5 |
| y-axis reviews | 10 |
| y-axis reviews | 15 |
| y-axis reviews | 20 |
| y-axis reviews | 25 |

Numbers found on the page: 5/5.

### Figure 10 (p. 14) — Fig. 10: The human-review share decomposed intosubstantive (navy) andsilentapproval-only (muted violet) reviews...

Human review share split into substantive and silent approval-only reviews.

| label | value |
|---|---|
| y-axis share | 0% |
| y-axis share | 25% |
| y-axis share | 50% |
| y-axis share | 75% |
| y-axis share | 100% |
| annotation level | 21% |
| annotation level | 47% |

Numbers found on the page: 7/7.

### Figure 11 (p. 15) — Fig. 11: The per-PR effect of AI authorship across the cycle-time phases...

Per-PR effect of AI authorship across cycle-time phases.

| label | value |
|---|---|
| bar annotation | -2% (n.s.) |
| bar annotation | +8% |
| bar annotation | +9% |
| bar annotation | +23% |
| bar annotation | +22% |
| x-axis premium | 0 |
| x-axis premium | 10 |
| x-axis premium | 20 |

Numbers found on the page: 8/8.

### Figure 12 (p. 15) — Fig. 12: The same bottleneck over time: 90th-percentile end-to-end cycle time (teal, left) and human-review coverage (navy, right), both among merged PRs.

90th-percentile cycle time and human-review coverage over time.

| label | value |
|---|---|
| left y-axis cycle time | 0 |
| left y-axis cycle time | 20 |
| left y-axis cycle time | 40 |
| left y-axis cycle time | 60 |
| left y-axis cycle time | 80 |
| right y-axis coverage | 70% |
| right y-axis coverage | 80% |
| right y-axis coverage | 90% |
| right y-axis coverage | 100% |
| annotation level | 66h |
| annotation level | 76% |

Numbers found on the page: 11/11.

### Figure 13 (p. 16) — Fig. 13: Per-capita Claude Code token spend among active PR authors, in dollars per developer-month.

Claude Code token spend over time.

| label | value |
|---|---|
| y-axis spend | $0 |
| y-axis spend | $250 |
| y-axis spend | $500 |
| y-axis spend | $750 |
| annotation multiple | 20× |

Numbers found on the page: 5/5.

### Figure 14 (p. 16) — Fig. 14: Pooled AI-adoption event study on monthly PRs (log scale)...

Pooled AI-adoption event study on monthly PRs.

| label | value |
|---|---|
| y-axis effect | -0.2 |
| y-axis effect | 0.0 |
| y-axis effect | 0.2 |
| y-axis effect | 0.4 |
| x-axis months | -6 |
| x-axis months | -4 |
| x-axis months | -2 |
| x-axis months | 0 |
| x-axis months | 2 |
| x-axis months | 4 |
| x-axis months | 6 |

Numbers found on the page: 11/11.

### Figure 15 (p. 19) — Fig. 15: Accumulated use, not the model frontier.

Capability event studies and decomposition by adoption cohort.

| label | value |
|---|---|
| y-axis effect | -0.5 |
| y-axis effect | 0.0 |
| y-axis effect | 0.5 |
| x-axis months | -6 |
| x-axis months | -4 |
| x-axis months | -2 |
| x-axis months | 0 |
| x-axis months | 2 |
| x-axis months | 4 |
| x-axis months | 6 |
| x-axis months | 8 |
| y-axis log PRs | 0.0 |
| y-axis log PRs | 0.2 |
| y-axis log PRs | 0.4 |
| y-axis log PRs | 0.6 |
| y-axis log PRs | 0.8 |

Numbers found on the page: 16/16.

### Numbers stated in the text

- p. 1 ✓ “Enterprises are adopting AI coding tools across entire engineering organizations: in 2026, over 70% of developers reported using AI daily [1], and Google’s 2025 DORA report put adoption at 90% [2].” — AI adoption rates among developers
- p. 1 ✓ “tasks [5–7]; the largest field study of experienced Hao He is now at Microsoft; work done while at Carnegie Mellon. open-source developers found a 19%slowdown[8]; a publicsector study did not find a significant change [9]; and the within-engineer study closest to ours found roughly 40% more pull requests (PRs) in developers’ heaviest-usage weeks [10” — speedups and slowdowns from AI coding tools
- p. 1 ✓ “In June 2025, its CTO publicly announced a “2×mandate” to double engineering productivity through AI adoption within twelve months, naming merged PRs per engineer per month as the progress metric.” — goal and timeline of the productivity mandate
- p. 1 ✓ “The company granted us research access to its internal AI-tool usage telemetry and PR history, from which we build a panel of 802 developers and 196,212 PRs from January 2024 to April 2026.” — sample size and timeframe of the study
- p. 2 ✓ “Per-capita PR throughput approached2×only in April 2026, ten months after the announcement, and the change tied to the mandate date itself is small.” — PR throughput increase and timing
- p. 2 ✓ “PR throughput rises by about 12% when a developer starts using AI and then keeps increasing with accumulated use, reaching1.5×at observed usage under strict calendar-month controls and2×only after roughly nine months’ usage.” — PR throughput increase upon AI adoption and over time
- p. 2 ✓ “The added PRs are larger and contain proportionally more features and bug fixes, and at most a fifth of the gain comes from developers working more days.” — proportion of PR gain attributed to working more days
- p. 2 ✓ “Each reviewer handled about twice as many PRs, automated review exceeded human review in coverage soon after the mandate, and the human review that remained was increasingly approval without comment.” — increase in PRs handled per reviewer
- p. 2 ✓ “Heilman et al. [10] relate weekly AI usage to output within each of 16,223 Microsoft engineers, finding roughly 40% more PRs in an engineer’s heaviest-usage weeks.” — Microsoft study finding on PR increase in heavy-usage weeks
- p. 2 ✓ “First, we follow the same developers for 28 months, from before most of them used AI, through a company-wide mandate, to the point where AI tools author most of their code, whereas prior field studies observe a fixed model over a shorter window.” — duration of developer tracking in the study
- p. 3 ✓ “Between 2024 and 2026, it grew from about 500 to over 1,000 repositories and from about 4 to 6.5 million lines of code (RQ2 compares repositories created before and after 2022).” — growth of repositories and lines of code
- p. 3 ✓ “Bots (AI reviewers and deploy, coverage, and policy bots) account for about38%of review rows, so we take the first review to be the first non-author humanreview or PR-thread comment.” — proportion of review rows accounted for by bots
- p. 4 ✓ “The final developer-month panel (i.e., one row per developer per month) includes 802 developers from January 2024 to April 2026.” — size of the final developer-month panel
- p. 4 ✓ “The PR-level dataset contains 196,212 non-bot PRs across 364 active repositories over the same window (Suppl. A).” — size of the PR-level dataset
- p. 4 ✓ “Our estimation sample keeps the564developers with at least three active months (451 adopters and113never-adopters), because developers seen for only one or two months contribute no within-developer variation.” — composition of the estimation sample
- p. 5 ✓ “For example, if every developer responded to the mandate by splitting work into more PRs, raising PR counts by 10% in one month, the estimate for a developer who adopted in that month includes only the increase beyond that 10%.” — hypothetical effect of PR splitting
- p. 5 ✓ “The outcome is logged, so coefficients are inlog points: a coefficientbmultiplies the outcome bye b (e.g.,+0.54corresponds to1.72×).” — interpretation of log point coefficients
- p. 6 ✓ “Per-capita throughput nearly doubled: mean PRs per active developer rose from 21.2 in the pre-mandate baseline (January–April 2025) to 44.3 in April 2026, a2.09×increase (Figure 4).” — increase in mean PRs per active developer
- p. 6 ✓ “The increase does not come from a change in who contributes code, since the 246 developers active throughout the study period increased their mean throughput by2.3×.” — throughput increase for consistently active developers
- p. 6 ✓ “Per-capita Claude Code token spend among PR authors rose about20×, from $42 to $856 per developer-month, between July 2025, when its telemetry starts, and April 2026 (Suppl. Figure 13).” — increase in Claude Code token spend
- p. 6 ✓ “Over the same months, PRs per developer rose about1.7×, so tool spend per PR rose more than tenfold, which is a lower bound on the cost of the added throughput because it omits Cursor spend (not dollar-denominated) as well as engineering and review time.” — increase in PRs per developer and tool spend per PR
- p. 7 ✓ “At April 2026 usage, the adoption jump and the gain from accumulated use together predict+0.54log points (1.72×) under the baseline model.” — predicted gain from adoption and accumulated use at April 2026
- p. 7 ✓ “Under the preferred model with calendar-month fixed effects, which capture all organization-wide changes in each month, they predict+0.38 (1.46×; adoption jump+0.11, accumulated-use slope+0.025, eachp <0.05).” — predicted gain under the preferred model with calendar-month fixed effects
- p. 7 ✓ “Traced month by month in the event study, the adoption effect rises from1.51×at three months to1.55×at six and1.99×at nine (Suppl. Figure 14).” — growth of the adoption effect over time
- p. 7 ✓ “The single pooled adoption estimate (Table I,+0.354, about +42%) is smaller than the decomposition’s+0.54and the nine-month effect, because it averages over short and long periods after adoption and so summarizes the growing gain as one step.” — pooled adoption estimate magnitude
- p. 7 ✓ “Median PR size nearly doubled from the baseline to April 2026 (35 to 61 lines), and the share of PRs with 10 lines or fewer decreased by nine percentage points.” — changes in PR size distribution
- p. 7 ✓ “Classifying PRs by title, commit prefix, and branch name, we find that feature PRs per developer grow2.1×and bug-fix PRs2.6×at April 2026 usage, compared with1.8×for all PRs, while maintenance PRs (dependency updates, tests, documentation, and cleanup) grow at the overall rate.” — growth rates of different types of PRs
- p. 7 ✓ “Developers gain about one active day per month (14.1 to 15.2), and off-hours activity rises from 7% to 11%.” — increases in working days and off-hours activity
- p. 8 ✓ “Within each engineering tier (Table III), adoption raises throughput for individual contributors (+0.24,+27%), senior engineers (+0.35,+42%), and staff engineers (+0.33,+39%), each p <0.001.” — throughput increases by engineering tier
- p. 8 ✓ “The principal estimate is similar (+0.32) but imprecise, with only 16 developers (p <0.10).” — throughput increase for principal engineers
- p. 8 ✓ “Management is the exception, with the largest jump (+0.62,≈+ 86%), consistent with the interpretation that AI is letting managers who had shipped little code contribute more.” — throughput increase for management
- p. 8 ✓ “On a developer- ×-cohort-×-month panel (Table III, lower block), adoption raises throughput by+0.36(+44%) in repositories created since 2022 but only+0.12(+12%,p >0.10) in older ones, and the difference is itself significant (+0.25,p <0.01).” — throughput increases by repository age
- p. 8 ✓ “As AI-authored PRs grew to∼90%of the total (Figure 2), PR volume grew3.1× over the early-2025 baseline (Figure 4), while the pool of developers acting as reviewers grew only1.5×, so the load per reviewer roughly doubled (2.0×).” — increase in reviewer pool and load per reviewer
- p. 8 ✓ “The share of PRs receiving at least one human review fell from 89% to 68%, while the share receiving an automated AI review increased from∼19%to∼84%, exceeding human review shortly after the mandate.” — changes in human and automated review coverage
- p. 8 ✓ “The substantive share fell from∼39%to∼21%of PRs while silent approvals stayed at∼50%(Figure 10, Suppl. C-B).” — changes in substantive reviews and silent approvals
- p. 8 ✓ “Likewise, the median reviewer’s commented reviews stayed flat (∼3per month) while their silent approvals roughly doubled (Figure 7), so most of the added load went to approvals without comment.” — reviewer review counts by type
- p. 9 ✓ “At the PR level, controlling for author, month, and change size (Table IV), AI-authored PRs merge at the same rate as other PRs, even though they arelarger(about 56% more lines changed post-mandate,+0.45log points; median 66 versus 41 lines).” — size difference of AI-authored PRs
- p. 9 ✓ “Revert PRs per developer do increase, but more slowly than all PRs (1.4×versus1.8×at April 2026 usage; Suppl. E-B).” — increase in revert PRs vs all PRs
- p. 9 ✓ “Within 7 or 14 days after an AI-authored PR merges, its author is also no more likely to open a bug fix PR in the same repository than to open a new-feature PR there (differences of 0.3 and 0.6 percentage points, p= 0.78and0.63; Suppl. E).” — likelihood of opening a bug fix PR after an AI-authored PR merges
- p. 9 ✓ “Second, post-mandate, AI-authored PRs take about20%longer from first human review to merge and22%longer in total cycle time.” — increase in review and total cycle time for AI-authored PRs
- p. 10 ✓ “We estimate a within-developer gain of roughly1.5×at observed usage under strict calendar-month controls and2× by nine months on tool.” — estimated within-developer gain from AI tool usage
- p. 9 ✓ “In our study, throughput barely changed at the mandate date itself (+0.09log points, Table I), the jump at each developer’s own adoption was about 12%, and a doubling arrived only after about nine months on tool (Section IV-A).” — throughput changes at mandate date and after adoption
- p. 10 ✓ “AI-authored PRs also spent about 20% longer in human review, and the merged-PR metric did not show any of this.” — extra time AI-authored PRs spent in human review
- p. 10 ✓ “A short window captures only the adoption jump, about 12% in our data, whereas the near-doubling appears only after months of accumulated use (Section IV-A).” — adoption jump versus accumulated use gain
- p. 15 ✓ “The 90th-percentile end-to-end cycle time increases through 2025 as volume exceeds review capacity, peaking near 66hours, and then recedes through early 2026.” — peak 90th-percentile end-to-end cycle time
- p. 15 ✓ “When we split PRs by review depth, the 90th-percentile cycle time of PRs that received asubstantivehuman review increases to its own peak near114hours and remains around 73hours in 2026, above its∼63-hour pre-ramp level.” — 90th-percentile cycle time for PRs with substantive human review
- p. 15 ✓ “substantive-review coverage among merged PRs drops from a pre-mandate peak of∼48%to∼21%, and the fast bypassed lanes pull the aggregate down even as the queue stays slow.” — drop in substantive-review coverage among merged PRs
- p. 15 ✓ “Spend per developer-month rises roughly20×between July 2025 and April 2026, from $42 to $856, and steepens through the model-release window rather than at any single release date.” — increase in spend per developer-month
- p. 15 ✓ “Of the 113 developers our telemetry treats as never-adopters, 36 (about a third) authored at least onecreated-by-aiPR.” — never-adopters who authored an AI PR
- p. 15 ✓ “In addition, 87 of the 451 telemetry adopters had an AI-authored PR before their first telemetry month.” — adopters who had an AI PR before first telemetry month
- p. 16 ✓ “This reclassifies 36 developers from controls to adopters (487 adopters and 77 never-adopters, compared with 451 and 113 under telemetry alone) and moves 87 adoption dates earlier.” — reclassification of developers and adoption dates
- p. 16 ✓ “The adoption coefficient rises from+0.354to+0.410(p <0.001), confirming that the telemetry-only definition is conservative: the developers it misses are genuine adopters whose gains were previously counted in the control baseline.” — change in adoption coefficient with inclusive AI label definition
- p. 16 ✓ “Assigning adoption dates from the raw tool-use telemetry, ignoring this censoring, changes the coefficient by less than0.01, because the recovered months do not have a PR outcome and drop out of the log-count regression anyway.” — effect of assigning adoption dates from raw telemetry
- p. 16 ✓ “Recomputing perengineer, i.e., counting the zero-output months within each engineer’s tenure so that inactive months are part of the denominator, yields a2.42× increase for authored and2.31×for merged PRs, at least as large as the per-active ratio, because the pre-mandate baseline contains proportionally more low-output months than the post-ramp endpoint.” — increase in authored and merged PRs per engineer
- p. 16 ✓ “On the tenure-spanning panel (11.8% zero-output months), a Poisson model with calendar-month fixed effects gives an adoption coefficient of+0.24(p <0.001).” — adoption coefficient on tenure-spanning panel
- p. 17 ✓ “In total, 33% of PRs do not match any of the patterns and are labeledother.” — proportion of PRs that do not match patterns
- p. 17 ✓ “Within author and month, AI-labeled PRs are 10 percentage points more likely to have a classifiable title (78% versus 63%), so part of the measured shift could come from more parseable titles.” — difference in likelihood of having a classifiable title
- p. 17 ✓ “Among classifiable titles, however, AI-labeled PRs remain 8 percentage points more likely to be fixes post-mandate, so the fix share does not reduce to parseability.” — likelihood of classifiable titles being fixes
- p. 17 ✓ “The type mix of PRswithoutthe AI label is stable across the window (a fix share of 15% in both the first half of 2024 and the first half of 2026, and a feature share of 25% to 27%), so the company’s own conventions did not drift.” — stability of PR type mix without the AI label
- p. 18 ✓ “Weekend activity increases slightly in absolute terms (0.3 to 0.6 active weekend days per month), and the daily span from first to last event lengthens by about 40 minutes.” — increases in weekend activity and daily span
- p. 18 ✓ “Of the+0.31log-point jump in PRs, active days contribute+0.10and PRs per active day+0.23 (with calendar-month fixed effects the jump is+0.14and splits about evenly).” — contribution of active days to PR jump
- p. 18 ✓ “at April 2026 usage, active days are up 13% while PRs per active day are up 59%, so extra days account for about a fifth of the+0.57total.” — proportion of PR total accounted for by extra days at April 2026 usage
- p. 18 ✓ “AI-labeled PRs are followed by a fix 5.3 percentage points more often within 7 days (base rate 45.5%) but also by a feature PR 4.8 points more often (base 58.0%).” — rates of fix and feature PRs following AI-labeled PRs
- p. 18 ✓ “The three incremental release coefficients flip sign (Sonnet 4.5 −0.123, Opus 4.5−0.208, and Opus 4.6+0.613, an implausible 85% jump), and this sign instability persists once month- of-year fixed effects are added.” — incremental release coefficients and their signs
- p. 18 ✓ “The August 2025 placebo, a month with no release, shows as large an effect as the genuine events (γ P =−0.236,p <0.001), so the design is capturing calendar drift rather than capability.” — effect size of the August 2025 placebo release

## c. The estimates mapped to the estimands

### e1 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e1_main | main | Table I, col AI Adopted, row log(Monthly PRs) | two-way fixed effects (developer and mandate-post) |  |  |  |  |  |  |  | +0.354 ∗∗∗ | 0.354 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 7 ✓ “log(Monthly PRs) \| +0.354 ∗∗∗ \| +0.093∗” | p. 7 ✓ “The single pooled adoption estimate (Table I, +0.354, about +42%) is smaller than the decomposition’s +0.54 and the nine-month effect” |
| e1_rob1 | robustness | Table VII, col TWFE, row log(PRs) | baseline two-way fixed-effects model |  |  |  |  |  |  |  | +0.354 ∗∗∗ | 0.354 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “log(PRs) \| +0.354 ∗∗∗ \| +0.201∗∗∗ \| +0.369∗∗∗ \| +0.162 \| +0.132 +” |  |
| e1_sup1 | supporting | Table VII, col +Mo. FE, row log(PRs) | calendar-month fixed effects |  |  |  |  |  |  |  | +0.201∗∗∗ | 0.201 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “log(PRs) \| +0.354 ∗∗∗ \| +0.201∗∗∗ \| +0.369∗∗∗ \| +0.162 \| +0.132 +” | p. 7 ✓ “It survives calendar-month fixed effects (+0.201, p <0.001)” |
| e1_rob2 | robustness | Table VII, col Drop never, row log(PRs) | dropping never-adopters |  |  |  |  |  |  |  | +0.369∗∗∗ | 0.369 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “log(PRs) \| +0.354 ∗∗∗ \| +0.201∗∗∗ \| +0.369∗∗∗ \| +0.162 \| +0.132 +” | p. 7 ✓ “and dropping never-adopters (+0.369)” |
| e1_rob3 | robustness | Table VII, col C&S, row log(PRs) | Callaway-Sant'Anna average effect on adopters |  |  |  |  |  |  |  | +0.162 | 0.162 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “log(PRs) \| +0.354 ∗∗∗ \| +0.201∗∗∗ \| +0.369∗∗∗ \| +0.162 \| +0.132 +” | p. 7 ✓ “and a non-significant +0.162 under Callaway–Sant’Anna” |
| e1_rob4 | robustness | Table VII, col Borusyak, row log(PRs) | Borusyak imputation estimator |  |  |  |  |  |  |  | +0.132 + | 0.132 | regression_coefficient | log points |  |  |  | + |  | developer | p. 17 ✓ “log(PRs) \| +0.354 ∗∗∗ \| +0.201∗∗∗ \| +0.369∗∗∗ \| +0.162 \| +0.132 +” | p. 7 ✓ “+0.132 (p <0.10) under Borusyak imputation” |
| e1_rob5 | robustness | Table VIII, panel Monthly volume per developer, col Adopt., row PRs | Poisson model on PR counts |  | 21.2 |  |  |  |  |  | +0.31 ∗∗∗ | 0.31 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “PRs \| 21.2 \| 43.4 \| +0.31 ∗∗∗ \| +0.14∗∗∗ \| +0.57” |  |
| e1_rob6 | robustness | Table VIII, panel Monthly volume per developer, col +Mo. FE, row PRs | Poisson model on PR counts with month FE |  | 21.2 |  |  |  |  |  | +0.14∗∗∗ | 0.14 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “PRs \| 21.2 \| 43.4 \| +0.31 ∗∗∗ \| +0.14∗∗∗ \| +0.57” |  |
| e1_rob7 | robustness | Table IX, col Adopt., row All PRs | Poisson model on all PR counts |  | 21.2 |  |  |  |  |  | +0.31 ∗∗∗ | 0.31 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “All PRs \| 21.2 \| +0.31 ∗∗∗ \| +0.14∗∗∗ \| +0.58(1.8×)” |  |
| e1_rob8 | robustness | Table IX, col +Mo. FE, row All PRs | Poisson model on all PR counts with month FE |  | 21.2 |  |  |  |  |  | +0.14∗∗∗ | 0.14 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “All PRs \| 21.2 \| +0.31 ∗∗∗ \| +0.14∗∗∗ \| +0.58(1.8×)” |  |
| e1_rob9 | robustness | Table X, col Adopt., row PRs / month | Poisson model on PR counts |  | 21.2 |  |  |  |  |  | +0.31 ∗∗∗ | 0.31 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 18 ✓ “PRs / month \| 21.2 \| 43.4 \| +0.31 ∗∗∗ \| +0.14∗∗∗ \| +0.57” |  |
| e1_rob10 | robustness | Table X, col +Mo. FE, row PRs / month | Poisson model on PR counts with month FE |  | 21.2 |  |  |  |  |  | +0.14∗∗∗ | 0.14 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 18 ✓ “PRs / month \| 21.2 \| 43.4 \| +0.31 ∗∗∗ \| +0.14∗∗∗ \| +0.57” |  |
| e1_rob11 | robustness | Table II, col Coefficient, row Adoption jump (β 1) | adoption effect controlling for accumulated use |  |  |  |  |  |  |  | +0.143 ∗∗∗ | 0.143 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 7 ✓ “Adoption jump (β 1) \| +0.143 ∗∗∗ \| +0.14” |  |

*Why e1_main is the main estimate:* first column of the main table the text quotes for this estimand

### e2 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+Avg PR Size)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e2_main | main | Table I, col AI Adopted, row log(1+Avg PR Size) | two-way fixed effects (developer and mandate-post) |  |  |  |  |  |  |  | +0.317 ∗∗∗ | 0.317 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 7 ✓ “log(1+Avg PR Size) \| +0.317 ∗∗∗ \| +0.286∗∗∗” |  |

*Why e2_main is the main estimate:* first column of the main table reporting this outcome

### e3 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+Avg Review Time)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e3_main | main | Table I, col AI Adopted, row log(1+Avg Review Time) | two-way fixed effects (developer and mandate-post) |  |  |  |  |  |  |  | +0.111 ∗ | 0.111 | regression_coefficient | log points |  |  |  | * |  | developer | p. 7 ✓ “log(1+Avg Review Time) \| +0.111 ∗ \| −0.029” |  |

*Why e3_main is the main estimate:* first column of the main table reporting this outcome

### e4 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+Avg Review Comments)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e4_main | main | Table I, col AI Adopted, row log(1+Avg Review Comments) | two-way fixed effects (developer and mandate-post) |  |  |  |  |  |  |  | +0.037 + | 0.037 | regression_coefficient | log points |  |  |  | + |  | developer | p. 7 ✓ “log(1+Avg Review Comments) \| +0.037 + \| +0.340∗∗∗” |  |

*Why e4_main is the main estimate:* first column of the main table reporting this outcome

### e5 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Merge Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e5_main | main | Table I, col AI Adopted, row Merge Rate | two-way fixed effects (developer and mandate-post) |  |  |  |  |  |  |  | +0.006 | 0.006 | regression_coefficient | probability |  |  |  |  |  | developer | p. 7 ✓ “Merge Rate \| +0.006 \| −0.013 ∗” |  |

*Why e5_main is the main estimate:* first column of the main table reporting this outcome

### e6 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Revert Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e6_main | main | Table I, col AI Adopted, row Revert Rate | two-way fixed effects (developer and mandate-post) |  |  |  |  |  |  |  | −0.004 + | -0.004 | regression_coefficient | probability |  |  |  | + |  | developer | p. 7 ✓ “Revert Rate \| −0.004 + \| +0.003” |  |

*Why e6_main is the main estimate:* first column of the main table reporting this outcome

### e7 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e7_main | main | Table II, col Contribution (log pts), row Total (within-developer change) | sum of adoption jump and accumulated use at April 2026 usage |  |  |  |  |  |  |  | +0.54 | 0.54 | regression_coefficient | log points |  |  |  |  |  | developer | p. 7 ✓ “Total (within-developer change) \| \| +0.54” | p. 7 ✓ “At April 2026 usage, the adoption jump and the gain from accumulated use together predict +0.54 log points (1.72×) under the baseline model.” |
| e7_rob1 | robustness | Table VIII, panel Monthly volume per developer, col Apr 26 use, row PRs | Poisson model on PR counts at April 2026 usage |  | 21.2 |  |  |  |  |  | +0.57 | 0.57 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “PRs \| 21.2 \| 43.4 \| +0.31 ∗∗∗ \| +0.14∗∗∗ \| +0.57” |  |
| e7_rob2 | robustness | Table IX, col Apr 26 use, row All PRs | Poisson model on all PR counts at April 2026 usage |  | 21.2 |  |  |  |  |  | +0.58(1.8×) | 0.58 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “All PRs \| 21.2 \| +0.31 ∗∗∗ \| +0.14∗∗∗ \| +0.58(1.8×)” |  |
| e7_rob3 | robustness | Table X, col Apr 26 use, row PRs / month | Poisson model on PR counts at April 2026 usage |  | 21.2 |  |  |  |  |  | +0.57 | 0.57 | regression_coefficient | log points |  |  |  |  |  | developer | p. 18 ✓ “PRs / month \| 21.2 \| 43.4 \| +0.31 ∗∗∗ \| +0.14∗∗∗ \| +0.57” |  |

*Why e7_main is the main estimate:* implied within-developer change explicitly cited and discussed in text

### e8 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for IC

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e8_main | main | Table III, panel Seniority tier, col AI Adopted, row IC | two-way fixed effects within subgroup |  |  |  |  |  |  |  | +0.235 ∗∗∗ | 0.235 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 8 ✓ “IC \| 163 \| +0.235 ∗∗∗ \| +27%” | p. 8 ✓ “adoption raises throughput for individual contributors (+0.24, +27%)” |

*Why e8_main is the main estimate:* subgroup estimate reported in the main text and table

### e9 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Senior

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e9_main | main | Table III, panel Seniority tier, col AI Adopted, row Senior | two-way fixed effects within subgroup |  |  |  |  |  |  |  | +0.352 ∗∗∗ | 0.352 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 8 ✓ “Senior \| 110 \| +0.352 ∗∗∗ \| +42%” | p. 8 ✓ “senior engineers (+0.35, +42%)” |

*Why e9_main is the main estimate:* subgroup estimate reported in the main text and table

### e10 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Staff

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e10_main | main | Table III, panel Seniority tier, col AI Adopted, row Staff | two-way fixed effects within subgroup |  |  |  |  |  |  |  | +0.330 ∗∗∗ | 0.33 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 8 ✓ “Staff \| 55 \| +0.330 ∗∗∗ \| +39%” | p. 8 ✓ “staff engineers (+0.33, +39%)” |

*Why e10_main is the main estimate:* subgroup estimate reported in the main text and table

### e11 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Principal

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e11_main | main | Table III, panel Seniority tier, col AI Adopted, row Principal | two-way fixed effects within subgroup |  |  |  |  |  |  |  | +0.323 + | 0.323 | regression_coefficient | log points |  |  |  | + |  | developer | p. 8 ✓ “Principal \| 16 \| +0.323 + \| +38%” | p. 8 ✓ “The principal estimate is similar (+0.32) but imprecise, with only 16 developers (p <0.10).” |

*Why e11_main is the main estimate:* subgroup estimate reported in the main text and table

### e12 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Management

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e12_main | main | Table III, panel Seniority tier, col AI Adopted, row Management | two-way fixed effects within subgroup |  |  |  |  |  |  |  | +0.619 ∗∗∗ | 0.619 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 8 ✓ “Management \| 42 \| +0.619 ∗∗∗ \| +86%” | p. 8 ✓ “Management is the exception, with the largest jump (+0.62, ≈+ 86%)” |

*Why e12_main is the main estimate:* subgroup estimate reported in the main text and table

### e13 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Pre-2022 (legacy)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e13_main | main | Table III, panel Repository cohort, col AI Adopted, row Pre-2022 (legacy) | two-way fixed effects within subgroup |  |  |  |  |  |  | 2763 | +0.117 | 0.117 | regression_coefficient | log points |  |  |  |  |  | developer | p. 8 ✓ “Pre-2022 (legacy) \| 2,763 \| +0.117 \| +12%” | p. 8 ✓ “but only +0.12 (+12%, p >0.10) in older ones” |

*Why e13_main is the main estimate:* subgroup estimate reported in the main text and table

### e14 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for 2022+ (newer)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e14_main | main | Table III, panel Repository cohort, col AI Adopted, row 2022+ (newer) | two-way fixed effects within subgroup |  |  |  |  |  |  | 8121 | +0.364 ∗∗∗ | 0.364 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 8 ✓ “2022+ (newer) \| 8,121 \| +0.364 ∗∗∗ \| +44%” | p. 8 ✓ “adoption raises throughput by +0.36 (+44%) in repositories created since 2022” |

*Why e14_main is the main estimate:* subgroup estimate reported in the main text and table

### e15 — In Regular software engineering work, AI-authored PRs versus Other PRs on P(merged)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e15_main | main | Table IV, panel Quality (linear probability), col Pooled, row P(merged) | linear probability model with author, month, and size controls |  |  |  |  |  |  |  | +0.006 | 0.006 | regression_coefficient | probability |  |  |  |  |  | author | p. 9 ✓ “P(merged) \| +0.006 \| +0.011 +” |  |

*Why e15_main is the main estimate:* first column of the table reporting this outcome

### e16 — In Regular software engineering work, AI-authored PRs versus Other PRs on P(is a revert)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e16_main | main | Table IV, panel Quality (linear probability), col Pooled, row P(is a revert) | linear probability model with author, month, and size controls |  |  |  |  |  |  |  | −0.059 ∗∗∗ | -0.059 | regression_coefficient | probability |  |  |  | *** |  | author | p. 9 ✓ “P(is a revert) \| −0.059 ∗∗∗ \| −0.067∗∗∗” |  |

*Why e16_main is the main estimate:* first column of the table reporting this outcome

### e17 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Comments)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e17_main | main | Table IV, panel Review process, col Pooled, row log(1+Comments) | linear model with author, month, and size controls |  |  |  |  |  |  |  | +0.073 ∗∗∗ | 0.073 | regression_coefficient | log points |  |  |  | *** |  | author | p. 9 ✓ “log(1+Comments) \| +0.073 ∗∗∗ \| +0.083∗∗∗” |  |

*Why e17_main is the main estimate:* first column of the table reporting this outcome

### e18 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Review Lead)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e18_main | main | Table IV, panel Review process, col Pooled, row log(1+Review Lead) | linear model with author, month, and size controls |  |  |  |  |  |  |  | +0.140 ∗∗∗ | 0.14 | regression_coefficient | log points |  |  |  | *** |  | author | p. 9 ✓ “log(1+Review Lead) \| +0.140 ∗∗∗ \| +0.181∗∗∗” |  |
| e18_sup1 | supporting | Table VI, col Pooled, row log(1+Review Lead) | linear model with author, month, and size controls |  |  |  |  |  |  |  | +0.140 ∗∗∗ | 0.14 | regression_coefficient | log points |  |  |  | *** |  | author | p. 15 ✓ “log(1+Review Lead) \| +0.140 ∗∗∗ \| +0.181∗∗∗” |  |

*Why e18_main is the main estimate:* first column of the main table reporting this outcome

### e19 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Total Cycle)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e19_main | main | Table IV, panel Review process, col Pooled, row log(1+Total Cycle) | linear model with author, month, and size controls |  |  |  |  |  |  |  | +0.154 ∗∗∗ | 0.154 | regression_coefficient | log points |  |  |  | *** |  | author | p. 9 ✓ “log(1+Total Cycle) \| +0.154 ∗∗∗ \| +0.202∗∗∗” |  |
| e19_sup1 | supporting | Table VI, col Pooled, row log(1+Total Cycle) | linear model with author, month, and size controls |  |  |  |  |  |  |  | +0.154 ∗∗∗ | 0.154 | regression_coefficient | log points |  |  |  | *** |  | author | p. 15 ✓ “log(1+Total Cycle) \| +0.154 ∗∗∗ \| +0.202∗∗∗” |  |

*Why e19_main is the main estimate:* first column of the main table reporting this outcome

### e20 — In Regular software engineering work, AI-authored PRs versus Other PRs on Review Rounds (Poisson)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e20_main | main | Table IV, panel Review process, col Pooled, row Review Rounds (Poisson) | Poisson model with author, month, and size controls |  |  |  |  |  |  |  | −0.014 | -0.014 | regression_coefficient | log points |  |  |  |  |  | author | p. 9 ✓ “Review Rounds (Poisson) \| −0.014 \| −0.007” |  |

*Why e20_main is the main estimate:* first column of the main table reporting this outcome

### e21 — In Regular software engineering work, AI-authored PRs versus Other PRs on Human Review Coverage (LPM)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e21_main | main | Table IV, panel Review process, col Pooled, row Human Review Coverage (LPM) | linear probability model with author, month, and size controls |  |  |  |  |  |  |  | −0.016 | -0.016 | regression_coefficient | probability |  |  |  |  |  | author | p. 9 ✓ “Human Review Coverage (LPM) \| −0.016 \| −0.002” |  |

*Why e21_main is the main estimate:* first column of the main table reporting this outcome

### e22 — In Regular software engineering work, AI-authored PRs versus Other PRs on P(merged), at Post-mandate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e22_main | main | Table IV, panel Quality (linear probability), col Post-mandate, row P(merged) | linear probability model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | +0.011 + | 0.011 | regression_coefficient | probability |  |  |  | + |  | author | p. 9 ✓ “P(merged) \| +0.006 \| +0.011 +” |  |

*Why e22_main is the main estimate:* first column of the main table reporting this outcome for this horizon

### e23 — In Regular software engineering work, AI-authored PRs versus Other PRs on P(is a revert), at Post-mandate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e23_main | main | Table IV, panel Quality (linear probability), col Post-mandate, row P(is a revert) | linear probability model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | −0.067∗∗∗ | -0.067 | regression_coefficient | probability |  |  |  | *** |  | author | p. 9 ✓ “P(is a revert) \| −0.059 ∗∗∗ \| −0.067∗∗∗” |  |

*Why e23_main is the main estimate:* first column of the main table reporting this outcome for this horizon

### e24 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Comments), at Post-mandate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e24_main | main | Table IV, panel Review process, col Post-mandate, row log(1+Comments) | linear model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | +0.083∗∗∗ | 0.083 | regression_coefficient | log points |  |  |  | *** |  | author | p. 9 ✓ “log(1+Comments) \| +0.073 ∗∗∗ \| +0.083∗∗∗” |  |

*Why e24_main is the main estimate:* first column of the main table reporting this outcome for this horizon

### e25 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Review Lead), at Post-mandate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e25_main | main | Table IV, panel Review process, col Post-mandate, row log(1+Review Lead) | linear model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | +0.181∗∗∗ | 0.181 | regression_coefficient | log points |  |  |  | *** |  | author | p. 9 ✓ “log(1+Review Lead) \| +0.140 ∗∗∗ \| +0.181∗∗∗” |  |
| e25_sup1 | supporting | Table VI, col Post-mandate, row log(1+Review Lead) | linear model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | +0.181∗∗∗ | 0.181 | regression_coefficient | log points |  |  |  | *** |  | author | p. 15 ✓ “log(1+Review Lead) \| +0.140 ∗∗∗ \| +0.181∗∗∗” |  |

*Why e25_main is the main estimate:* first column of the main table reporting this outcome for this horizon

### e26 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Total Cycle), at Post-mandate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e26_main | main | Table IV, panel Review process, col Post-mandate, row log(1+Total Cycle) | linear model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | +0.202∗∗∗ | 0.202 | regression_coefficient | log points |  |  |  | *** |  | author | p. 9 ✓ “log(1+Total Cycle) \| +0.154 ∗∗∗ \| +0.202∗∗∗” |  |
| e26_sup1 | supporting | Table VI, col Post-mandate, row log(1+Total Cycle) | linear model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | +0.202∗∗∗ | 0.202 | regression_coefficient | log points |  |  |  | *** |  | author | p. 15 ✓ “log(1+Total Cycle) \| +0.154 ∗∗∗ \| +0.202∗∗∗” |  |

*Why e26_main is the main estimate:* first column of the main table reporting this outcome for this horizon

### e27 — In Regular software engineering work, AI-authored PRs versus Other PRs on Review Rounds (Poisson), at Post-mandate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e27_main | main | Table IV, panel Review process, col Post-mandate, row Review Rounds (Poisson) | Poisson model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | −0.007 | -0.007 | regression_coefficient | log points |  |  |  |  |  | author | p. 9 ✓ “Review Rounds (Poisson) \| −0.014 \| −0.007” |  |

*Why e27_main is the main estimate:* first column of the main table reporting this outcome for this horizon

### e28 — In Regular software engineering work, AI-authored PRs versus Other PRs on Human Review Coverage (LPM), at Post-mandate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e28_main | main | Table IV, panel Review process, col Post-mandate, row Human Review Coverage (LPM) | linear probability model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | −0.002 | -0.002 | regression_coefficient | probability |  |  |  |  |  | author | p. 9 ✓ “Human Review Coverage (LPM) \| −0.016 \| −0.002” |  |

*Why e28_main is the main estimate:* first column of the main table reporting this outcome for this horizon

### e29 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Coding Lead)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e29_main | main | Table VI, col Pooled, row log(1+Coding Lead) | linear model with author, month, and size controls |  |  |  |  |  |  |  | −0.042 ∗∗ | -0.042 | regression_coefficient | log points |  |  |  | ** |  | author | p. 15 ✓ “log(1+Coding Lead) \| −0.042 ∗∗ \| −0.028∗” |  |

*Why e29_main is the main estimate:* first column of the table reporting this outcome

### e30 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Pickup)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e30_main | main | Table VI, col Pooled, row log(1+Pickup) | linear model with author, month, and size controls |  |  |  |  |  |  |  | +0.112 ∗∗∗ | 0.112 | regression_coefficient | log points |  |  |  | *** |  | author | p. 15 ✓ “log(1+Pickup) \| +0.112 ∗∗∗ \| +0.139∗∗∗” |  |

*Why e30_main is the main estimate:* first column of the table reporting this outcome

### e31 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Coding Lead), at Post-mandate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e31_main | main | Table VI, col Post-mandate, row log(1+Coding Lead) | linear model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | −0.028∗ | -0.028 | regression_coefficient | log points |  |  |  | * |  | author | p. 15 ✓ “log(1+Coding Lead) \| −0.042 ∗∗ \| −0.028∗” |  |

*Why e31_main is the main estimate:* first column of the table reporting this outcome for this horizon

### e32 — In Regular software engineering work, AI-authored PRs versus Other PRs on log(1+Pickup), at Post-mandate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e32_main | main | Table VI, col Post-mandate, row log(1+Pickup) | linear model with author, month, and size controls at post-mandate |  |  |  |  |  |  |  | +0.139∗∗∗ | 0.139 | regression_coefficient | log points |  |  |  | *** |  | author | p. 15 ✓ “log(1+Pickup) \| +0.112 ∗∗∗ \| +0.139∗∗∗” |  |

*Why e32_main is the main estimate:* first column of the table reporting this outcome for this horizon

### e35 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Lines changed

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e35_main | main | Table VIII, panel Monthly volume per developer, col Adopt., row Lines changed | Poisson model on counts |  | 5246.0 |  |  |  |  |  | +0.36 ∗∗∗ | 0.36 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “Lines changed \| 5,246 \| 12,505 \| +0.36 ∗∗∗ \| +0.06 \| +0.81” |  |
| e35_sup1 | supporting | Table VIII, panel Monthly volume per developer, col +Mo. FE, row Lines changed | Poisson model on counts with month FE |  | 5246.0 |  |  |  |  |  | +0.06 | 0.06 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Lines changed \| 5,246 \| 12,505 \| +0.36 ∗∗∗ \| +0.06 \| +0.81” |  |

*Why e35_main is the main estimate:* first column of the table reporting this outcome

### e36 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Files changed

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e36_main | main | Table VIII, panel Monthly volume per developer, col Adopt., row Files changed | Poisson model on counts |  | 120.0 |  |  |  |  |  | +0.29 ∗∗∗ | 0.29 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “Files changed \| 120 \| 244 \| +0.29 ∗∗∗ \| +0.10 \| +0.58” |  |
| e36_sup1 | supporting | Table VIII, panel Monthly volume per developer, col +Mo. FE, row Files changed | Poisson model on counts with month FE |  | 120.0 |  |  |  |  |  | +0.10 | 0.1 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Files changed \| 120 \| 244 \| +0.29 ∗∗∗ \| +0.10 \| +0.58” |  |

*Why e36_main is the main estimate:* first column of the table reporting this outcome

### e37 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Commits

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e37_main | main | Table VIII, panel Monthly volume per developer, col Adopt., row Commits | Poisson model on counts |  | 79.0 |  |  |  |  |  | +0.32 ∗∗∗ | 0.32 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “Commits \| 79 \| 150 \| +0.32 ∗∗∗ \| +0.13 \| +0.41” |  |
| e37_sup1 | supporting | Table VIII, panel Monthly volume per developer, col +Mo. FE, row Commits | Poisson model on counts with month FE |  | 79.0 |  |  |  |  |  | +0.13 | 0.13 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Commits \| 79 \| 150 \| +0.32 ∗∗∗ \| +0.13 \| +0.41” |  |

*Why e37_main is the main estimate:* first column of the table reporting this outcome

### e38 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+lines/PR)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e38_main | main | Table VIII, panel Shape of a developer’s PRs, col Adopt., row log(1+lines/PR) | OLS on developer-month average |  | 4.78 |  |  |  |  |  | +0.28 ∗∗∗ | 0.28 | regression_coefficient | log points |  |  |  | *** |  | developer | p. 17 ✓ “log(1+lines/PR) \| 4.78 \| 5.28 \| +0.28 ∗∗∗ \| +0.11+ \| +0.67” |  |
| e38_sup1 | supporting | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row log(1+lines/PR) | OLS on developer-month average with month FE |  | 4.78 |  |  |  |  |  | +0.11+ | 0.11 | regression_coefficient | log points |  |  |  | + |  | developer | p. 17 ✓ “log(1+lines/PR) \| 4.78 \| 5.28 \| +0.28 ∗∗∗ \| +0.11+ \| +0.67” |  |

*Why e38_main is the main estimate:* first column of the table reporting this outcome

### e39 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+files/PR)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e39_main | main | Table VIII, panel Shape of a developer’s PRs, col Adopt., row log(1+files/PR) | OLS on developer-month average |  | 1.69 |  |  |  |  |  | +0.04 | 0.04 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “log(1+files/PR) \| 1.69 \| 1.75 \| +0.04 \| −0.00 \| +0.10” |  |
| e39_sup1 | supporting | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row log(1+files/PR) | OLS on developer-month average with month FE |  | 1.69 |  |  |  |  |  | −0.00 | 0.0 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “log(1+files/PR) \| 1.69 \| 1.75 \| +0.04 \| −0.00 \| +0.10” |  |

*Why e39_main is the main estimate:* first column of the table reporting this outcome

### e40 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+commits/PR)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e40_main | main | Table VIII, panel Shape of a developer’s PRs, col Adopt., row log(1+commits/PR) | OLS on developer-month average |  | 1.4 |  |  |  |  |  | +0.00 | 0.0 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “log(1+commits/PR) \| 1.40 \| 1.40 \| +0.00 \| +0.01 \| −0.02” |  |
| e40_sup1 | supporting | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row log(1+commits/PR) | OLS on developer-month average with month FE |  | 1.4 |  |  |  |  |  | +0.01 | 0.01 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “log(1+commits/PR) \| 1.40 \| 1.40 \| +0.00 \| +0.01 \| −0.02” |  |

*Why e40_main is the main estimate:* first column of the table reporting this outcome

### e41 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Share ≤ 10 lines

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e41_main | main | Table VIII, panel Shape of a developer’s PRs, col Adopt., row Share≤10lines | OLS on developer-month average share |  | 0.31 |  |  |  |  |  | −0.03 ∗∗∗ | -0.03 | regression_coefficient | share |  |  |  | *** |  | developer | p. 17 ✓ “Share≤10lines \| 0.31 \| 0.22 \| −0.03 ∗∗∗ \| −0.01 \| −0.11” |  |
| e41_sup1 | supporting | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row Share≤10lines | OLS on developer-month average share with month FE |  | 0.31 |  |  |  |  |  | −0.01 | -0.01 | regression_coefficient | share |  |  |  |  |  | developer | p. 17 ✓ “Share≤10lines \| 0.31 \| 0.22 \| −0.03 ∗∗∗ \| −0.01 \| −0.11” |  |

*Why e41_main is the main estimate:* first column of the table reporting this outcome

### e42 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Share ≥ 500 lines

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e42_main | main | Table VIII, panel Shape of a developer’s PRs, col Adopt., row Share≥500lines | OLS on developer-month average share |  | 0.1 |  |  |  |  |  | +0.01 | 0.01 | regression_coefficient | share |  |  |  |  |  | developer | p. 17 ✓ “Share≥500lines \| 0.10 \| 0.14 \| +0.01 \| −0.00 \| +0.05” |  |
| e42_sup1 | supporting | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row Share≥500lines | OLS on developer-month average share with month FE |  | 0.1 |  |  |  |  |  | −0.00 | 0.0 | regression_coefficient | share |  |  |  |  |  | developer | p. 17 ✓ “Share≥500lines \| 0.10 \| 0.14 \| +0.01 \| −0.00 \| +0.05” |  |

*Why e42_main is the main estimate:* first column of the table reporting this outcome

### e44 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Lines changed, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e44_table8_apr26 | main | Table VIII, panel Monthly volume per developer, col Apr 26 use, row Lines changed | Evaluated at April 2026 usage level |  | 5246 |  |  | 12505 |  |  | +0.81 | 0.81 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Lines changed \| 5,246 \| 12,505 \| +0.36 ∗∗∗ \| +0.06 \| +0.81” | p. 17 ✓ “Lines changed per developer-month also increased faster than PR counts (+0.81 versus +0.57 log points at April 2026 usage)” |

*Why e44_table8_apr26 is the main estimate:* The only estimate for this specific horizon

### e45 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Files changed, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e45_table8_apr26 | main | Table VIII, panel Monthly volume per developer, col Apr 26 use, row Files changed | Evaluated at April 2026 usage level |  | 120 |  |  | 244 |  |  | +0.58 | 0.58 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Files changed \| 120 \| 244 \| +0.29 ∗∗∗ \| +0.10 \| +0.58” |  |

*Why e45_table8_apr26 is the main estimate:* The only estimate for this specific horizon

### e46 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Commits, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e46_table8_apr26 | main | Table VIII, panel Monthly volume per developer, col Apr 26 use, row Commits | Evaluated at April 2026 usage level |  | 79 |  |  | 150 |  |  | +0.41 | 0.41 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Commits \| 79 \| 150 \| +0.32 ∗∗∗ \| +0.13 \| +0.41” |  |

*Why e46_table8_apr26 is the main estimate:* The only estimate for this specific horizon

### e47 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+lines/PR), at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e47_table8_apr26 | main | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row log(1+lines/PR) | Evaluated at April 2026 usage level, OLS on developer-month average |  | 4.78 |  |  | 5.28 |  |  | +0.67 | 0.67 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “log(1+lines/PR) \| 4.78 \| 5.28 \| +0.28 ∗∗∗ \| +0.11+ \| +0.67” |  |

*Why e47_table8_apr26 is the main estimate:* The only estimate for this specific horizon

### e48 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+files/PR), at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e48_table8_apr26 | main | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row log(1+files/PR) | Evaluated at April 2026 usage level, OLS on developer-month average |  | 1.69 |  |  | 1.75 |  |  | +0.10 | 0.1 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “log(1+files/PR) \| 1.69 \| 1.75 \| +0.04 \| −0.00 \| +0.10” |  |

*Why e48_table8_apr26 is the main estimate:* The only estimate for this specific horizon

### e49 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(1+commits/PR), at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e49_table8_apr26 | main | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row log(1+commits/PR) | Evaluated at April 2026 usage level, OLS on developer-month average |  | 1.4 |  |  | 1.4 |  |  | −0.02 | -0.02 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “log(1+commits/PR) \| 1.40 \| 1.40 \| +0.00 \| +0.01 \| −0.02” |  |

*Why e49_table8_apr26 is the main estimate:* The only estimate for this specific horizon

### e50 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Share ≤ 10 lines, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e50_table8_apr26 | main | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row Share≤10lines | Evaluated at April 2026 usage level, OLS on developer-month average |  | 0.31 |  |  | 0.22 |  |  | −0.11 | -0.11 | regression_coefficient | share |  |  |  |  |  | developer | p. 17 ✓ “Share≤10lines \| 0.31 \| 0.22 \| −0.03 ∗∗∗ \| −0.01 \| −0.11” |  |

*Why e50_table8_apr26 is the main estimate:* The only estimate for this specific horizon

### e51 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Share ≥ 500 lines, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e51_table8_apr26 | main | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row Share≥500lines | Evaluated at April 2026 usage level, OLS on developer-month average |  | 0.1 |  |  | 0.14 |  |  | +0.05 | 0.05 | regression_coefficient | share |  |  |  |  |  | developer | p. 17 ✓ “Share≥500lines \| 0.10 \| 0.14 \| +0.01 \| −0.00 \| +0.05” |  |

*Why e51_table8_apr26 is the main estimate:* The only estimate for this specific horizon

### e52 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Feature PRs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e52_table9_mo_fe | main | Table IX, col +Mo. FE, row Feature | Poisson model with developer and calendar-month fixed effects |  | 5.8 |  |  |  |  |  | +0.17** | 0.17 | regression_coefficient | log points |  |  |  | <0.01 |  | developer | p. 17 ✓ “Feature \| 5.8 \| +0.36 ∗∗∗ \| +0.17∗∗ \| +0.76(2.1×)” |  |
| e52_table9_adopt | supporting | Table IX, col Adopt., row Feature | Baseline TWFE Poisson model |  | 5.8 |  |  |  |  |  | +0.36*** | 0.36 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 17 ✓ “Feature \| 5.8 \| +0.36 ∗∗∗ \| +0.17∗∗ \| +0.76(2.1×)” |  |

*Why e52_table9_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e53 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Bug fix PRs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e53_table9_mo_fe | main | Table IX, col +Mo. FE, row Bug fix | Poisson model with developer and calendar-month fixed effects |  | 2.9 |  |  |  |  |  | +0.22** | 0.22 | regression_coefficient | log points |  |  |  | <0.01 |  | developer | p. 17 ✓ “Bug fix \| 2.9 \| +0.48 ∗∗∗ \| +0.22∗∗ \| +0.96(2.6×)” |  |
| e53_table9_adopt | supporting | Table IX, col Adopt., row Bug fix | Baseline TWFE Poisson model |  | 2.9 |  |  |  |  |  | +0.48*** | 0.48 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 17 ✓ “Bug fix \| 2.9 \| +0.48 ∗∗∗ \| +0.22∗∗ \| +0.96(2.6×)” |  |

*Why e53_table9_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e54 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Maintenance PRs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e54_table9_mo_fe | main | Table IX, col +Mo. FE, row Maintenance | Poisson model with developer and calendar-month fixed effects |  | 3.5 |  |  |  |  |  | +0.14* | 0.14 | regression_coefficient | log points |  |  |  | <0.05 |  | developer | p. 17 ✓ “Maintenance \| 3.5 \| +0.31 ∗∗∗ \| +0.14∗ \| +0.62(1.9×)” |  |
| e54_table9_adopt | supporting | Table IX, col Adopt., row Maintenance | Baseline TWFE Poisson model |  | 3.5 |  |  |  |  |  | +0.31*** | 0.31 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 17 ✓ “Maintenance \| 3.5 \| +0.31 ∗∗∗ \| +0.14∗ \| +0.62(1.9×)” |  |

*Why e54_table9_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e55 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Revert PRs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e55_table9_mo_fe | main | Table IX, col +Mo. FE, row Revert | Poisson model with developer and calendar-month fixed effects |  | 0.7 |  |  |  |  |  | +0.06 | 0.06 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Revert \| 0.7 \| +0.23 ∗∗ \| +0.06 \| +0.36(1.4×)” |  |
| e55_table9_adopt | supporting | Table IX, col Adopt., row Revert | Baseline TWFE Poisson model |  | 0.7 |  |  |  |  |  | +0.23** | 0.23 | regression_coefficient | log points |  |  |  | <0.01 |  | developer | p. 17 ✓ “Revert \| 0.7 \| +0.23 ∗∗ \| +0.06 \| +0.36(1.4×)” |  |

*Why e55_table9_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e56 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Other PRs

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e56_table9_mo_fe | main | Table IX, col +Mo. FE, row Other | Poisson model with developer and calendar-month fixed effects |  | 8.3 |  |  |  |  |  | +0.10* | 0.1 | regression_coefficient | log points |  |  |  | <0.05 |  | developer | p. 17 ✓ “Other \| 8.3 \| +0.19 ∗∗∗ \| +0.10∗ \| +0.21(1.2×)” |  |
| e56_table9_adopt | supporting | Table IX, col Adopt., row Other | Baseline TWFE Poisson model |  | 8.3 |  |  |  |  |  | +0.19*** | 0.19 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 17 ✓ “Other \| 8.3 \| +0.19 ∗∗∗ \| +0.10∗ \| +0.21(1.2×)” |  |

*Why e56_table9_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e57 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Feature PRs, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e57_table9_apr26 | main | Table IX, col Apr 26 use, row Feature | Evaluated at April 2026 usage level |  | 5.8 |  |  |  |  |  | +0.76(2.1×) | 0.76 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Feature \| 5.8 \| +0.36 ∗∗∗ \| +0.17∗∗ \| +0.76(2.1×)” | p. 7 ✓ “feature PRs per developer grow 2.1× and bug-fix PRs 2.6× at April 2026 usage” |

*Why e57_table9_apr26 is the main estimate:* The only estimate for this specific horizon

### e58 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Bug fix PRs, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e58_table9_apr26 | main | Table IX, col Apr 26 use, row Bug fix | Evaluated at April 2026 usage level |  | 2.9 |  |  |  |  |  | +0.96(2.6×) | 0.96 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Bug fix \| 2.9 \| +0.48 ∗∗∗ \| +0.22∗∗ \| +0.96(2.6×)” | p. 7 ✓ “feature PRs per developer grow 2.1× and bug-fix PRs 2.6× at April 2026 usage” |

*Why e58_table9_apr26 is the main estimate:* The only estimate for this specific horizon

### e59 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Maintenance PRs, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e59_table9_apr26 | main | Table IX, col Apr 26 use, row Maintenance | Evaluated at April 2026 usage level |  | 3.5 |  |  |  |  |  | +0.62(1.9×) | 0.62 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Maintenance \| 3.5 \| +0.31 ∗∗∗ \| +0.14∗ \| +0.62(1.9×)” |  |

*Why e59_table9_apr26 is the main estimate:* The only estimate for this specific horizon

### e60 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Revert PRs, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e60_table9_apr26 | main | Table IX, col Apr 26 use, row Revert | Evaluated at April 2026 usage level |  | 0.7 |  |  |  |  |  | +0.36(1.4×) | 0.36 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Revert \| 0.7 \| +0.23 ∗∗ \| +0.06 \| +0.36(1.4×)” |  |

*Why e60_table9_apr26 is the main estimate:* The only estimate for this specific horizon

### e61 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Other PRs, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e61_table9_apr26 | main | Table IX, col Apr 26 use, row Other | Evaluated at April 2026 usage level |  | 8.3 |  |  |  |  |  | +0.21(1.2×) | 0.21 | regression_coefficient | log points |  |  |  |  |  | developer | p. 17 ✓ “Other \| 8.3 \| +0.19 ∗∗∗ \| +0.10∗ \| +0.21(1.2×)” |  |

*Why e61_table9_apr26 is the main estimate:* The only estimate for this specific horizon

### e62 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Active days / month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e62_table10_mo_fe | main | Table X, col +Mo. FE, row Active days / month | Poisson model with developer and calendar-month fixed effects |  | 14.1 |  |  | 15.2 |  |  | +0.08*** | 0.08 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 18 ✓ “Active days / month \| 14.1 \| 15.2 \| +0.10 ∗∗∗ \| +0.08∗∗∗ \| +0.13” |  |
| e62_table10_adopt | supporting | Table X, col Adopt., row Active days / month | Baseline TWFE Poisson model |  | 14.1 |  |  | 15.2 |  |  | +0.10*** | 0.1 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 18 ✓ “Active days / month \| 14.1 \| 15.2 \| +0.10 ∗∗∗ \| +0.08∗∗∗ \| +0.13” |  |

*Why e62_table10_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e63 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Weekend days / month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e63_table10_mo_fe | main | Table X, col +Mo. FE, row Weekend days / month | Poisson model with developer and calendar-month fixed effects |  | 0.29 |  |  | 0.59 |  |  | +0.27** | 0.27 | regression_coefficient | log points |  |  |  | <0.01 |  | developer | p. 18 ✓ “Weekend days / month \| 0.29 \| 0.59 \| +0.47 ∗∗∗ \| +0.27∗∗ \| +0.64” |  |
| e63_table10_adopt | supporting | Table X, col Adopt., row Weekend days / month | Baseline TWFE Poisson model |  | 0.29 |  |  | 0.59 |  |  | +0.47*** | 0.47 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 18 ✓ “Weekend days / month \| 0.29 \| 0.59 \| +0.47 ∗∗∗ \| +0.27∗∗ \| +0.64” |  |

*Why e63_table10_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e64 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Off-hours share

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e64_table10_mo_fe | main | Table X, col +Mo. FE, row Off-hours share | OLS model with developer and calendar-month fixed effects |  | 0.07 |  |  | 0.11 |  |  | +0.02*** | 0.02 | regression_coefficient | share |  |  |  | <0.001 |  | developer | p. 18 ✓ “Off-hours share \| 0.07 \| 0.11 \| +0.02 ∗∗∗ \| +0.02∗∗∗ \| +0.03” |  |
| e64_table10_adopt | supporting | Table X, col Adopt., row Off-hours share | Baseline TWFE OLS model |  | 0.07 |  |  | 0.11 |  |  | +0.02*** | 0.02 | regression_coefficient | share |  |  |  | <0.001 |  | developer | p. 18 ✓ “Off-hours share \| 0.07 \| 0.11 \| +0.02 ∗∗∗ \| +0.02∗∗∗ \| +0.03” |  |

*Why e64_table10_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e65 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Daily span, hours

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e65_table10_mo_fe | main | Table X, col +Mo. FE, row Daily span, hours | OLS model with developer and calendar-month fixed effects |  | 4.7 |  |  | 5.6 |  |  | +0.34*** | 0.34 | regression_coefficient | hours |  |  |  | <0.001 |  | developer | p. 18 ✓ “Daily span, hours \| 4.7 \| 5.6 \| +0.63 ∗∗∗ \| +0.34∗∗∗ \| +1.10” |  |
| e65_table10_adopt | supporting | Table X, col Adopt., row Daily span, hours | Baseline TWFE OLS model |  | 4.7 |  |  | 5.6 |  |  | +0.63*** | 0.63 | regression_coefficient | hours |  |  |  | <0.001 |  | developer | p. 18 ✓ “Daily span, hours \| 4.7 \| 5.6 \| +0.63 ∗∗∗ \| +0.34∗∗∗ \| +1.10” |  |

*Why e65_table10_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e66 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on PRs / active day (offset)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e66_table10_mo_fe | main | Table X, col +Mo. FE, row PRs / active day (offset) | Poisson model with developer and calendar-month fixed effects, offset for active days |  | 1.4 |  |  | 2.5 |  |  | +0.08* | 0.08 | regression_coefficient | log points |  |  |  | <0.05 |  | developer | p. 18 ✓ “PRs / active day (offset) \| 1.4 \| 2.5 \| +0.23 ∗∗∗ \| +0.08∗ \| +0.46” |  |
| e66_table10_adopt | supporting | Table X, col Adopt., row PRs / active day (offset) | Baseline TWFE Poisson model with offset for active days |  | 1.4 |  |  | 2.5 |  |  | +0.23*** | 0.23 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 18 ✓ “PRs / active day (offset) \| 1.4 \| 2.5 \| +0.23 ∗∗∗ \| +0.08∗ \| +0.46” |  |

*Why e66_table10_mo_fe is the main estimate:* Preferred model with calendar-month fixed effects

### e67 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Active days / month, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e67_table10_apr26 | main | Table X, col Apr 26 use, row Active days / month | Evaluated at April 2026 usage level |  | 14.1 |  |  | 15.2 |  |  | +0.13 | 0.13 | regression_coefficient | log points |  |  |  |  |  | developer | p. 18 ✓ “Active days / month \| 14.1 \| 15.2 \| +0.10 ∗∗∗ \| +0.08∗∗∗ \| +0.13” |  |

*Why e67_table10_apr26 is the main estimate:* The only estimate for this specific horizon

### e68 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Weekend days / month, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e68_table10_apr26 | main | Table X, col Apr 26 use, row Weekend days / month | Evaluated at April 2026 usage level |  | 0.29 |  |  | 0.59 |  |  | +0.64 | 0.64 | regression_coefficient | log points |  |  |  |  |  | developer | p. 18 ✓ “Weekend days / month \| 0.29 \| 0.59 \| +0.47 ∗∗∗ \| +0.27∗∗ \| +0.64” |  |

*Why e68_table10_apr26 is the main estimate:* The only estimate for this specific horizon

### e69 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Off-hours share, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e69_table10_apr26 | main | Table X, col Apr 26 use, row Off-hours share | Evaluated at April 2026 usage level |  | 0.07 |  |  | 0.11 |  |  | +0.03 | 0.03 | regression_coefficient | share |  |  |  |  |  | developer | p. 18 ✓ “Off-hours share \| 0.07 \| 0.11 \| +0.02 ∗∗∗ \| +0.02∗∗∗ \| +0.03” |  |

*Why e69_table10_apr26 is the main estimate:* The only estimate for this specific horizon

### e70 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Daily span, hours, at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e70_table10_apr26 | main | Table X, col Apr 26 use, row Daily span, hours | Evaluated at April 2026 usage level |  | 4.7 |  |  | 5.6 |  |  | +1.10 | 1.1 | regression_coefficient | hours |  |  |  |  |  | developer | p. 18 ✓ “Daily span, hours \| 4.7 \| 5.6 \| +0.63 ∗∗∗ \| +0.34∗∗∗ \| +1.10” |  |

*Why e70_table10_apr26 is the main estimate:* The only estimate for this specific horizon

### e71 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on PRs / active day (offset), at April 2026 usage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e71_table10_apr26 | main | Table X, col Apr 26 use, row PRs / active day (offset) | Evaluated at April 2026 usage level |  | 1.4 |  |  | 2.5 |  |  | +0.46 | 0.46 | regression_coefficient | log points |  |  |  |  |  | developer | p. 18 ✓ “PRs / active day (offset) \| 1.4 \| 2.5 \| +0.23 ∗∗∗ \| +0.08∗ \| +0.46” |  |

*Why e71_table10_apr26 is the main estimate:* The only estimate for this specific horizon

### e72 — In Regular software engineering work, Higher accumulated AI use versus Lower accumulated AI use on log(Monthly PRs)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e72_table2 | main | Table II, col Coefficient, row Accumulated use (β) | Within-developer accumulated use |  |  |  |  |  |  |  | +0.041*** | 0.041 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 7 ✓ “Accumulated use (β) \| +0.041 ∗∗∗ \| +0.45” |  |
| e72_table11_releases | robustness | Table XI, col Releases, row Accumulated use (β) | Controlling for model releases |  |  |  |  |  |  |  | +0.039*** | 0.039 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 19 ✓ “Accumulated use (β) \| +0.039 ∗∗∗ \| +0.041∗∗∗” | p. 8 ✓ “In Eq. 2, the gain from accumulated use is positive and significant (β = +0.039, p < 0.001)” |
| e72_table11_month_fe | robustness | Table XI, col + Month-of-year FE, row Accumulated use (β) | Controlling for model releases and seasonality |  |  |  |  |  |  |  | +0.041*** | 0.041 | regression_coefficient | log points |  |  |  | <0.001 |  | developer | p. 19 ✓ “Accumulated use (β) \| +0.039 ∗∗∗ \| +0.041∗∗∗” |  |

*Why e72_table2 is the main estimate:* Main decomposition estimate for accumulated use highlighted in the text

### e73 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Heavy

*No estimate mapped.*

### e74 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Average

*No estimate mapped.*

### e75 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), for Light

*No estimate mapped.*

### e76 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Substantive reviews / month

*No estimate mapped.*

### e78 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on Review activity

*No estimate mapped.*

### e80 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), at 3 months post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e80_text | main | text | Event study traced month by month |  |  |  |  |  |  |  | 1.51× | 1.51 | ratio | ratio |  |  |  |  |  | developer | p. 7 ✓ “Traced month by month in the event study, the adoption effect rises from 1.51× at three months to 1.55× at six and 1.99× at nine (Suppl. Figure 14).” |  |

*Why e80_text is the main estimate:* The only estimate for this specific horizon

### e81 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), at 6 months post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e81_text | main | text | Event study traced month by month |  |  |  |  |  |  |  | 1.55× | 1.55 | ratio | ratio |  |  |  |  |  | developer | p. 7 ✓ “Traced month by month in the event study, the adoption effect rises from 1.51× at three months to 1.55× at six and 1.99× at nine (Suppl. Figure 14).” |  |

*Why e81_text is the main estimate:* The only estimate for this specific horizon

### e82 — In Regular software engineering work, AI Adopted versus Pre-adoption baseline on log(Monthly PRs), at 9 months post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e82_text | main | text | Event study traced month by month |  |  |  |  |  |  |  | 1.99× | 1.99 | ratio | ratio |  |  |  |  |  | developer | p. 7 ✓ “Traced month by month in the event study, the adoption effect rises from 1.51× at three months to 1.55× at six and 1.99× at nine (Suppl. Figure 14).” |  |

*Why e82_text is the main estimate:* The only estimate for this specific horizon

### e83 — In Regular software engineering work, AI-authored PRs versus Other PRs on Follow-up fix PR within 7 days

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e83_text | main | text | Linear probability model comparing AI-labeled with other PRs within author and month, controlling for size |  | 45.5 |  |  |  |  |  | 5.3 | 5.3 | regression_coefficient | percentage points |  |  |  |  |  |  | p. 18 ✓ “AI-labeled PRs are followed by a fix 5.3 percentage points more often within 7 days (base rate 45.5%) but also by a feature PR 4.8 points more often (base 58.0%).” |  |

*Why e83_text is the main estimate:* The only estimate reported for this estimand

### e84 — In Regular software engineering work, AI-authored PRs versus Other PRs on Follow-up fix PR within 14 days

*No estimate mapped.*

### e85 — In Regular software engineering work, AI-authored PRs versus Other PRs on Follow-up feature PR within 7 days

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e85_text | main | text | Linear probability model comparing AI-labeled with other PRs within author and month, controlling for size |  | 58.0 |  |  |  |  |  | 4.8 | 4.8 | regression_coefficient | percentage points |  |  |  |  |  |  | p. 18 ✓ “AI-labeled PRs are followed by a fix 5.3 percentage points more often within 7 days (base rate 45.5%) but also by a feature PR 4.8 points more often (base 58.0%).” |  |

*Why e85_text is the main estimate:* The only estimate reported for this estimand

### e86 — In Regular software engineering work, AI-authored PRs versus Other PRs on Follow-up feature PR within 14 days

*No estimate mapped.*

### Estimands without a number

- e73: Figure 5 plots the effect for heavy users but prints no numerical values for the estimates.
- e74: Figure 5 plots the effect for average users but prints no numerical values for the estimates.
- e75: Figure 5 plots the effect for light users but prints no numerical values for the estimates.
- e76: Figure 7 inset plots the within-developer event study but prints no numerical values for the estimates.
- e78: Figure 7 inset plots the within-developer event study but prints no numerical values for the estimates.
- e84: The text prints the difference-in-differences (0.6 points) between fix and feature PRs at 14 days, but does not print the raw effect for fix PRs alone.
- e86: The text prints the difference-in-differences (0.6 points) between fix and feature PRs at 14 days, but does not print the raw effect for feature PRs alone.

### Effect estimates in the exhibits that belong to no estimand

- Table I, column Post Mandate: Residual effect of the mandate date itself
- Table II, row Residual mandate (θ): Residual effect of the mandate date itself
- Table XI, rows Sonnet 4.5, Opus 4.5, 4.6 generation, Post mandate, Placebo: Model capability releases and calendar drift

*Pass c was asked in 2 request(s) of 40, 41 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "observational" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 1 ✓) |
| experimental_design | "within_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["private_admin_data", "ai_usage_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 1 ✓) |
| period_start_month | 1 |
| period_end_year | 2026 (p. 1 ✓) |
| period_end_month | 4 |
| sample_size | 564 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Observational study of a company-wide AI mandate utilizing internal developer PR logs and AI tool telemetry." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Regular software engineering work" |
| task_label | "programming" (p. 1 ✗) |
| soc_major_group | "15" (p. 3 ✓) |
| task_structure | "open_ended" (p. 1 ✗) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Measures developers' everyday tasks including pull request throughput, sizes, and review cycles." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-adoption baseline" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 1 ✓) |
| sample_population | "developers with at least three active months" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 564 (p. 14 ✓) |
| arm_description | "Months before a developer starts using AI tools" (p. 1 ✓) |
| arm_notes | "Used in the staggered difference-in-differences design as the own baseline for each developer." |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Adopted" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "adopters" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 451 (p. 14 ✓) |
| arm_description | "Developer has started using AI coding tools (Cursor or Claude Code)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Cursor or Claude Code" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Other PRs" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "Pull requests (non-bot)" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Pull requests without the created-by-ai label" (p. 9 ✓) |
| arm_notes | "Correlational comparison at the PR level." |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "AI-authored PRs" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Pull requests (non-bot)" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Pull requests with the created-by-ai label" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Cursor or Claude Code" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Lower accumulated AI use" |
| is_baseline | true |
| control_type | "other" (p. 6 ✓) |
| sample_population | "average and light users" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Lower cumulative lines written by AI tools" (p. 6 ✓) |
| arm_notes | "Comparisons made between high versus lower intensity usage." |
| ai_model | "Cursor or Claude Code" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "observed_usage" (p. 7 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Higher accumulated AI use" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "heavy users (top usage quartile)" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Higher cumulative lines written by AI tools" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Cursor or Claude Code" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "observed_usage" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 187 result row(s) (74 reference-arm rows, 148 marked main). Quotes found: 387/389.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | log(Monthly PRs) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I, col AI Adopted, row log(Monthly PRs) |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | main | ✓ |  |  |  | +0.354 ∗∗∗ |  | *** | Table I, col AI Adopted, row log(Monthly PRs) |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.354 ∗∗∗ |  | *** | Table VII, col TWFE, row log(PRs) |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | supporting |  |  |  |  | +0.201∗∗∗ |  | *** | Table VII, col +Mo. FE, row log(PRs) |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.369∗∗∗ |  | *** | Table VII, col Drop never, row log(PRs) |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.162 |  |  | Table VII, col C&S, row log(PRs) |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.132 + |  | + | Table VII, col Borusyak, row log(PRs) |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.31 ∗∗∗ |  | *** | Table VIII, panel Monthly volume per developer, col Adopt., row PRs |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.14∗∗∗ |  | *** | Table VIII, panel Monthly volume per developer, col +Mo. FE, row PRs |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.31 ∗∗∗ |  | *** | Table IX, col Adopt., row All PRs |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.14∗∗∗ |  | *** | Table IX, col +Mo. FE, row All PRs |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.31 ∗∗∗ |  | *** | Table X, col Adopt., row PRs / month |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.14∗∗∗ |  | *** | Table X, col +Mo. FE, row PRs / month |
| T1 | T1 | C | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.143 ∗∗∗ |  | *** | Table II, col Coefficient, row Adoption jump (β 1) |
| T1 | C |  | log(1+Avg PR Size) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I, col AI Adopted, row log(1+Avg PR Size) |
| T1 | T1 | C | log(1+Avg PR Size) | full sample |  | main | ✓ |  |  |  | +0.317 ∗∗∗ |  | *** | Table I, col AI Adopted, row log(1+Avg PR Size) |
| T1 | C |  | log(1+Avg Review Time) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I, col AI Adopted, row log(1+Avg Review Time) |
| T1 | T1 | C | log(1+Avg Review Time) | full sample |  | main | ✓ |  |  |  | +0.111 ∗ |  | * | Table I, col AI Adopted, row log(1+Avg Review Time) |
| T1 | C |  | log(1+Avg Review Comments) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I, col AI Adopted, row log(1+Avg Review Comments) |
| T1 | T1 | C | log(1+Avg Review Comments) | full sample |  | main | ✓ |  |  |  | +0.037 + |  | + | Table I, col AI Adopted, row log(1+Avg Review Comments) |
| T1 | C |  | Merge Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I, col AI Adopted, row Merge Rate |
| T1 | T1 | C | Merge Rate | full sample |  | main | ✓ |  |  |  | +0.006 |  |  | Table I, col AI Adopted, row Merge Rate |
| T1 | C |  | Revert Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table I, col AI Adopted, row Revert Rate |
| T1 | T1 | C | Revert Rate | full sample |  | main | ✓ |  |  |  | −0.004 + |  | + | Table I, col AI Adopted, row Revert Rate |
| T1 | C |  | log(Monthly PRs) | full sample | April 2026 usage | reference | ✓ |  |  |  |  |  |  | Table II, col Contribution (log pts), row Total (within-developer change) |
| T1 | T1 | C | log(Monthly PRs) | full sample | April 2026 usage | main | ✓ |  |  |  | +0.54 |  |  | Table II, col Contribution (log pts), row Total (within-developer change) |
| T1 | T1 | C | log(Monthly PRs) | full sample | April 2026 usage | robustness |  |  |  |  | +0.57 |  |  | Table VIII, panel Monthly volume per developer, col Apr 26 use, row PRs |
| T1 | T1 | C | log(Monthly PRs) | full sample | April 2026 usage | robustness |  |  |  |  | +0.58(1.8×) |  |  | Table IX, col Apr 26 use, row All PRs |
| T1 | T1 | C | log(Monthly PRs) | full sample | April 2026 usage | robustness |  |  |  |  | +0.57 |  |  | Table X, col Apr 26 use, row PRs / month |
| T1 | C |  | log(Monthly PRs) | IC |  | reference | ✓ |  |  |  |  |  |  | Table III, panel Seniority tier, col AI Adopted, row IC |
| T1 | T1 | C | log(Monthly PRs) | IC |  | main | ✓ |  |  |  | +0.235 ∗∗∗ |  | *** | Table III, panel Seniority tier, col AI Adopted, row IC |
| T1 | C |  | log(Monthly PRs) | Senior |  | reference | ✓ |  |  |  |  |  |  | Table III, panel Seniority tier, col AI Adopted, row Senior |
| T1 | T1 | C | log(Monthly PRs) | Senior |  | main | ✓ |  |  |  | +0.352 ∗∗∗ |  | *** | Table III, panel Seniority tier, col AI Adopted, row Senior |
| T1 | C |  | log(Monthly PRs) | Staff |  | reference | ✓ |  |  |  |  |  |  | Table III, panel Seniority tier, col AI Adopted, row Staff |
| T1 | T1 | C | log(Monthly PRs) | Staff |  | main | ✓ |  |  |  | +0.330 ∗∗∗ |  | *** | Table III, panel Seniority tier, col AI Adopted, row Staff |
| T1 | C |  | log(Monthly PRs) | Principal |  | reference | ✓ |  |  |  |  |  |  | Table III, panel Seniority tier, col AI Adopted, row Principal |
| T1 | T1 | C | log(Monthly PRs) | Principal |  | main | ✓ |  |  |  | +0.323 + |  | + | Table III, panel Seniority tier, col AI Adopted, row Principal |
| T1 | C |  | log(Monthly PRs) | Management |  | reference | ✓ |  |  |  |  |  |  | Table III, panel Seniority tier, col AI Adopted, row Management |
| T1 | T1 | C | log(Monthly PRs) | Management |  | main | ✓ |  |  |  | +0.619 ∗∗∗ |  | *** | Table III, panel Seniority tier, col AI Adopted, row Management |
| T1 | C |  | log(Monthly PRs) | Pre-2022 (legacy) |  | reference | ✓ |  |  |  |  |  |  | Table III, panel Repository cohort, col AI Adopted, row Pre-2022 (legacy) |
| T1 | T1 | C | log(Monthly PRs) | Pre-2022 (legacy) |  | main | ✓ |  |  |  | +0.117 |  |  | Table III, panel Repository cohort, col AI Adopted, row Pre-2022 (legacy) |
| T1 | C |  | log(Monthly PRs) | 2022+ (newer) |  | reference | ✓ |  |  |  |  |  |  | Table III, panel Repository cohort, col AI Adopted, row 2022+ (newer) |
| T1 | T1 | C | log(Monthly PRs) | 2022+ (newer) |  | main | ✓ |  |  |  | +0.364 ∗∗∗ |  | *** | Table III, panel Repository cohort, col AI Adopted, row 2022+ (newer) |
| T1 | C2 |  | P(merged) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, panel Quality (linear probability), col Pooled, row P(merged) |
| T1 | T2 | C2 | P(merged) | full sample |  | main | ✓ |  |  |  | +0.006 |  |  | Table IV, panel Quality (linear probability), col Pooled, row P(merged) |
| T1 | C2 |  | P(is a revert) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, panel Quality (linear probability), col Pooled, row P(is a revert) |
| T1 | T2 | C2 | P(is a revert) | full sample |  | main | ✓ |  |  |  | −0.059 ∗∗∗ |  | *** | Table IV, panel Quality (linear probability), col Pooled, row P(is a revert) |
| T1 | C2 |  | log(1+Comments) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Pooled, row log(1+Comments) |
| T1 | T2 | C2 | log(1+Comments) | full sample |  | main | ✓ |  |  |  | +0.073 ∗∗∗ |  | *** | Table IV, panel Review process, col Pooled, row log(1+Comments) |
| T1 | C2 |  | log(1+Review Lead) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Pooled, row log(1+Review Lead) |
| T1 | T2 | C2 | log(1+Review Lead) | full sample |  | main | ✓ |  |  |  | +0.140 ∗∗∗ |  | *** | Table IV, panel Review process, col Pooled, row log(1+Review Lead) |
| T1 | T2 | C2 | log(1+Review Lead) | full sample |  | supporting |  |  |  |  | +0.140 ∗∗∗ |  | *** | Table VI, col Pooled, row log(1+Review Lead) |
| T1 | C2 |  | log(1+Total Cycle) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Pooled, row log(1+Total Cycle) |
| T1 | T2 | C2 | log(1+Total Cycle) | full sample |  | main | ✓ |  |  |  | +0.154 ∗∗∗ |  | *** | Table IV, panel Review process, col Pooled, row log(1+Total Cycle) |
| T1 | T2 | C2 | log(1+Total Cycle) | full sample |  | supporting |  |  |  |  | +0.154 ∗∗∗ |  | *** | Table VI, col Pooled, row log(1+Total Cycle) |
| T1 | C2 |  | Review Rounds (Poisson) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Pooled, row Review Rounds (Poisson) |
| T1 | T2 | C2 | Review Rounds (Poisson) | full sample |  | main | ✓ |  |  |  | −0.014 |  |  | Table IV, panel Review process, col Pooled, row Review Rounds (Poisson) |
| T1 | C2 |  | Human Review Coverage (LPM) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Pooled, row Human Review Coverage (LPM) |
| T1 | T2 | C2 | Human Review Coverage (LPM) | full sample |  | main | ✓ |  |  |  | −0.016 |  |  | Table IV, panel Review process, col Pooled, row Human Review Coverage (LPM) |
| T1 | C2 |  | P(merged) | full sample | Post-mandate | reference | ✓ |  |  |  |  |  |  | Table IV, panel Quality (linear probability), col Post-mandate, row P(merged) |
| T1 | T2 | C2 | P(merged) | full sample | Post-mandate | main | ✓ |  |  |  | +0.011 + |  | + | Table IV, panel Quality (linear probability), col Post-mandate, row P(merged) |
| T1 | C2 |  | P(is a revert) | full sample | Post-mandate | reference | ✓ |  |  |  |  |  |  | Table IV, panel Quality (linear probability), col Post-mandate, row P(is a revert) |
| T1 | T2 | C2 | P(is a revert) | full sample | Post-mandate | main | ✓ |  |  |  | −0.067∗∗∗ |  | *** | Table IV, panel Quality (linear probability), col Post-mandate, row P(is a revert) |
| T1 | C2 |  | log(1+Comments) | full sample | Post-mandate | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Post-mandate, row log(1+Comments) |
| T1 | T2 | C2 | log(1+Comments) | full sample | Post-mandate | main | ✓ |  |  |  | +0.083∗∗∗ |  | *** | Table IV, panel Review process, col Post-mandate, row log(1+Comments) |
| T1 | C2 |  | log(1+Review Lead) | full sample | Post-mandate | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Post-mandate, row log(1+Review Lead) |
| T1 | T2 | C2 | log(1+Review Lead) | full sample | Post-mandate | main | ✓ |  |  |  | +0.181∗∗∗ |  | *** | Table IV, panel Review process, col Post-mandate, row log(1+Review Lead) |
| T1 | T2 | C2 | log(1+Review Lead) | full sample | Post-mandate | supporting |  |  |  |  | +0.181∗∗∗ |  | *** | Table VI, col Post-mandate, row log(1+Review Lead) |
| T1 | C2 |  | log(1+Total Cycle) | full sample | Post-mandate | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Post-mandate, row log(1+Total Cycle) |
| T1 | T2 | C2 | log(1+Total Cycle) | full sample | Post-mandate | main | ✓ |  |  |  | +0.202∗∗∗ |  | *** | Table IV, panel Review process, col Post-mandate, row log(1+Total Cycle) |
| T1 | T2 | C2 | log(1+Total Cycle) | full sample | Post-mandate | supporting |  |  |  |  | +0.202∗∗∗ |  | *** | Table VI, col Post-mandate, row log(1+Total Cycle) |
| T1 | C2 |  | Review Rounds (Poisson) | full sample | Post-mandate | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Post-mandate, row Review Rounds (Poisson) |
| T1 | T2 | C2 | Review Rounds (Poisson) | full sample | Post-mandate | main | ✓ |  |  |  | −0.007 |  |  | Table IV, panel Review process, col Post-mandate, row Review Rounds (Poisson) |
| T1 | C2 |  | Human Review Coverage (LPM) | full sample | Post-mandate | reference | ✓ |  |  |  |  |  |  | Table IV, panel Review process, col Post-mandate, row Human Review Coverage (LPM) |
| T1 | T2 | C2 | Human Review Coverage (LPM) | full sample | Post-mandate | main | ✓ |  |  |  | −0.002 |  |  | Table IV, panel Review process, col Post-mandate, row Human Review Coverage (LPM) |
| T1 | C2 |  | log(1+Coding Lead) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table VI, col Pooled, row log(1+Coding Lead) |
| T1 | T2 | C2 | log(1+Coding Lead) | full sample |  | main | ✓ |  |  |  | −0.042 ∗∗ |  | ** | Table VI, col Pooled, row log(1+Coding Lead) |
| T1 | C2 |  | log(1+Pickup) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table VI, col Pooled, row log(1+Pickup) |
| T1 | T2 | C2 | log(1+Pickup) | full sample |  | main | ✓ |  |  |  | +0.112 ∗∗∗ |  | *** | Table VI, col Pooled, row log(1+Pickup) |
| T1 | C2 |  | log(1+Coding Lead) | full sample | Post-mandate | reference | ✓ |  |  |  |  |  |  | Table VI, col Post-mandate, row log(1+Coding Lead) |
| T1 | T2 | C2 | log(1+Coding Lead) | full sample | Post-mandate | main | ✓ |  |  |  | −0.028∗ |  | * | Table VI, col Post-mandate, row log(1+Coding Lead) |
| T1 | C2 |  | log(1+Pickup) | full sample | Post-mandate | reference | ✓ |  |  |  |  |  |  | Table VI, col Post-mandate, row log(1+Pickup) |
| T1 | T2 | C2 | log(1+Pickup) | full sample | Post-mandate | main | ✓ |  |  |  | +0.139∗∗∗ |  | *** | Table VI, col Post-mandate, row log(1+Pickup) |
| T1 | C |  | Lines changed | full sample |  | reference | ✓ |  | 5246.0 |  |  |  |  | Table VIII, panel Monthly volume per developer, col Adopt., row Lines changed |
| T1 | T1 | C | Lines changed | full sample |  | main | ✓ |  |  |  | +0.36 ∗∗∗ |  | *** | Table VIII, panel Monthly volume per developer, col Adopt., row Lines changed |
| T1 | T1 | C | Lines changed | full sample |  | supporting |  |  |  |  | +0.06 |  |  | Table VIII, panel Monthly volume per developer, col +Mo. FE, row Lines changed |
| T1 | C |  | Files changed | full sample |  | reference | ✓ |  | 120.0 |  |  |  |  | Table VIII, panel Monthly volume per developer, col Adopt., row Files changed |
| T1 | T1 | C | Files changed | full sample |  | main | ✓ |  |  |  | +0.29 ∗∗∗ |  | *** | Table VIII, panel Monthly volume per developer, col Adopt., row Files changed |
| T1 | T1 | C | Files changed | full sample |  | supporting |  |  |  |  | +0.10 |  |  | Table VIII, panel Monthly volume per developer, col +Mo. FE, row Files changed |
| T1 | C |  | Commits | full sample |  | reference | ✓ |  | 79.0 |  |  |  |  | Table VIII, panel Monthly volume per developer, col Adopt., row Commits |
| T1 | T1 | C | Commits | full sample |  | main | ✓ |  |  |  | +0.32 ∗∗∗ |  | *** | Table VIII, panel Monthly volume per developer, col Adopt., row Commits |
| T1 | T1 | C | Commits | full sample |  | supporting |  |  |  |  | +0.13 |  |  | Table VIII, panel Monthly volume per developer, col +Mo. FE, row Commits |
| T1 | C |  | log(1+lines/PR) | full sample |  | reference | ✓ |  | 4.78 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Adopt., row log(1+lines/PR) |
| T1 | T1 | C | log(1+lines/PR) | full sample |  | main | ✓ |  |  |  | +0.28 ∗∗∗ |  | *** | Table VIII, panel Shape of a developer’s PRs, col Adopt., row log(1+lines/PR) |
| T1 | T1 | C | log(1+lines/PR) | full sample |  | supporting |  |  |  |  | +0.11+ |  | + | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row log(1+lines/PR) |
| T1 | C |  | log(1+files/PR) | full sample |  | reference | ✓ |  | 1.69 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Adopt., row log(1+files/PR) |
| T1 | T1 | C | log(1+files/PR) | full sample |  | main | ✓ |  |  |  | +0.04 |  |  | Table VIII, panel Shape of a developer’s PRs, col Adopt., row log(1+files/PR) |
| T1 | T1 | C | log(1+files/PR) | full sample |  | supporting |  |  |  |  | −0.00 |  |  | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row log(1+files/PR) |
| T1 | C |  | log(1+commits/PR) | full sample |  | reference | ✓ |  | 1.4 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Adopt., row log(1+commits/PR) |
| T1 | T1 | C | log(1+commits/PR) | full sample |  | main | ✓ |  |  |  | +0.00 |  |  | Table VIII, panel Shape of a developer’s PRs, col Adopt., row log(1+commits/PR) |
| T1 | T1 | C | log(1+commits/PR) | full sample |  | supporting |  |  |  |  | +0.01 |  |  | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row log(1+commits/PR) |
| T1 | C |  | Share ≤ 10 lines | full sample |  | reference | ✓ |  | 0.31 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Adopt., row Share≤10lines |
| T1 | T1 | C | Share ≤ 10 lines | full sample |  | main | ✓ |  |  |  | −0.03 ∗∗∗ |  | *** | Table VIII, panel Shape of a developer’s PRs, col Adopt., row Share≤10lines |
| T1 | T1 | C | Share ≤ 10 lines | full sample |  | supporting |  |  |  |  | −0.01 |  |  | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row Share≤10lines |
| T1 | C |  | Share ≥ 500 lines | full sample |  | reference | ✓ |  | 0.1 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Adopt., row Share≥500lines |
| T1 | T1 | C | Share ≥ 500 lines | full sample |  | main | ✓ |  |  |  | +0.01 |  |  | Table VIII, panel Shape of a developer’s PRs, col Adopt., row Share≥500lines |
| T1 | T1 | C | Share ≥ 500 lines | full sample |  | supporting |  |  |  |  | −0.00 |  |  | Table VIII, panel Shape of a developer’s PRs, col +Mo. FE, row Share≥500lines |
| T1 | C |  | Lines changed | full sample | April 2026 usage | reference | ✓ |  | 5246 |  |  |  |  | Table VIII, panel Monthly volume per developer, col Apr 26 use, row Lines changed |
| T1 | T1 | C | Lines changed | full sample | April 2026 usage | main | ✓ |  | 12505 |  | +0.81 |  |  | Table VIII, panel Monthly volume per developer, col Apr 26 use, row Lines changed |
| T1 | C |  | Files changed | full sample | April 2026 usage | reference | ✓ |  | 120 |  |  |  |  | Table VIII, panel Monthly volume per developer, col Apr 26 use, row Files changed |
| T1 | T1 | C | Files changed | full sample | April 2026 usage | main | ✓ |  | 244 |  | +0.58 |  |  | Table VIII, panel Monthly volume per developer, col Apr 26 use, row Files changed |
| T1 | C |  | Commits | full sample | April 2026 usage | reference | ✓ |  | 79 |  |  |  |  | Table VIII, panel Monthly volume per developer, col Apr 26 use, row Commits |
| T1 | T1 | C | Commits | full sample | April 2026 usage | main | ✓ |  | 150 |  | +0.41 |  |  | Table VIII, panel Monthly volume per developer, col Apr 26 use, row Commits |
| T1 | C |  | log(1+lines/PR) | full sample | April 2026 usage | reference | ✓ |  | 4.78 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row log(1+lines/PR) |
| T1 | T1 | C | log(1+lines/PR) | full sample | April 2026 usage | main | ✓ |  | 5.28 |  | +0.67 |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row log(1+lines/PR) |
| T1 | C |  | log(1+files/PR) | full sample | April 2026 usage | reference | ✓ |  | 1.69 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row log(1+files/PR) |
| T1 | T1 | C | log(1+files/PR) | full sample | April 2026 usage | main | ✓ |  | 1.75 |  | +0.10 |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row log(1+files/PR) |
| T1 | C |  | log(1+commits/PR) | full sample | April 2026 usage | reference | ✓ |  | 1.4 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row log(1+commits/PR) |
| T1 | T1 | C | log(1+commits/PR) | full sample | April 2026 usage | main | ✓ |  | 1.4 |  | −0.02 |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row log(1+commits/PR) |
| T1 | C |  | Share ≤ 10 lines | full sample | April 2026 usage | reference | ✓ |  | 0.31 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row Share≤10lines |
| T1 | T1 | C | Share ≤ 10 lines | full sample | April 2026 usage | main | ✓ |  | 0.22 |  | −0.11 |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row Share≤10lines |
| T1 | C |  | Share ≥ 500 lines | full sample | April 2026 usage | reference | ✓ |  | 0.1 |  |  |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row Share≥500lines |
| T1 | T1 | C | Share ≥ 500 lines | full sample | April 2026 usage | main | ✓ |  | 0.14 |  | +0.05 |  |  | Table VIII, panel Shape of a developer’s PRs, col Apr 26 use, row Share≥500lines |
| T1 | C |  | Feature PRs | full sample |  | reference | ✓ |  | 5.8 |  |  |  |  | Table IX, col +Mo. FE, row Feature |
| T1 | T1 | C | Feature PRs | full sample |  | main | ✓ |  |  |  | +0.17** |  | <0.01 | Table IX, col +Mo. FE, row Feature |
| T1 | T1 | C | Feature PRs | full sample |  | supporting |  |  |  |  | +0.36*** |  | <0.001 | Table IX, col Adopt., row Feature |
| T1 | C |  | Bug fix PRs | full sample |  | reference | ✓ |  | 2.9 |  |  |  |  | Table IX, col +Mo. FE, row Bug fix |
| T1 | T1 | C | Bug fix PRs | full sample |  | main | ✓ |  |  |  | +0.22** |  | <0.01 | Table IX, col +Mo. FE, row Bug fix |
| T1 | T1 | C | Bug fix PRs | full sample |  | supporting |  |  |  |  | +0.48*** |  | <0.001 | Table IX, col Adopt., row Bug fix |
| T1 | C |  | Maintenance PRs | full sample |  | reference | ✓ |  | 3.5 |  |  |  |  | Table IX, col +Mo. FE, row Maintenance |
| T1 | T1 | C | Maintenance PRs | full sample |  | main | ✓ |  |  |  | +0.14* |  | <0.05 | Table IX, col +Mo. FE, row Maintenance |
| T1 | T1 | C | Maintenance PRs | full sample |  | supporting |  |  |  |  | +0.31*** |  | <0.001 | Table IX, col Adopt., row Maintenance |
| T1 | C |  | Revert PRs | full sample |  | reference | ✓ |  | 0.7 |  |  |  |  | Table IX, col +Mo. FE, row Revert |
| T1 | T1 | C | Revert PRs | full sample |  | main | ✓ |  |  |  | +0.06 |  |  | Table IX, col +Mo. FE, row Revert |
| T1 | T1 | C | Revert PRs | full sample |  | supporting |  |  |  |  | +0.23** |  | <0.01 | Table IX, col Adopt., row Revert |
| T1 | C |  | Other PRs | full sample |  | reference | ✓ |  | 8.3 |  |  |  |  | Table IX, col +Mo. FE, row Other |
| T1 | T1 | C | Other PRs | full sample |  | main | ✓ |  |  |  | +0.10* |  | <0.05 | Table IX, col +Mo. FE, row Other |
| T1 | T1 | C | Other PRs | full sample |  | supporting |  |  |  |  | +0.19*** |  | <0.001 | Table IX, col Adopt., row Other |
| T1 | C |  | Feature PRs | full sample | April 2026 usage | reference | ✓ |  | 5.8 |  |  |  |  | Table IX, col Apr 26 use, row Feature |
| T1 | T1 | C | Feature PRs | full sample | April 2026 usage | main | ✓ |  |  |  | +0.76(2.1×) |  |  | Table IX, col Apr 26 use, row Feature |
| T1 | C |  | Bug fix PRs | full sample | April 2026 usage | reference | ✓ |  | 2.9 |  |  |  |  | Table IX, col Apr 26 use, row Bug fix |
| T1 | T1 | C | Bug fix PRs | full sample | April 2026 usage | main | ✓ |  |  |  | +0.96(2.6×) |  |  | Table IX, col Apr 26 use, row Bug fix |
| T1 | C |  | Maintenance PRs | full sample | April 2026 usage | reference | ✓ |  | 3.5 |  |  |  |  | Table IX, col Apr 26 use, row Maintenance |
| T1 | T1 | C | Maintenance PRs | full sample | April 2026 usage | main | ✓ |  |  |  | +0.62(1.9×) |  |  | Table IX, col Apr 26 use, row Maintenance |
| T1 | C |  | Revert PRs | full sample | April 2026 usage | reference | ✓ |  | 0.7 |  |  |  |  | Table IX, col Apr 26 use, row Revert |
| T1 | T1 | C | Revert PRs | full sample | April 2026 usage | main | ✓ |  |  |  | +0.36(1.4×) |  |  | Table IX, col Apr 26 use, row Revert |
| T1 | C |  | Other PRs | full sample | April 2026 usage | reference | ✓ |  | 8.3 |  |  |  |  | Table IX, col Apr 26 use, row Other |
| T1 | T1 | C | Other PRs | full sample | April 2026 usage | main | ✓ |  |  |  | +0.21(1.2×) |  |  | Table IX, col Apr 26 use, row Other |
| T1 | C |  | Active days / month | full sample |  | reference | ✓ |  | 14.1 |  |  |  |  | Table X, col +Mo. FE, row Active days / month |
| T1 | T1 | C | Active days / month | full sample |  | main | ✓ |  | 15.2 |  | +0.08*** |  | <0.001 | Table X, col +Mo. FE, row Active days / month |
| T1 | T1 | C | Active days / month | full sample |  | supporting |  |  | 15.2 |  | +0.10*** |  | <0.001 | Table X, col Adopt., row Active days / month |
| T1 | C |  | Weekend days / month | full sample |  | reference | ✓ |  | 0.29 |  |  |  |  | Table X, col +Mo. FE, row Weekend days / month |
| T1 | T1 | C | Weekend days / month | full sample |  | main | ✓ |  | 0.59 |  | +0.27** |  | <0.01 | Table X, col +Mo. FE, row Weekend days / month |
| T1 | T1 | C | Weekend days / month | full sample |  | supporting |  |  | 0.59 |  | +0.47*** |  | <0.001 | Table X, col Adopt., row Weekend days / month |
| T1 | C |  | Off-hours share | full sample |  | reference | ✓ |  | 0.07 |  |  |  |  | Table X, col +Mo. FE, row Off-hours share |
| T1 | T1 | C | Off-hours share | full sample |  | main | ✓ |  | 0.11 |  | +0.02*** |  | <0.001 | Table X, col +Mo. FE, row Off-hours share |
| T1 | T1 | C | Off-hours share | full sample |  | supporting |  |  | 0.11 |  | +0.02*** |  | <0.001 | Table X, col Adopt., row Off-hours share |
| T1 | C |  | Daily span, hours | full sample |  | reference | ✓ |  | 4.7 |  |  |  |  | Table X, col +Mo. FE, row Daily span, hours |
| T1 | T1 | C | Daily span, hours | full sample |  | main | ✓ |  | 5.6 |  | +0.34*** |  | <0.001 | Table X, col +Mo. FE, row Daily span, hours |
| T1 | T1 | C | Daily span, hours | full sample |  | supporting |  |  | 5.6 |  | +0.63*** |  | <0.001 | Table X, col Adopt., row Daily span, hours |
| T1 | C |  | PRs / active day (offset) | full sample |  | reference | ✓ |  | 1.4 |  |  |  |  | Table X, col +Mo. FE, row PRs / active day (offset) |
| T1 | T1 | C | PRs / active day (offset) | full sample |  | main | ✓ |  | 2.5 |  | +0.08* |  | <0.05 | Table X, col +Mo. FE, row PRs / active day (offset) |
| T1 | T1 | C | PRs / active day (offset) | full sample |  | supporting |  |  | 2.5 |  | +0.23*** |  | <0.001 | Table X, col Adopt., row PRs / active day (offset) |
| T1 | C |  | Active days / month | full sample | April 2026 usage | reference | ✓ |  | 14.1 |  |  |  |  | Table X, col Apr 26 use, row Active days / month |
| T1 | T1 | C | Active days / month | full sample | April 2026 usage | main | ✓ |  | 15.2 |  | +0.13 |  |  | Table X, col Apr 26 use, row Active days / month |
| T1 | C |  | Weekend days / month | full sample | April 2026 usage | reference | ✓ |  | 0.29 |  |  |  |  | Table X, col Apr 26 use, row Weekend days / month |
| T1 | T1 | C | Weekend days / month | full sample | April 2026 usage | main | ✓ |  | 0.59 |  | +0.64 |  |  | Table X, col Apr 26 use, row Weekend days / month |
| T1 | C |  | Off-hours share | full sample | April 2026 usage | reference | ✓ |  | 0.07 |  |  |  |  | Table X, col Apr 26 use, row Off-hours share |
| T1 | T1 | C | Off-hours share | full sample | April 2026 usage | main | ✓ |  | 0.11 |  | +0.03 |  |  | Table X, col Apr 26 use, row Off-hours share |
| T1 | C |  | Daily span, hours | full sample | April 2026 usage | reference | ✓ |  | 4.7 |  |  |  |  | Table X, col Apr 26 use, row Daily span, hours |
| T1 | T1 | C | Daily span, hours | full sample | April 2026 usage | main | ✓ |  | 5.6 |  | +1.10 |  |  | Table X, col Apr 26 use, row Daily span, hours |
| T1 | C |  | PRs / active day (offset) | full sample | April 2026 usage | reference | ✓ |  | 1.4 |  |  |  |  | Table X, col Apr 26 use, row PRs / active day (offset) |
| T1 | T1 | C | PRs / active day (offset) | full sample | April 2026 usage | main | ✓ |  | 2.5 |  | +0.46 |  |  | Table X, col Apr 26 use, row PRs / active day (offset) |
| T1 | C3 |  | log(Monthly PRs) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table II, col Coefficient, row Accumulated use (β) |
| T1 | T3 | C3 | log(Monthly PRs) | full sample |  | main | ✓ |  |  |  | +0.041*** |  | <0.001 | Table II, col Coefficient, row Accumulated use (β) |
| T1 | T3 | C3 | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.039*** |  | <0.001 | Table XI, col Releases, row Accumulated use (β) |
| T1 | T3 | C3 | log(Monthly PRs) | full sample |  | robustness |  |  |  |  | +0.041*** |  | <0.001 | Table XI, col + Month-of-year FE, row Accumulated use (β) |
| T1 | C |  | log(Monthly PRs) | full sample | 3 months post-adoption | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | log(Monthly PRs) | full sample | 3 months post-adoption | main | ✓ |  |  |  | 1.51× |  |  | text |
| T1 | C |  | log(Monthly PRs) | full sample | 6 months post-adoption | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | log(Monthly PRs) | full sample | 6 months post-adoption | main | ✓ |  |  |  | 1.55× |  |  | text |
| T1 | C |  | log(Monthly PRs) | full sample | 9 months post-adoption | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | log(Monthly PRs) | full sample | 9 months post-adoption | main | ✓ |  |  |  | 1.99× |  |  | text |
| T1 | C2 |  | Follow-up fix PR within 7 days | full sample |  | reference | ✓ |  | 45.5 |  |  |  |  | text |
| T1 | T2 | C2 | Follow-up fix PR within 7 days | full sample |  | main | ✓ |  |  |  | 5.3 |  |  | text |
| T1 | C2 |  | Follow-up feature PR within 7 days | full sample |  | reference | ✓ |  | 58.0 |  |  |  |  | text |
| T1 | T2 | C2 | Follow-up feature PR within 7 days | full sample |  | main | ✓ |  |  |  | 4.8 |  |  | text |

### Checks: 2 failing, 451 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 1): "authoring and reviewing pull requests in a corporate setting"
- **fail** `tasks[0].task_structure` quote_not_found: quote not found in the PDF text (p. 1): "authoring and reviewing pull requests in a corporate setting"
- **warn** `tasks[0].arms[4].control_type` other_without_term: control_type is other without a proposed term
- **warn** `exhibits[Table I].panels[0].header[2]` exhibit_column_unreferenced: column “Post Mandate” of Table I is never cited although the panel is in use
- **info** `exhibits[Table II].panels[0].rows[2]` exhibit_row_unreferenced: row “Residual mandate (θ)” of Table II carries coefficients but no estimate cites it
- **warn** `exhibits[Table III].panels[0].header[3]` exhibit_column_unreferenced: column “approx. %” of Table III Seniority tier is never cited although the panel is in use
- **warn** `exhibits[Table III].panels[1].header[3]` exhibit_column_unreferenced: column “approx. %” of Table III Repository cohort is never cited although the panel is in use
- **warn** `exhibits[Table VIII].panels[0].header[1]` exhibit_column_unreferenced: column “Base” of Table VIII is never cited although the panel is in use
- **warn** `exhibits[Table VIII].panels[0].header[2]` exhibit_column_unreferenced: column “Apr 26” of Table VIII is never cited although the panel is in use
- **warn** `exhibits[Table IX].panels[0].header[1]` exhibit_column_unreferenced: column “Base” of Table IX is never cited although the panel is in use
- **warn** `exhibits[Table X].panels[0].header[1]` exhibit_column_unreferenced: column “Base” of Table X is never cited although the panel is in use
- **warn** `exhibits[Table X].panels[0].header[2]` exhibit_column_unreferenced: column “Apr 26” of Table X is never cited although the panel is in use
- **warn** `exhibits[Table XI].panels[0].rows[0]` exhibit_row_unreferenced: row “Sonnet 4.5 (γ S)” of Table XI carries coefficients but no estimate cites it
- **warn** `exhibits[Table XI].panels[0].rows[1]` exhibit_row_unreferenced: row “Opus 4.5, incr. (γ O)” of Table XI carries coefficients but no estimate cites it
- **warn** `exhibits[Table XI].panels[0].rows[2]` exhibit_row_unreferenced: row “4.6 generation, incr. (γ 46)” of Table XI carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o38
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o40
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o37
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o39
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o38
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o26
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o40
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o31
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o27
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o29
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o36
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o37
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o34
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o33
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o9
- …
