# Pairwise complexity judge on Gemini 4 Neon: a trial (27 Nov 2026)

The model's pairwise judge (`scripts/extraction/pairwise.py`) on the neutral task cards (`task_card.py`, no model reading on
the card) of the first 20 papers of the round-0 draw (`cards_neutral/draw_20261124.csv`; `ids.txt`). 33 cards were judged
in 389 pairs, each pair in both orders (778 judgments, four pairs per call), on `gemini-4-neon` with thinking on, through the
Batch API. The fit leaves out the 7 cards the three-model task test calls no task (`skip.txt`), so the ranking holds 26
tasks over 582 to 694 comparisons per dimension.

    python3 -m scripts.extraction.pairwise --fit --neutral --ids labeling/complexity/pairwise/neon_trial_20261127/ids.txt \
        --skip labeling/complexity/pairwise/neon_trial_20261127/skip.txt --out labeling/complexity/pairwise/neon_trial_20261127

- `ranking.csv`: per task the Bradley–Terry position and its standard error on each dimension (K knowledge and education,
  G goal and path, I interdependence, R resources and context) and the mean of the four, ranked by the mean.
- `scores.json`: the fit per dimension, with the share of pairs whose two orders agree (K 0.93, G 0.84, I 0.86, R 0.94).
- `judgments.json`: every ordered judgment with its one-line reason.

Median standard error about 0.4 on a scale whose positions run from about -1.5 to +3: the top and bottom of the ranking
are well separated, neighbouring ranks in the middle are not. Not yet compared with human judgments (round 0 is built,
unanswered) and not comparable with the 2 Nov Pro run, which read the old cards and shares three tasks with this set.
