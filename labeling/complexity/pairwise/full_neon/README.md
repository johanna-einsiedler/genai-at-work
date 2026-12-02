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
| median standard error | 0.37 | 0.37 | 0.34 | 0.35 |

The standard errors are those of the centred positions, from the inverse of the full Hessian (30 Nov 2026; until then
1/sqrt of its diagonal, about 1.4% smaller at the median, at most 2.4%). No position and no rank depends on them.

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

## Audit (27 Nov 2026)

`audit.py OUT_DIR` (writes `cx_overview.json`, the data behind `binary_neon_20261127/overview/`). What it checks and found:

- Position: among decisive answers the first-shown card wins 49.2% (K), 47.7% (G), 49.4% (I), 48.2% (R). No first-position
  preference; on G the second card wins slightly more often (p = 0.01), cancelled by judging both orders.
- Order: the two orders agree on 95 / 89 / 91 / 91% of 2,058 pairs; outright reversals (A in one order, B in the other) are
  2, 19, 10 and 6 pairs, the rest "same" against a call. Agreement rises with the fitted gap: 73–89% in the closest third of
  pairs, 100% in the widest third.
- Transitivity: no cycle among the 1,174 to 1,802 triads with all three pairs decided, on any dimension; the fitted positions
  reproduce 98.7–99.6% of decisive answers. The judge applies one stable ordering, so the standard errors measure which pairs
  were drawn, not whether a person would agree.
- Stability: forward-order-only against reversed-order-only rankings, Spearman 0.99; over 60 bootstrap resamples of the pairs
  the rank moves by 3.7 ranks (SD) in the top 38 and 5.3 in the bottom 50, the median 90% interval spans 12 ranks.
- Length: position against the card's word count, Spearman 0.01; the longer card of a pair wins 49.3% of judgments (a tie as
  half a win, as in the fit) against 49.5% predicted by the positions. Against the number of verified passages (2 to 8): 0.23.
- Dimensions: Spearman 0.62 (K–G) to 0.87 (G–I) between dimensions, 0.88–0.93 of each with the mean. The floor, read as tasks
  within one standard error of the lowest position: K 42, R 27, G 4, I 4 (I 38 within two) — sharper than the paragraph above.
- Within a paper tasks are never compared directly; within-paper variance is 30% of the total.
- Labels: median rank programming 17, general work 38, analytical problem solving 61, writing & editing 105, thinking
  creatively 119.

Caveats: (1) the 14 general-work entries (whole jobs) take ranks 1 to 66, median 38, 11 of them complex by the binary rule;
across entry types the ranking mostly measures breadth. (2) Clinical reasoning and documentation tasks score about +3.3 on K
and +1.3 elsewhere: the mean ranks them 21–30, the three-of-four rule calls them not complex. (3) Two tasks share a name within
Cui et al. (2026) (two firms, ranks 2 and 4) and within Dong et al. (2025) (the same task in two samples, ranks 114 and 131).
