# The AI alone against people and against the team (28 Nov 2026)

The analysis compares people working with the AI against people working without it; arms in which the AI worked alone are left
out of every figure (`taxonomy.ai_alone_arm`). Eleven papers of the analysis have such an arm (`ids.txt`). Their records
carry the AI arm's numbers only in passing (means without SDs, differences without arm sizes, or no contrast), so a targeted
pass read the eleven full texts for every arm's n, mean and SD per outcome and every reported contrast, with page and quote
(`scripts/extraction/arm_stats.py`, prompt 871817f171, gemini-4-neon live, $4.22; 230 of 231 quotes found on their page):
`stats/<rid>.json`.

What the pass found: Hao (2026) and Koo (2025) compare AI arms only with each other; Tailor et al. (2024) report p-values
only; Merali (2025), Farmer and Ho (2026) and Nave et al. (2024) print means but neither SDs nor arm sizes; Noy and Zhang
(2023) give no number for the team-against-AI difference. Four papers standardise: Rounding et al. (2026, the human arms'
SDs, the AI as a single-run benchmark), Logg et al. (2026, reported d), Dong and Yakura (2026, a coefficient's SE and the
arm sizes), González-Rostani and Raviv (2026, coefficients in SD units). `scripts/analysis/team_vs_solo.py` turns them
into 19 points (team arm × outcome) in `team_notes/figures/team_vs_solo.png`, each with how its g was obtained in
`team_vs_solo_points.csv`; time outcomes are left out (the AI alone's time is on another scale).
