# A binary complexity label per task (Gemini 4 Neon, 27 Nov 2026)

`scripts/extraction/complexity_binary.py`: for each of the 154 task cards of the analysis (the neutral cards of
`labeling/complexity/cards_neutral/`, the papers and entries of `labeling/complexity/pairwise/full_neon/ids.txt` minus
`skip.txt`), the model read the card and the rubric (`labeling/complexity_rubric.md`), scored the four dimensions yes or no and
called the task complex when at least three were yes. Two runs per card on `gemini-4-neon` with thinking, through the Batch API
(308 answers, $6.89). The label is adopted when both runs agree; none split.

- `labels.csv`: per task the label, the number of yes dimensions in each run, each dimension's yes or no in each run, the
  confidence. `labels.json`: the runs' answers with their one-sentence reasons.

| | Knowledge | Goal & path | Interdependence | Resources |
|---|--:|--:|--:|--:|
| yes (run 1, of 154) | 63 | 43 | 32 | 45 |
| the two runs agree | 153 | 151 | 150 | 154 |
| AUC of the pairwise position for yes against no | 0.98 | 0.98 | 0.98 | 1.00 |

34 tasks are complex (three or four dimensions yes), 120 are not; 74 have no dimension yes. Against the pairwise ranking
(`pairwise/full_neon/ranking.csv`): the complex tasks have a median mean position of +2.16, the others −0.89 (AUC 0.97);
29 of the top 38 ranked tasks are complex, 5 of the next 38, none below rank 76. The two readings disagree on four tasks:
three clinical ones ranked 21 to 25 that the binary call gives one or two yes (Levels et al.'s Dutch vignettes, Gürlek & KC's
and Pearlman et al.'s clinical documentation) and the Hacker News posting task, complex by the binary call but ranked 63.
Both readings are the model's; neither has been checked against people.

`overview/index.html`: a standalone overview page of the labels (data and D3 inlined; opens from the file), one row per task with the four dimensions in
both runs, the reasons the model gave and the card it read, the labels against the pairwise ranking, and the audit of the
ranking (`pairwise/full_neon/README.md`, Audit). Open it locally or on the published copy.
