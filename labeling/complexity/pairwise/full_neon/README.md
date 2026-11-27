# Task complexity ranking, full release, Gemini 4 Neon (27 Nov 2026)

The model's pairwise judge (`scripts/extraction/pairwise.py`) on the neutral task cards (`task_card.py`: the task, what was
done, who did it and verified passages from the paper, nothing of the model's reading) of every paper of release
`dashboard-pilot-51b31f24-v3` (`ids.txt`). The 72 papers without cards were carded first through the Batch API on the
cards' own model and prompt (940bcf78bb). Left out: 4 cards with fewer than two verified passages, the 31 entries the
three-model task test calls no task (not judged), and in the fit the 37 entries the task-label run (gemini-4-neon, 27 Nov
2026) calls no task and the cards of the 8 papers the analysis leaves out (other reports of an included study, papers excluded on
review; `scripts/extraction/same_study.py`, 27 Nov 2026) (`skip.txt`). 176 cards of 112 papers were judged; the ranking holds 154 tasks of 104 papers.

Each card was paired with about 16 cards of other papers: 2,685 pairs, each judged in both orders (5,370 judgments, four
pairs per call, 1,343 calls) on `gemini-4-neon` with a thinking budget of 16,384 tokens, through the Batch API ($83.49;
two answers refilled by live calls). The judgments feed a Bradley–Terry model per dimension (ties as half a win, a small
ridge).

    python3 -m scripts.extraction.pairwise --fit --neutral --ids labeling/complexity/pairwise/full_neon/ids.txt \
        --skip labeling/complexity/pairwise/full_neon/skip.txt --out labeling/complexity/pairwise/full_neon

| | K knowledge | G goal & path | I interdependence | R resources |
|---|--:|--:|--:|--:|
| comparisons | 5,149 | 4,963 | 5,514 | 5,383 |
| pairs whose two orders agree | 0.95 | 0.89 | 0.91 | 0.91 |
| median standard error | 0.36 | 0.36 | 0.34 | 0.35 |

- `ranking.csv`: per task the position and its standard error on each dimension and the mean of the four, ranked by the
  mean. `ranking.png` draws it; `distribution.png` the histogram per dimension.
- `scores.json`: the fit per dimension. `judgments.json`: every ordered judgment with its one-line reason.
- `human_pairs.json`: 60 judged pairs with small, middling and large gaps (the fit's default draw), with the model's
  answers; not shown to coders as they are.

Findings (on the 176 judged cards; the 169 of the fit read the same). About 45 to 50 tasks share the floor on knowledge, interdependence and resources (short creativity tests,
prediction and classification tasks, short writing): the model rarely separates them, so their order among themselves
means little. Goal and path is spread evenly. The dimensions correlate (Spearman 0.65 for K–G to 0.87 for G–I). The 26
tasks of the 20-paper trial keep their order (Spearman 0.99 between the two runs' mean positions). Not yet checked
against human judgments.
