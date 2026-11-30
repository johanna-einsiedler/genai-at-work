# Code audit by gemini-4-neon

748 findings over 76 bundles of 204 files (30 Nov 2026; prompt 402884fffd): 206 high, 429 medium, 113 low. 50 quote code that is not in the file and are listed last.

These are a model's leads, not established defects: each has to be checked against the code. `scripts/code_audit.py` wrote this file.

Checked against the code and the stored data so far: 164 of the high findings (30 change a stored result, 127 are real and touch nothing stored, 6 are no defect, 1 cannot be told); each carries its verdict below. `verdicts.json` holds them, with a review of `scripts/dashboard/estimates.py`, `js/derive.js` and `js/load.js`, which the audit did not cover.

## High (170)

### Empty --ids file falls through select() and extracts every scored paper regardless of score

`scripts/extraction/extract.py:71` · data-safety · confidence 1.00

```
if ids:
```

In main(), passing --ids with an empty or whitespace-only file produces ids = [] and min_score = None. Because [] is falsy, select([], None) skips the if ids: branch and falls through to reading fulltext_scores.csv; since min_score is None, the score filter at line 82 is skipped and every done paper in fulltext_scores.csv (including excluded low-scoring papers) is selected. With --yes or non-interactive stdin, the script proceeds to run LLM extraction across the entire database, incurring runaway API cost and writing excluded papers into labeling/model/.

**Fix:** Change line 71 from 'if ids:' to 'if ids is not None:' so an empty ID list returns [].

**Checked:** real, nothing stored is affected.

select([], None) called in memory returns 599 papers, every scored paper with a text, the same as select(None, None) (select(None, 0.9): 363); main() passes its guard because a.ids is the file name. Elsewhere only titles, MODEL_DIR, load_model and store_dir are imported from extract.py; its own run last wrote labeling/model/ (8 records) on 27 Oct 2026 and split.py has replaced it, so no such run happened.

### _row_renames matches unmatched rows of run B against already-matched rows of run A, causing intra-run collisions and silent row loss

`scripts/extraction/extract.py:172` · bug · confidence 1.00

```
for ka in rows_a - set(rename.values()):
```

Candidate rename targets are drawn from all of rows_a rather than rows_a - rows_b, so an extra row kb in run B can be renamed to a key ka that run B already contains. For example, if run A has T1|T|C|score|all| and run B has both T1|T|C|score|all| and T1|T|C|score_pct|all| (or T1|T|C|score|all|1 week), kb is mapped onto ka. In _row_key_map and _refs(rec, rename) inside pool_runs, both rows of run B then share the same key: the second overwrites the first in units_i and cells_i, run B's extra row is never appended to pooled, and its values are cast as votes against ka instead of run B's actual ka row. In addition, iterating over unsorted sets makes greedy matching non-deterministic.

**Fix:** Restrict candidate targets to sorted((rows_a - rows_b) - set(rename.values())) and iterate over sorted(rows_b - rows_a) so already-matched rows cannot be collided with and matching is deterministic.

**Checked:** real, nothing stored is affected (Only the legacy record labeling/model/cdac0b88059a.json (27 Oct 2026): two or three rows folded into others. It is superseded by labeling/split/cdac0b88059a/record.json; the dataset of 2 Nov and everything built since read the split record.).

By construction _row_renames maps a run's extra row 'score_pct' onto 'score', a key that run already has, and _row_key_map then overwrites that row's cell (1.0 -> 9.0). Re-pooling in memory the cached judge runs of the 8 legacy records (labeling/llm/<hash>_<model>/<rid>.jsonl): 4 such collisions, all in cdac0b88059a ('log(resolutions per hour)' -> 'resolutions per hour', 'res./hr' -> 'res. rate', for the arm and its reference each); with targets limited to rows the run lacks the pooled record has 22 rows, not 20 (the stored file has 19: the set order is not fixed, as the lead says). extract.py's own run is retired (last output 27 Oct 2026).

### _row_renames fuzzy-matches subgroups and horizons and treats empty horizons as wildcards, merging distinct estimands

`scripts/extraction/extract.py:178` · bug · confidence 1.00

```
sh = 1.0 if pa[5] == pb[5] or not pa[5] or not pb[5] else SequenceMatcher(None, pa[5], pb[5]).ratio()
```

Contrary to the docstring (which specifies that subgroup and horizon must agree and only the measure wording is fuzzy-matched at >= 0.6), lines 177-179 fuzzy-match subgroup (pa[4]) and horizon (pa[5]) with SequenceMatcher >= 0.6 and treat any empty horizon as matching any non-empty horizon with score 1.0. Opposite subgroups and distinct horizons routinely score >= 0.6 (for example, 'male participants' vs 'female participants' is 0.94, 'junior workers' vs 'senior workers' is 0.86, 'low skill' vs 'high skill' is 0.63, 'week 1' vs 'week 2' is 0.83, and '' vs '6 months' is 1.0), causing pool_runs to collapse distinct estimands into a single row and pool their numbers together.

**Fix:** Require exact normalized equality on subgroup and horizon (pa[4] == pb[4] and pa[5] == pb[5]) and apply SequenceMatcher >= 0.6 only to the measure wording (pa[3] vs pb[3]).

**Checked:** real, nothing stored is affected (Only the legacy record labeling/model/2eef8259dbde.json (27 Oct 2026): 12 rows merged across horizons (52 rows stored, 64 without the merge), and cdac0b88059a.json slightly. Both are superseded by their split records (2eef8259dbde: 275 rows); nothing built since 2 Nov reads them.).

By construction rows that differ only in subgroup ('male participants' / 'female participants', 'low skill' / 'high skill') or in horizon ('week 1' / 'week 2', '' / '6 months') are renamed onto each other, against the docstring (subgroup and horizon agree). Re-pooling the cached runs of the 8 legacy records with exact subgroup and horizon: 2eef8259dbde gets 64 rows instead of 52 and 7 instead of 43 cells with alternatives (12 rows with horizon 'weeks 13-24' or '> 3 months' had been folded into rows without a horizon, their numbers counted as disagreement); cdac0b88059a changes by two rows; six records are unchanged.

### fixes.apply crashes with StopIteration before saving record.json when a quoted fix omits or updates role

`scripts/extraction/fixes.py:97` · bug · confidence 1.00

```
row = next(x for t in rec["tasks"] for x in t["results"] if x.get("estimate_id") == f["estimate_id"] and x.get("role") == f.get("role"))
```

apply_row at line 58 allows a fix to omit 'role' (matching any role via f.get('role', r.get('role'))) and allows f['set'] to change 'role'. After apply_row succeeds, line 97 re-searches rec['tasks'] with strict x.get('role') == f.get('role'). If a fix with a 'quote' either omits 'role' (so f.get('role') is None while x.get('role') is e.g. 'main') or updates 'role' via f['set'], next(...) raises an uncaught StopIteration before p.write_text at line 101 runs, losing all applied fixes for that paper and aborting before subsequent papers are processed. (It also uses t['results'] instead of t.get('results') or [].)

**Fix:** Have apply_row return the modified row or (status, fix_check) directly instead of re-searching rec['tasks'] after applying the fix.

**Checked:** real, nothing stored is affected.

apply_row() on a constructed row with a fix that has a quote and no role returns 'applied', and the lookup of line 97 (run as written) then raises StopIteration, before line 101 writes the record. In labeling/split/fixes.jsonl all 16 row fixes name a role, none sets role, and all 16 are applied, so the path was never taken.

### Re-running migrations --apply overwrites _re_review.csv and _orphaned.csv, losing prior orphan marks and diffs

`scripts/extraction/migrations.py:134` · data-safety · confidence 1.00

```
with RE_REVIEW.open("w", newline="", encoding="utf-8") as f:
```

On the first --apply run after a schema change, migrate_file() strips orphaned diffs from each stale correction JSON and updates its schema_hash to T.schema_hash(). On any subsequent --apply run (for instance, to refresh drift marks or migrate one newly pulled file), previously migrated files are no longer stale, so opening RE_REVIEW with mode 'w' (line 134) silently wipes all prior orphan-based re-review marks, and opening ORPHANED with mode 'w' (line 130) whenever new orphans exist silently overwrites all previously recorded orphaned corrections that have already been deleted from the JSON files.

**Fix:** Load existing rows from _orphaned.csv and _re_review.csv before writing, merge/deduplicate new orphan records into _orphaned.csv, and preserve existing orphan re-review marks while refreshing only drift-based marks in _re_review.csv.

**Checked:** real, nothing stored is affected.

main() run twice in memory against a scratch corrections folder holding one stale file with an unmappable correction: after the first --apply _re_review.csv has 1 mark, after the second 0 (the file is no longer stale and the marks file is written from scratch); _orphaned.csv survived only because the second run found no new orphan. labeling/corrections/ is empty and holds neither file; nothing imports migrations.py (last commit 22 Oct 2026).

### ppi_ratio uses the wrong denominator, biasing SEs and risking divergence

`scripts/extraction/ppi.py:96` · methods · confidence 1.00

```
d = (lam if lam is not None else m["lam"]) * v_all.mean() + (1 - (lam if lam is not None else m["lam"])) * yv_lab.mean()
```

Both the iteration step (line 96) and the final SE denominator (line 105) compute lam * v_all.mean() + (1 - lam) * yv_lab.mean() instead of the PPI denominator yv_lab.mean() + lam * (v_all.mean() - v_lab.mean()), substituting yv_lab.mean() for v_lab.mean(). Whenever the model's row count or category frequency differs from humans (E[v_f] != E[v_y]), denom is biased for E[v_y], making the delta-method SE systematically too small or too large; if the true PPI denominator exceeds 2 * d (e.g. model under-extracts rows by more than 2x with high lam), the fixed-point iteration diverges exponentially.

**Fix:** Use d = yv_lab.mean() + l * (v_all.mean() - v_lab.mean()) (where l = lam if lam is not None else m['lam']) on both lines 96 and 105, and return NaN if denom <= 0.

**Checked:** real, nothing stored is affected.

Lines 96 and 105 use lam*mean_N(v_model) + (1-lam)*mean_n(v_coder) where the derivative of the PPI score is mean_n(v_coder) + lam*(mean_N(v_model) - mean_n(v_model)). ppi_ratio called on simulated papers (scratch ppi_cases.py, 400 draws each): identical when model and coder list the same rows; the SE is 1.35x and 1.80x the corrected one when the model finds 70% and 50% of the coder's rows, 0.78x and 0.68x when it lists 1.5x and 2x as many; at 40% and below the fixed-point loop diverges (theta off by tens; 224 of 400 runs non-finite at 30%). labeling/ppi_estimates.json (2 Nov) was computed with 0 labelled papers: all 73 estimates are the model-only value with badge ai_only, so this code path never ran on stored data; PPI was dropped on 18 Nov and nothing imports ppi.py.

### Stratified combination drops NaN strata after normalizing weights, shrinking theta and se

`scripts/extraction/ppi.py:222` · bug · confidence 1.00

```
parts_ok = [p for p in parts if not (isinstance(p["theta"], float) and math.isnan(p["theta"]))]
    theta, se = ppi_stratified(parts_ok) if parts_ok else (float("nan"), float("nan"))
```

Stratum weights p['w'] are computed over all strata (lines 179 and 218-221) before parts_ok filters out any stratum whose theta is NaN (e.g. a category where stratum T has v_all.sum() > 0 from model predictions but yv.sum() == 0 after coder corrections, or stratum U has yv_lab.sum() == 0). The surviving weights in parts_ok then sum to less than 1, shrinking the combined theta and se toward zero by the missing stratum's weight.

**Fix:** When any stratum in a stratified total has NaN (especially stratum U with non-zero weight), either return NaN for the combined estimate or renormalize the weights of parts_ok to sum to 1 before calling ppi_stratified.

**Checked:** real, nothing stored is affected.

estimate() normalises the strata weights (lines 218-221) and then drops the strata whose theta is NaN (222) without renormalising. Constructed call: T with 4 labelled papers (mean g 0.50), U with 8 labelled papers in which the coders find no row of the category -> theta 0.143 (= 0.286 x 0.50), se 0, badge 'classical', while the model-only value is 0.50. labeling/ppi_estimates.json (2 Nov) was computed with 0 labelled papers: all 73 estimates are the model-only value with badge ai_only, so this code path never ran on stored data; PPI was dropped on 18 Nov and nothing imports ppi.py.

### json.dumps default handler never runs on NaN floats, writing invalid JSON

`scripts/extraction/ppi.py:551` · bug · confidence 1.00

```
"estimates": out, "accuracy": acc}, indent=1, default=lambda x: None if isinstance(x, float) and math.isnan(x) else x))
```

Python's json.dumps handles float natively before ever calling default=, and allow_nan defaults to True. Consequently any float('nan') in out or acc (guaranteed on every ai_only cell via line 247, plus any NaN G, lam, se, or ci_boot) is serialized as bare NaN rather than null, producing invalid RFC 8259 JSON that causes JSON.parse() in the dashboard to throw a SyntaxError.

**Fix:** Recursively replace non-finite floats (math.isnan(x) or math.isinf(x)) with None across the output structure before serialization, and pass allow_nan=False to json.dumps.

**Checked:** real, a stored result is affected (Two tracked files of the PPI path that was dropped on 18 Nov; no number in them is wrong, only the format: labeling/ppi_estimates.json (2 Nov) holds 782 bare NaN tokens over its 73 estimates (e.g. share_positive_main: "se": NaN, "ci": [NaN, NaN] where null is meant); labeling/dashboard.html (26 Oct) holds 392 in the data block that its first statement JSON.parses, so the old extraction page cannot render.). **Status:** open: two retired files hold NaN (labeling/ppi_estimates.json, labeling/dashboard.html); delete with the retired scripts, on the user's word.

json.dumps({'a': nan}, default=...) returns '{"a": NaN}': default is only called for types json cannot serialise. A strict parse of the stored file fails at the first NaN, and JavaScript's JSON.parse (run through osascript on a scratch copy of the page's data block) throws 'Unexpected identifier "NaN"'. scripts/extraction/dashboard.py passes the values through unchanged (line 74, 156).

### --rid combined with --write overwrites the entire routed.csv

`scripts/extraction/route.py:169` · data-safety · confidence 1.00

```
with ROUTED.open("w", newline="", encoding="utf-8") as f:
```

On line 165, `routing(a.threshold, set(a.rid) if a.rid else None)` returns rows only for the requested `--rid` values, and then line 167 opens `labeling/split/routed.csv` in truncate mode `"w"` and writes only those rows. Running `route --rid <id> --write` after re-extracting a single paper silently deletes routing entries for every other paper in the corpus.

**Fix:** Either disallow `--write` when `--rid` is passed, or read existing rows from `ROUTED`, replace only the rows whose `record_id` is in `a.rid`, and write back the merged table.

**Checked:** real, nothing stored is affected. **Status:** fixed 30 Nov 2026.

main() (lines 165-168) passes --rid to routing() and with --write opens routed.csv in 'w' mode with those rows only; routing(rids={'21a66e7a8bf8'}) called in memory returns the 12 rows of that one paper. The stored labeling/split/routed.csv (20 Nov, one timestamp) has 62 rows for 16 papers, and a full recomputation today returns a subset of its routed ids (11 of 15), so it comes from a full run. --rid is not in the docstring's usage.

### majority() accepts n >= 2 as a majority, settling 2-2 ties and pluralities when 4+ readings exist

`scripts/extraction/stability.py:398` · methods · confidence 1.00

```
if n >= 2:
```

majority()'s docstring specifies handling 3 or more readings and settling only when a majority exists. Testing n >= 2 is only a majority for 3 readings. With 4 readings (primary + 3 extra runs) and a 2-2 tie or a 2-1-1 split, n == 2 satisfies n >= 2, so decide() marks the cell "settled" and adopts whichever value Counter.most_common(1) returns first instead of marking it "unsettled" for coder review.

**Fix:** Replace `if n >= 2:` with a strict majority check `if n * 2 > len(vals):`.

**Checked:** real, nothing stored is affected.

majority() on constructed readings (lab, lab, field, field) returns 'settled' on lab with votes 2 to 2, and on (lab, field, field, online, online) 'settled' on field. All 122 papers have exactly two extra runs (stability.json runs = [r2, r3]); of the 9,192 design cells recomputed in memory 8,640 have three readings and 552 two, where n >= 2 is a strict majority or plain agreement: none is settled without one.

### Empty or short normalized titles falsely match 1.0 in Semantic Scholar title backfill and collide in cache

`scripts/screening/build_pool.py:210` · bug · confidence 1.00

```
same = difflib.SequenceMatcher(None, norm_title(title), norm_title(hit["title"])).ratio()
```

norm_title() strips all non-ASCII-alphanumeric characters, returning "" for non-Latin titles (e.g. Chinese, Japanese, Cyrillic, Arabic) and short strings like "2025" for non-Latin titles containing a year. Unlike keys() (line 111, which requires len(t) > 20), _s2_title(), backfill_titles() (lines 216-229), and apply() (lines 494-502) have no minimum length check. In Python, SequenceMatcher(None, "", "").ratio() returns 1.0 (>= 0.92), so any non-Latin title matched to any non-Latin Semantic Scholar result is accepted as an exact match, stored under cache["title:"], and then applied by apply() to every record without an abstract whose normalized title is empty (including title=None), donating an unrelated paper's abstract and corrupting both Step 4 re-filtering and LLM abstract screening.

**Fix:** Require len(norm_title(title)) > 20 (matching keys()) in _s2_title(), backfill_titles(), and apply() before querying, comparing, caching, or reading "title:" keys.

**Checked:** real, nothing stored is affected.

norm_title() of a Cyrillic or a Chinese title is '' and SequenceMatcher('', '').ratio() is 1.0 (run); _s2_title, backfill_titles and apply() have no length floor, keys() has one (line 111). In abstract_backfill.json none of the 1,110 title keys is empty; 14 are 20 characters or shorter, 13 of them without an abstract and one with its own (an interview titled with a person's name). The 18 records whose abstract came by title match all have titles longer than 20 characters and hold the cache entry of their own title.

### score() blanks all coder labels and marks every row unlabelled in labels_reference.csv when given 2+ coders

`scripts/screening/excl_audit.py:262` · bug · confidence 1.00

```
lab = next(iter(coders.values())) if len(coders) == 1 else {}      # the cells of a single reader (one reader read the audit)
```

When --score is invoked with two or more coder exports (which the CLI and docstring explicitly support), lab is set to {}. Lines 266-268 then write empty c1, c2, c4, reader_note, and reader_decision="unlabelled" for every paper in labels_reference.csv, even for papers labelled by both coders and marked passed_on="yes", and overwrite any existing reader labels in labels_reference.csv.

**Fix:** Aggregate or store per-coder labels/notes when len(coders) >= 2 and write the combined audit outcome (from per[rid]) into reader_decision instead of falling back to an empty dict.

**Checked:** real, nothing stored is affected.

Called excl_audit.score() on two constructed exports with REFERENCE redirected to the scratch directory: all 44 judge_excluded rows came out with empty c1/c2/c4 and reader_decision 'unlabelled', while passed_on was still set. The stored audit has one reader (coder_labels/excl_audit_2026-11-20_revised.json), and recomputing labels_reference.csv from it reproduces the 54 drawn rows exactly (0 differences).

### Hardcoded ROUND dict makes --build silently apply zero labels for round 4+ and clobbers round 4 on round 5+

`scripts/screening/gold_v2.py:316` · bug · confidence 1.00

```
key = {r["record_id"]: r for r in csv.DictReader(SAMPLE.open()) if r["round"] == ROUND.get(a.name)}
```

ROUND (line 52) only hardcodes review, review_round2, and review_round3. Although --name documents arbitrary rounds (review, review_round2, ...) and page() calls ROUND.setdefault(a.name, str(len(ROUND) + 1)) (line 295), that mutation only lives in memory. In a separate --build --name review_round4 process, ROUND.get("review_round4") returns None, so key is empty and build() silently applies zero human labels while overwriting OUT / a.out with an unchanged file. Additionally, running --page --name review_round5 in a new process computes len(ROUND) + 1 == 4 again and line 296 deletes round 4's rows from labels_sample.csv.

**Fix:** Store the round name (a.name) in labels_sample.csv (or compute the next round number from existing rows in SAMPLE and match by round name in both page() and build()) rather than relying on a hardcoded in-memory dict.

**Checked:** real, nothing stored is affected.

In a fresh process gold_v2.ROUND holds three names, so ROUND.get('review_round4') is None, no row of labels_sample.csv has that round, key is empty and build() applies no label while rewriting the gold; page() for a fifth name computes str(len(ROUND)+1) = '4' again and drops round 4's rows. calibration/labels_sample.csv holds rounds 1, 2 and 3 only (36, 9 and 3 papers), so no stored round is touched.

### Unweighted Clopper-Pearson bound applied to disproportionately stratified sample and unknown human labels counted as non-crossings

`scripts/screening/n_check.py:83` · methods · confidence 1.00

```
print(f"one-sided 95% upper bound on the share of dropped papers that belong above the cutoff: {cp_upper(len(up), len(rnd)):.3f}")
```

draw() (lines 50-52) draws a disproportionately stratified sample: 25 dropped papers from n in [100, cutoff) and 15 from n < 100. score() pools all rnd rows unweighted into cp_upper(len(up), len(rnd)), which is invalid for the overall dropped population whenever the two strata have different population sizes. In addition, rows where the human enters "unknown" or "?" (unk, line 80) remain in len(rnd) while being excluded from up (line 79), silently counting unverifiable papers as correctly dropped even though papers with unknown sample size should not be dropped on size.

**Fix:** Record each sampled paper's stratum and the two stratum frame sizes (len(near), len(low)) in n_check.csv, compute stratum-weighted estimates/bounds (or report per-stratum Clopper-Pearson bounds alongside stratum weights), and report the upper bound both excluding unk and treating unk as potential upward crossings.

**Checked:** real, nothing stored is affected.

The claim reads the code correctly: 25 + 15 papers are drawn from two strata of unequal size and scored with one pooled Clopper-Pearson bound, with 'unknown' answers left in the denominator. The check was never scored: n_check.csv (61 rows, in the history until ea0eb2d1) has human_n empty in all 61, the file is gone from the tree, and the README's gate validation rests on n_sample.py's sets instead.

### Firm-level sample-size rule (true_firms) fails to trigger on unknown people counts and is mishandled downstream

`scripts/screening/n_first.py:114` · bug · confidence 1.00

```
if over == "false" and firm_ok:
```

Line 80 notes that firm-level studies with >= 20 firms rarely state a people count; in that case the prompt instructs the model to output n_max = -1 and over_200 = "unknown", so line 114 (checking only over == "false") never upgrades it to "true_firms". Even when "true_firms" is produced, routing() line 137 still flags unknown = 1 if n_max == -1 and flags disagree = 1 if one run says "true" and the other "true_firms"; routing_v2() line 173 only accepts g["verdict"] == "true" for Group D, sending unanimous "true_firms" papers to Group E (route) with the false reason "mixed units"; and score() line 225 compares "true_firms" == "true", scoring valid firm-rule passes as WRONG.

**Fix:** Upgrade over to "true_firms" when firm_ok and over in ("false", "unknown"); in routing(), treat "true_firms" as agreeing with "true" on the gate and do not set unknown from n_max == -1 on a "true_firms" run; in routing_v2(), accept g["verdict"] in ("true", "true_firms") for Group D; in score(), map "true_firms" to "true" before comparing with hv.

**Checked:** real, nothing stored is affected.

The firm rule can only fire when the model answers 'false'; n_first.csv has no 'true_firms' in 1,198 rows. The cached answers hold one paper it was written for: 2af43dc151f6 (studies of 13,067, 456 and 450 firms, no people count, over_200 'unknown' in both runs), which the rule routes as 'no count' (group E). Its pass-2 score is 0.03, below the cut, so it is excluded either way; the other firm paper, 26ec22dc6678, passes as 'true' in both runs. No decision changes. If the firm rule were made to pass on its own (the lead's full fix), the gate's split would read 148 passed and 63 routed instead of 147 and 64, and 25 instead of 26 routed papers would fail the next pass. README and criteria.md route a paper without a people count to a reader, which is what happened.

### routing_v2() Group C auto-excludes team/firm papers despite >5% n_max disagreement or mixed units

`scripts/screening/n_first.py:171` · bug · confidence 1.00

```
elif us and us <= {"team", "firm"} and g["verdict"] == "false" and all(n > 0 for n in ns):
```

Unlike Group A (line 167) and Group D (line 173), Group C never checks g["disagree"] == "0" or len(us) == 1. If r1 reports units = "team", n_max = 40, over = "false" and r2 reports units = "team", n_max = 190, over = "false" (disagree == "1"), or if r1 reports "team" and r2 reports "firm" (mixed units), Group C silently assigns verdict_v2 = "exclude" instead of routing to a reader as the docstring (lines 153-156) states. Similarly, Group D (line 173) does not check len(us) == 1, so a paper where r1 says "individual" and r2 says "not_applicable" with matching n_max > 200 passes without routing.

**Fix:** Add g["disagree"] == "0" and len(us) == 1 to the Group C condition, and add len(us) == 1 to the Group D condition so mixed-unit runs always route to Group E.

**Checked:** real, a stored result is affected (1 gate decision: 9e18709c0c25 would be routed, not excluded (388 excluded / 64 routed -> 387 / 65; rules A-C 84 -> 83). The included set does not change: the reader read this paper in set 3 (audit_extension: 120 people, team, sure, 'not over'), so as a routed paper it would be excluded by the reader (33 -> 34); its pass-2 scores are 1.0 on all three criteria.). **Status:** open: one paper (9e18709c0c25) excluded by rule C where a disagreement between runs routes elsewhere; the reader excluded it too.

Group C lacks the disagree test that group A has. Recomputed over n_first_routing.csv and n_first.csv (the stored v2 file equals the code's output, 0 differences): of the 20 group-C exclusions one has the two runs more than 5% apart, 9e18709c0c25 (team unit, 120 and 65 people), while seven individual-unit papers in the same position (both runs at 200 or under, numbers apart) are routed. No group-C or group-D paper has different unit strings in its two runs; five group-D papers carry a composite unit ('individual|team' and the like) identical in both runs, which the rule's text passes.

### PDF_DIR is used without being imported, causing an unconditional NameError

`scripts/screening/zotero_library.py:110` · bug · confidence 1.00

```
have = {p.stem for p in PDF_DIR.glob("*.pdf")}
```

Line 32 imports only ABSTRACTS from ..paths, and PDF_DIR is never imported or defined anywhere in the module. Every invocation of zotero_library.py (including --dry-run and with or without --set) crashes at line 110 with NameError: name 'PDF_DIR' is not defined before any PDFs are imported.

**Fix:** Import PDF_DIR alongside ABSTRACTS on line 32: from ..paths import ABSTRACTS, PDF_DIR.

### NUMTOK matches digits in AI model names like GPT-4 and misses leading-decimal numbers like -.18

`scripts/extraction/claims.py:73` · bug · confidence 0.99

```
NUMTOK = re.compile(r"(?<![A-Za-z\d.])[-−–]?\d[\d,]*(?:\.\d+)?%?")
```

Because '-' is not excluded by (?<![A-Za-z\d.]), NUMTOK extracts '4' from 'GPT-4' and 'GPT-4o', '3.5' from 'GPT-3.5' and 'Claude-3.5', and '2' from 'Llama-2'—ubiquitous terms in this generative-AI review—and has no trailing word boundary (so '50k' yields 50 and '2nd' yields 2) while \d[\d,]* also captures trailing commas ('1,' in '1, 2'). Conversely, requiring a leading digit and forbidding a preceding '.' makes NUMTOK return nothing for numbers without a leading zero (e.g. '.18', '-.05', 'p < .001'), which are standard in APA/regression tables. This injects false quantities into intro_has_number and number_checks while missing real printed numbers in printed_numbers().

**Fix:** Prevent matching digits preceded by a letter-hyphen sequence (e.g. (?<![A-Za-z\d.])(?<!(?<=[A-Za-z])[-−–])), add a trailing boundary (?![A-Za-z]), replace \d[\d,]* with \d+(?:,\d{3})* so trailing commas are not captured, and allow optional leading-decimal numbers such as (?:\d+(?:,\d{3})*(?:\.\d+)?|\.\d+).

**Checked:** real, a stored result is affected (labeling/split/<rid>/claims.json and claims.md of 17 papers: number_checks, numbers_found and counts (numbers stated 1,100 -> 1,089, found 580 -> 572), 1 flag, 'given a number by the introduction' for 2 sentences. Example: 499475fb7ae5 sentence A5, 'meta-analytic r = .28, 95% CI [.25, .32]': the stored check lists only '95%' (not printed), while .28 and .32 are printed in the mapped estimate (effect_reported, ci_high). 381181c99ffb A5: the '4' of 'GPT-4' in an introduction sentence is a stated number 'found, rounded, in mean_ref'. Diagnostic only: nothing of it reaches the record.). **Status:** open: the number token is shared with the overview check and the size-gate reader; left as it is.

numbers_in('with GPT-4 and GPT-3.5, Llama-2 and GPT-4o') returns 4, 3.5, 2, 4; '50k tokens in the 2nd round' gives 50 and 2; 'an effect of -.18 (p < .001)' gives nothing. The number checks of the 122 stored claims.json are reproduced exactly by the current code (1,100 entries, 580 found); with a token that skips digits after a letter and a hyphen, needs a trailing boundary and reads '.28', 31 entries are no quantities (the 4 of 'GPT-4', the 1 of 'Stage-1', '2,'; 18 of them counted as found) and 20 stated numbers are missing (11 of them printed in the mapped estimates), in 17 papers. study_summary.py reuses numbers_in (it strips model names itself): 28 numbers such as '.46' in the stored summaries were never checked; all would pass and no summary's status changes.

### _near() computes similarity against an un-trimmed padded window, breaking near-match quote verification

`scripts/screening/fulltext_judge.py:326` · bug · confidence 0.99

```
window = page[lo:lo + int(len(q) * 1.2) + 20]
```

On line 325, _near() checks SequenceMatcher(None, q, window, autojunk=False).ratio() >= NEAR (0.9) against the entire padded window of length int(len(q) * 1.2) + 20 rather than trimming window to the matched span (as snap_quote() does on lines 301-305). Because ratio() = 2*M / (len(q) + len(window)), wherever the quote is not at the very end of the page, even a 100% match gives at most 2*L / (2.2*L + 20) < 0.9 for all L <= 900 normalized characters (~180 words, three times the prompt's 10-60 word limit), and any quote with >= 1% edit difference can never reach 0.9 at any length. As a result, check_quote() misses near matches and returns not_found: (1) t1_n_check (which never calls snap_quote) falsely reports not_found on minor OCR/punctuation differences; (2) elided quotes (A ... B) with a 1-character mismatch in any fragment fail check_quote and cannot be rescued by snap_quote, dropping verified evidence from the judge and triggering false human_review flags; and (3) non-elided criterion quotes with a single typo fall through to snap_quote's looser 0.8 threshold across all pages instead of matching at 0.9 on the cited page.

**Fix:** Anchor hi = min(len(page), m.b + (len(q) - m.a) + 10), trim page[lo:hi] to the first and last non-empty matching blocks (as in snap_quote lines 301-305), and compute SequenceMatcher(None, q, page[s:e], autojunk=False).ratio() >= NEAR on that trimmed span.

**Checked:** real, a stored result is affected (other_criteria/fulltext_scores.*: quotes_failed 1 -> 0 and the human_review flag cleared for 2285ca349965 (not a gate survivor) and 499475fb7ae5 (included, score 1.0); 499475fb7ae5 is one of the 18 papers of incl_audit/labels_sample.csv only because of this flag, so the inclusion audit would hold 17. T1/fulltext_scores.*: 13 t1_n_check cells read not_found instead of near_page. No score or inclusion can be recomputed without the judge (the rescued quote would join its evidence). Outside this bundle, by my own pairing of quote and check fields: about 29 of 342 unfound quotes in labeling/split/*/record.json would be found (15 as fragments).). **Status:** fixed 30 Nov 2026.

Imported fulltext_judge and called _near on a constructed page: it returns False for a 91-character quote that is an exact substring (ratio 0.827 against the padded window, the most 2L/(2.2L+20) allows), so a near match can only succeed at a page's end. The stored pass-2 scores show it: 2 'near_page' among 3,544 quote checks. Re-checking the 21 unfound pass-2 quotes with the window trimmed to the matched span (as snap_quote does) finds 2, both elided quotes; of the 15 pass-1 sample-size quotes marked not_found, 13 are near matches on the cited page.

### Batch mode resubmits all just-collected papers as a new paid batch on rerun

`scripts/screening/fulltext_screen.py:245` · data-safety · confidence 0.99

```
for rec, tiers, text, _ in todo if f"{rec['record_id']}__r1" not in pending]
```

todo is built on lines 185-192 before finished batches are collected on lines 233-241. When rerunning to collect a --submit-only or --no-wait batch (as instructed on line 254), the papers from that batch are not yet in store.done(rid) and all enter todo. When b.processing_status == "ended", lines 237-239 collect the results into store without adding their custom_ids to pending (which is only populated in the else branch). Lines 243-248 filter todo only against pending and never re-check store.done(rec["record_id"]), so every paper just collected is immediately resubmitted to Anthropic as a brand-new paid batch, double-billing the run and appending duplicate records to <rid>.jsonl.

**Fix:** Filter out completed records after collecting ended batches by adding `and 1 not in store.done(rec['record_id'])` to the reqs comprehension, or collect ended batches before constructing todo and running the cost estimate.

**Checked:** real, nothing stored is affected.

Read screen(): todo is built before the finished batches are collected and reqs filters on pending only, so a rerun that collects a batch resubmits its papers; llm_screen._collect adds nothing to pending. fulltext_screen.py is the earlier one-run protocol (fulltext_judge.py's docstring says so): screening/fulltext holds no store named <hash>_<model>_<effort>, no batches.jsonl and no fulltext_decisions.jsonl, in the tree or in the history, so no stored run came from it.

### Hardcoded ROUND map breaks --build and overwrites labels_sample.csv for rounds after round 3

`scripts/screening/gold_v2.py:295` · bug · confidence 0.99

```
no = ROUND.setdefault(a.name, str(len(ROUND) + 1))
```

ROUND (line 52) is an in-memory dict hardcoded to review, review_round2, and review_round3. For any new round (e.g. --name review_round4), --page mutates ROUND only in that process and writes round='4' to labels_sample.csv. In the subsequent --build --name review_round4 process, ROUND.get(a.name) on line 316 returns None, making key empty so every label in LABELS_JSON is silently ignored. Worse, running --page --name review_round5 also computes str(len(ROUND) + 1) == '4', causing line 296 to delete all of review_round4's rows from labels_sample.csv.

**Fix:** Persist the round name (a.name) directly in labels_sample.csv (either in the round column or a round_name column) and filter by it in both page() and build(); if numeric round indices are required, compute the next index from the existing rows in SAMPLE.

**Checked:** real, nothing stored is affected.

Same defect as lead 15, seen from page(): ROUND.setdefault() numbers a new round in memory only, so a later process neither finds its rows in build() nor keeps them when the next round is paged. Only rounds 1 to 3 exist in calibration/labels_sample.csv.

### Unanchored BEFORE regex drops sample-size sentences preceded by words like 'with' or 'around'

`scripts/screening/n_sample.py:43` · bug · confidence 0.99

```
BEFORE = re.compile(r"(Table|Figure|Fig\.|Section|Sec\.|Appendix|Chapter|Equation|Eq\.|Column|Panel|Model|Study|Hypothesis|H|p\.|pp\.|No\.|Step|Round|Week|Day|Wave|Version|GPT-?|Llama-?|Claude-?)\s*$", re.I)
```

BEFORE lacks a leading word boundary and uses re.I, so 'H' matches any word ending in 'h' ('with', 'both', 'each', 'which', 'through', 'month', 'English', etc.) and 'Round' matches 'around'. In numbers_in() (line 111), any non-'N=' integer immediately after these words—such as 'an experiment with 350 workers' or 'recruited around 250 participants' (even 'with 2020 participants', which line 109 explicitly tries to keep)—is discarded. When that integer is the only number in the sentence, snippets() drops the sentence from the coder's blind snippet view, risking wrong exclusions or 'cannot tell' ratings in both the audit sets and the routed-paper decisions.

**Fix:** Add a leading word boundary \b before the alternation in BEFORE, and remove bare 'H' (or restrict it to uppercase \bH\s*$ without matching lowercase words ending in h; tokens like 'H1' are already rejected by NUM's lookbehind).

**Checked:** real, nothing stored is affected.

Imported n_sample.numbers_in: 'an experiment with 350 workers', 'around 250 participants', 'both 412 employees' and 'of which 325 were treated' return no number, because the bare H and Round of BEFORE match the end of with, both, which, around under re.I. Rebuilt the snippets of the 176 papers the reader saw with the pattern anchored at a word boundary: 183 sentences were not listed at all and 331 numbers were not marked (11,481 sentences listed against 11,664; 189 of the dropped numbers follow 'with'). For the 123 papers whose reading ended in an exclusion I listed every dropped number over 200: 22 papers have one. In 12 the reader's count equals a model run's (7f5e83ada434: 137 job-seekers, the dropped '401 recruiters' do not use the AI; 80d87a2d68ad: 177; c4c607a8514d: 131 recruiters), in 5 reader and runs are both under 200, and in the 5 'cannot tell' papers the dropped numbers are permutation or sampling counts, an abstract book's figures, a marketplace's enrolment and a hypothetical group size. No stored label could be traced to a missing sentence; the pages themselves are not kept, and a human reading cannot be recomputed, so this is a check of plausibility, not a proof. The key's n_snippets_cue / n_snippets_other counts would rise slightly.

### Pre-sorting by effect direction biases skill-comparison deduplication toward equalizing

`dashboard/js/calc/who-benefits.js:98` · methods · confidence 0.98

```
unified.sort((a, b) => (first[a.dir] - first[b.dir]) || (b.normGap - a.normGap) || a.study.localeCompare(b.study));
```

Before reducing unified to one comparison per study and outcome kind on line 104 (d3.groups(unified, ...).map(([, us]) => us.slice().sort(cmp)[0])), line 97 sorts unified with equalizing=0, null=1, experts=2 and descending normGap. Because cmp on line 103 only compares rank(u) and u.measure, any tie on (rank, measure)—which occurs whenever a study reports two treatment arms, two time horizons, or two skill/experience interaction terms on the same measure—is broken by the stable sort preserving line 97's order, systematically picking equalizing over null over experts.

**Fix:** Select units before sorting unified by direction, and add deterministic design-based tie-breakers to cmp (such as arm id, horizon, task, and subgroup label) so selection never depends on the direction or size of the effect.

### Division by zero and negative density when plotting downward-better outcomes near or above 100%

`dashboard/js/charts/belief.js:66` · bug · confidence 0.98

```
const dens = (m, s) => grid.map((p) => { const bb = betaOf(Math.max(-99, Math.min(d === "down" ? 99 : 1e9, p)), d); const db = d === "down" ? 1 / (100 - p) : 1 / (100 + p); return Math.exp(-0.5 * ((bb - m) / s) ** 2) / (s * Math.sqrt(2 * Math.PI)) * db; });
```

Line 61 clamps the upper x-axis bound hi to 250 even when d === "down" (where percent reduction cannot reach 100%), and dens() clamps p to 99 inside betaOf() while evaluating the Jacobian db = 1 / (100 - p) at the unclamped p. For a downward-better outcome such as time saved, setting the sliders to guess = 80 and width = 60 gives P0[2] = 95.0% and hi = 100.0%, so the last grid point hits p = 100 and db = Infinity while the Gaussian factor stays positive at betaOf(99); ymax becomes Infinity and all three SVG paths collapse or produce NaN. Likewise, whenever the posterior predictive upper bound P1[2] exceeds 95%, hi > 100, producing an artificial spike near 100% and negative densities (drawn below the x-axis) for p > 100.

**Fix:** Cap hi below 100 when d === "down" (for example Math.min(d === "down" ? 99.5 : 250, ...)), and inside dens() return 0 when (d === "down" && p >= 100) or (d !== "down" && p <= -100) while computing betaOf(p, d) directly without freezing bb at 99.

### CR2 adjustment matrix squares variance scale, zeroes out precise studies under sym_pow's 1e-10 floor, and diverges from clubSandwich

`scripts/analysis/meta.py:193` · bug · confidence 0.98

```
Ai = Ph @ sym_pow(Ph @ Psi @ Ph, -0.5) @ Ph
```

Two interacting errors affect robust() and sym_pow(). First, robust() computes Ai = Ph @ (Ph @ Psi @ Ph)^(-1/2) @ Ph instead of the scale-invariant Pustejovsky & Tipton (2018) / clubSandwich adjustment where W_i A_i = Ph_inv @ (Ph_inv @ Psi @ Ph_inv)^(-1/2) @ Ph_inv. Whenever a study has >= 2 estimates with unequal sampling variances, Phi_i and Psi_i do not commute, so Ai differs from clubSandwich and gives different CR2 SEs and Satterthwaite df (contradicting the docstring). Second, Ph @ Psi @ Ph squares the scale of Phi_i (eigenvalues of order var^2 instead of dimensionless leverage-complement eigenvalues in [0, 1]), while sym_pow() on line 161 zeroes all eigenvalues <= 1e-10 * max(1.0, w.max()) = 1e-10 whenever w.max() < 1. For the fixed-effect estimator (tau2 = om2 = 0) or low-heterogeneity fits, any study with SE <= 0.00316 (var <= 1e-5, common in large field experiments) has (Ph @ Psi @ Ph) eigenvalues <= 1e-10, so sym_pow returns 0, setting Ai = 0 and silently dropping that study's residual from V2 and df. The same happens in CHE for within-study components when om2 is near 0 and (1 - rho) * var <= 1e-5 (e.g. rho = 0.9 with SE <= 0.01).

**Fix:** In sym_pow(), drop the absolute 1.0 floor and use a purely relative threshold when w.max() > 0 (w = np.where(w > 1e-10 * w.max(), w, 0.0) if w.max() > 0 else np.zeros_like(w)). In robust(), compute Ph_inv = sym_pow(Si, 0.5) and WiAi = Ph_inv @ sym_pow(Ph_inv @ Psi @ Ph_inv, -0.5) @ Ph_inv, then set v = Xi.T @ WiAi @ ei and gs.append(IHi.T @ WiAi @ Xi @ M). This makes the inner eigenvalues dimensionless in [0, 1] and matches clubSandwich exactly.

### numbers_in extracts prose words and compound-number fragments from raw sentences and quotes

`scripts/extraction/claims.py:361` · methods · confidence 0.98

```
for w in re.findall(r"[A-Za-z]+", text.lower()):
```

Unlike abstract numbers (filtered by step 1 to finding quantities), numbers_in() is called directly on raw introduction sentences (lines 390 and 460) and raw estimate quotes (lines 379-381). Matching every word in WORDS turns ordinary English words such as 'one' ('one of the main findings', 'one's'), 'two' ('two treatment arms', 'two weeks'), and compound-number pieces ('twenty-one' -> 1.0, 'one-third' -> 1.0, 'two-thirds' -> 2.0, 'one hundred' -> 1.0) into stated or printed quantities. A qualitative introduction sentence containing 'one' sets intro_has_number=True (inflating counts['intro_gives_number']), adds bogus entries to number_checks (distorting counts['numbers_stated'] and counts['numbers_found']), and can spuriously match 'one' in quote/text_quote to fire false 'every stated number printed, but not called exact' flags.

**Fix:** Restrict WORDS matching to the LLM-extracted claim['numbers'] rather than raw prose in introduction sentences or quotes (and ask step 1 to return finding numbers from matched introduction sentences too), and guard against hyphenated/compound number phrases like 'twenty-one' or 'one-third' instead of splitting on non-letters.

**Checked:** real, a stored result is affected (claims.json and claims.md of 28 papers (number_checks, numbers_found, flag; intro_gives_number 75 -> 62 over all papers). Example: 381181c99ffb sentence A8: 'one' from 'On the one hand' (I43) and 'two' (I47) are its stated numbers. Diagnostic only: nothing of it reaches the record, and study_summary.py already sets the count words aside (COUNTS).). **Status:** open: diagnostic only.

numbers_in('one of the main findings') returns 'one', 'two treatment arms over two weeks' returns two twos, 'twenty-one tasks and one-third of workers' two ones. In the stored claims.json 62 number-check entries in 28 papers come from a number word in an introduction sentence, nearly all prose ('all three experiments', 'two months of tenure', 'On the one hand', 'the fourth quarter of 2021'); 22 are counted as found. Recomputed without number words in introduction sentences and quotes: stated 1,100 -> 1,038, found 580 -> 556, 8 flags change, and 13 of the 75 result sentences counted as 'given a number by the introduction' have no digit there.

### Cache key omits neutral card text and thinking budget, serving stale complexity labels

`scripts/extraction/complexity_binary.py:78` · data-safety · confidence 0.98

```
runs[r] = cached_call(cache, client, f"card:{c['id']}:run={r}", prompt(), card_text(c), SCHEMA, model=model, max_tokens=20000)
```

The cache folder (complexity_binary_{phash()}_{a.model}) hashes only prompt() and SCHEMA, and the cache key f"card:{c['id']}:run={r}" includes only the card ID and run label. Neither includes a hash of card_text(c) (unlike complexity.py, which hashes the four task descriptions). Whenever a task's neutral card is corrected or regenerated under the same task ID, cached_call silently returns the stale complexity scores from the old card text. In addition, --thinking is omitted from the cache path and key, and is silently ignored in non-batch mode on line 102.

**Fix:** Include a content hash of card_text(c) in the cache key (e.g. f"card:{c['id']}:{card_hash}:run={r}"), include a.thinking in the cache directory or key, and either pass thinking_budget in non-batch mode or reject --thinking without --batch.

**Checked:** real, nothing stored is affected.

Read: the key is card:<id>:run=<r> under a folder hashed from prompt and schema only (l. 68-78); the card text and the thinking budget are in neither, and --thinking is not passed on a live run (l. 102). Stored: the 308 answers of labeling/llm/complexity_binary_b233dc10d4_gemini-4-neon all come from the one batch cxbin-neon-20261127 (thinking 16384, submitted 27 Nov 17:17); the newest file in labeling/complexity/cards_neutral/ is of 27 Nov 02:06, so no card changed after it was scored.

### Two-stage unit subsampling breaks all paper-level share statistics

`scripts/extraction/ppi.py:184` · methods · confidence 0.98

```
f_lab = np.array([(1.0 if ml_agg.get(r, (0, 0))[1] > 0 else 0.0) if unit == "row" else ml_agg.get(r, (0.0, 0))[0] for r in lab])
            y_lab = np.array([(1.0 if h_agg.get(r, (0, 0))[1] > 0 else 0.0) if unit == "row" else h_agg.get(r, (0.0, 0))[0] for r in lab])
```

Every share statistic in default_specs uses unit='row' with model_lab_rows and human_rows restricted to the sampled units of each paper, weighted by _w = U_i/u_i. Evaluating the nonlinear indicator 1.0 if agg[1] > 0 else 0.0 discards _w: f_all checks whether any unit in the whole paper satisfies cond(r), whereas f_lab and y_lab only check whether a sampled unit does. Whenever a multi-unit paper has u_i < U_i, E[f_lab] < E[f_all] and E[y_lab] < truth (e.g. if 1 of 4 units has a secondary outcome in every paper and 1 unit is sampled, y_lab.mean() and f_lab.mean() are ~0.25 while f_all.mean() is 1.0), severely biasing both classical and PPI share estimates even for a perfect model.

**Fix:** Paper-level presence indicators require all units of each labelled paper to be verified (one-stage paper validation) rather than unit subsampling; restrict paper-level share estimates to fully verified papers or redefine them as unit-level shares (ratios of linear unit sums) where Horvitz-Thompson weighting is unbiased.

**Checked:** real, nothing stored is affected.

For a share, f_all is 'any model row of the paper meets the condition' while f_lab and y_lab ask the same of the sampled units only, and the 0/1 indicator ignores the expansion weight _w. Constructed through estimate(): every paper has one secondary-outcome unit among four, the model is perfect, one unit is verified in 40 of 200 papers -> classical 0.30, PPI 0.88 [0.86, 0.91], truth 1.00. labeling/ppi_estimates.json (2 Nov) was computed with 0 labelled papers: all 73 estimates are the model-only value with badge ai_only, so this code path never ran on stored data; PPI was dropped on 18 Nov and nothing imports ppi.py.

### Cross-task collisions in needs_of drop outcomes and mix reference arm descriptions

`scripts/extraction/ref_means.py:87` · bug · confidence 0.98

```
k = (V(r.get("vs_arm")), norm_s(str(V(r.get("measure")) or "")), norm_s(str(V(r.get("subgroup")) or "")), norm_s(str(V(r.get("horizon")) or "")))
```

In needs_of(rec), both seen (line 68) and arms (lines 64-67) are scoped across all tasks of a paper, yet arm_id values (such as 'C' or 'T1') are per-task (cf. extract.canon_arm_ids and pull.diff_records) and k omits task_id. In any multi-task paper where Task 1 and Task 2 share an arm_id and measure the same outcome (e.g. completion time or quality score), k from Task 2 hits seen from Task 1 and Task 2 is silently skipped, so its reference mean is never extracted for meta.py. Even when Task 2 has a different measure name, arms.setdefault(V(a.get('arm_id')), a) attaches Task 1's arm_label and arm_description to Task 2's prompt.

**Fix:** Move both arms and seen inside the 'for t in rec["tasks"]:' loop (just like base on line 71), or key both by (V(t.get('task_id')), arm_id) and include V(t.get('task_id')) in k.

### classify() lets methods and results block appendix, dropping post-reference appendices in body_lines()

`scripts/extraction/sections.py:57` · bug · confidence 0.98

```
hit = hit or kind if kind not in ("intro", "literature") else (hit or kind)
```

Both branches of the ternary expression are identical ('hit or kind'), so the earliest matching kind in KEYWORDS wins rather than later entries (contradicting the comment on line 27). Because methods and results precede appendix in KEYWORDS and line 58 only overrides intro or literature, appendix can never override methods or results. This makes 'additional (results|analyses)' in the appendix regex (line 35) unreachable and classifies headings such as 'Appendix: Additional Results', 'Supplementary Methods', or 'Appendix A: Experimental Design' as methods or results instead of appendix. In body_lines() (line 111), post-reference recovery checks strictly for k == 'appendix', so those appendices are silently dropped.

**Fix:** Allow appendix (and later KEEP kinds as intended) to override earlier methods or results matches in classify() — e.g. return 'appendix' whenever the appendix pattern matches (unless references or discussion matched), or let later KEEP kinds overwrite hit.

**Checked:** real, nothing stored is affected.

classify('Appendix: Additional Results') returns 'results', 'Supplementary Methods' and 'Appendix A: Experimental Design' return 'methods': both arms of the conditional are `hit or kind`, so the first kind wins, against the comment on line 27. Over the texts of the 122 extracted papers, with the appendix winning: 17 papers have a heading reclassified, cut() returns the same text for all 122 (methods, results and appendix are all kept), body_lines() differs in 4 papers (186 appendix lines between the appendix heading and its first table; scan() already counts tables after the references as the appendix), and sentences.checks() gains 5 candidate sentences in 3 papers (7c28763e769d, d1c4da812d67, f9738f4c488e). No record, count or decision depends on it: only the list of candidate sentences beside a design cell in an import would be longer.

### Single-heading fallback mode drops sections instead of keeping text to references

`scripts/extraction/sections.py:148` · bug · confidence 0.98

```
state = "keep" if starts[i] in KEEP else "drop"
```

When only one of methods or results is recognised in a paper, cut() sets report['mode'] to 'from the first kept heading' and the module docstring promises that 'the text from that heading to the references is kept'. However, the loop runs the exact same state machine as the two-heading mode, switching state to 'drop' on any heading outside KEEP (such as intro, literature, or discussion). For example, if a paper has '2. Experimental Setup' (methods), '3. Hypotheses' (literature), and an unrecognised results heading like '4. Effect of AI on Output', state flips to 'drop' at section 3 and silently discards the entire results section.

**Fix:** When report['mode'] == 'from the first kept heading', once the first heading in KEEP is reached, keep all subsequent lines until a 'references' heading is encountered (and resume keeping on 'appendix' headings after references) rather than dropping on intro, literature, or discussion headings.

**Checked:** real, nothing stored is affected.

cut() runs the same keep/drop loop in both modes, so in 'from the first kept heading' mode a later introduction, literature or discussion heading drops text, although the module docstring (lines 12-13) says the text up to the references is kept. Of the 122 extracted papers 4 are cut in that mode: in 3 nothing between the first kept heading and the references is dropped; in 3cd43a897d0a the subsection '1.1. Related Literature' (1,867 characters) is, which the module means to drop anyway. No results section is lost in the stored texts (cut_paper feeds task_card.py and the retired passages.py).

### Records where only t1_n differs are marked resolved and written with t1_n = -1

`scripts/screening/adjudicate_ui.py:150` · bug · confidence 0.98

```
function resolved(r,st){if(r.coders.length<2)return false;const f=finals(r,st);return r.tiers.split('|').every(t=>tierDone(f,t))}
```

resolved(r, st) checks only whether every tier has a criterion verdict and never checks t1_n. When two coders agree on all T1 criteria but disagree on t1_n (category 'recorded', e.g., 150 vs 300), t1n(r, st) returns '' while resolved(r, st) is immediately true. The UI shows 0 open for 'only t1_n differs', skips them in 'unresolved only' and nextUnresolved(), exports resolved: 1 with t1_n: '', and --collect passes '' to parse_n() (line 311), silently writing t1_n = '-1' (not stated) into labels_reference.csv instead of either coder's sample size.

**Fix:** In resolved(r, st), when 'T1' is in r.tiers and verdict(f, 'T1') !== 'exclude' (or whenever r.category === 'recorded'), require t1n(r, st) !== '' before returning true, and also reject unresolved T1 sample-size disagreements in write_reference().

**Checked:** real, a stored result is affected (16 T1 rows of screening/abstract/labels_reference.csv (and ref_t1_n in screening/abstract/T1/labels.csv) say t1_n = -1 (not stated) where at least one coder read a sample size: 14 a number against none, 2 two different numbers (0f58b1319001: coders 70 and 120, reference -1, all four criteria true). In 25 of the 26 other records where the coders' sizes differ the reference is -1 as well (opened by the adjudicators; the page never asks for the size). t1_n is a recorded field: no decision, table or figure reads the reference's value.). **Status:** open: 16 reference rows carry t1_n -1; nothing reads the field.

Ran the page script on a constructed record (both coders all true, t1_n 150 and 300): the export row has resolved 1, adjudicated_at null and t1_n '', and write_reference turns '' into -1 (parse_n). In the adjudication export of 16 Oct (git c63f0eba~1) all 16 records of the queue 'only t1_n differs' have t1_n '' and were never saved; labels_reference.csv holds -1 for all 16.

### reviewer_tier tokens are not stripped or uppercased, silently excluding approved tiers

`scripts/screening/apply_n_rule.py:52` · bug · confidence 0.98

```
tiers = [t for t in (rv.get("reviewer_tier") or "").replace(",", "|").split("|")
```

Line 53 filters with 'if t.strip()' but line 52 keeps the unstripped token t. If a reviewer enters 'T1, T2' (with a space after the comma), ' T1 ', or lowercase 't1' in review_queue.csv, tiers becomes ['T1', ' T2'] or ['t1'], so 't in tiers' on line 56 evaluates to False for 'T2' (or 'T1') and silently excludes a reviewer-approved tier from the final inclusion CSVs and summary.json.

**Fix:** Normalize tokens with [t.strip().upper() for t in (rv.get('reviewer_tier') or '').replace(',', '|').split('|') if t.strip()] and validate that every resulting tier is in TIERS.

**Checked:** real, nothing stored is affected.

Called apply_n_rule.main() on a constructed input with FULLTEXT_DIR pointing into the scratch directory: reviewer_tier 'T1, T2' kept T1 only, and 't1' kept nothing. apply_n_rule.py belongs to the earlier one-run protocol: its inputs (fulltext_decisions.jsonl, review_queue.csv) and its outputs (final/summary.json, T1_includes_*.csv) exist nowhere in the working tree or in the git history, and the flow figure is built by scripts/search/paper_tables.flow_counts from other files.

### Same-day adjudication edits and reversals are silently discarded by >= day check

`scripts/screening/calibration_gold.py:87` · bug · confidence 0.98

```
if old and (str(old["value"]) == val or old["decided_at"] >= day):     # decided since the export: the ledger wins
```

day is a 10-character YYYY-MM-DD date (line 56), and decided_at is stored at the same day granularity. Because fold_export (line 87) and gold_rows (lines 111 and 125) compare old["decided_at"] >= day instead of strictly >, any adjudication edit or reversal exported on the same calendar day as an earlier decision (for example, running calibration_gold.py after an export, noticing a mistake, fixing it in Metalens, re-exporting the same day, and re-running) is silently skipped in fold_export and overridden by the stale ledger value in gold_rows. Likewise, resolving a same-day 'open' decision is never written to calibration_decisions.csv.

**Fix:** Change >= day to > day in fold_export (str(old["value"]) == val already prevents re-appending identical same-day decisions) and in gold_rows (preferring d only when d["decided_at"] > day or d["value"] == e_val, and similarly for t1_n), or compare full ISO timestamps instead of 10-character dates.

**Checked:** no defect.

The tie rule is stated on the line itself ('decided since the export: the ledger wins') and the stored ledger relies on it: recomputing gold v1 in memory from the historical ledger, adjudication export and prefill reproduces calibration_gold.csv exactly (0 differing cells), and three cells (t1_work_outcome of 0ae57f3a2520, 4f69f336a666, e30f80a03b9c) carry a hand-written decision 'false' dated 31 Oct, the export's own day, after the export's 'true'. With the lead's '>' all three would flip back to the export's value. The case the lead describes (a second export on the same day changing a folded cell) does not occur: fold_export on the stored state adds nothing.

### threshold_flags checks R3a using n_people_lower instead of the upper bound

`scripts/screening/calibration_review.py:354` · methods · confidence 0.98

```
n = u.get("n_people_lower")
```

Rule R3a (lines 75-77) explicitly specifies that for team-size ranges the review takes the bound that lets the paper in (for example, 50 teams of 2 to 5 people pass because 5 x 50 > 200). However, RULE_PROMPT (line 157) and RULE_SCHEMA (line 138) only extract n_people_lower (the lowest number of people the text supports), and threshold_flags compares n_people_lower < 200 (lines 354-356). Any included team-unit paper whose team-size range straddles 200 (such as 50 teams of 2 to 5 people, where lower = 100 and upper = 250) is falsely flagged as failing R3a.

**Fix:** Add n_people_upper to RULE_SCHEMA and RULE_PROMPT (the upper bound of people supported by the text when team size is a range, else equal to n_people_lower), and test u.get("n_people_upper") < 200 in threshold_flags while retaining n_people_lower for R5.

**Checked:** real, nothing stored is affected.

Read threshold_flags and RULE_SCHEMA: only n_people_lower is asked for and compared with 200, although R3a takes the bound that lets the paper in. The four stored threshold_team flags (calibration_review.csv in the history) are papers of 8, 84, 48 and 16 people, none with a range that straddles 200. The script belongs to the first full-text calibration round, whose working files (the coders' Metalens exports, calibration_labels.csv, calibration_decisions.csv, calibration_T1.csv) were removed from the repository on 21 Nov 2026 (commit ea0eb2d1); it cannot run today, and its result survives only as gold v1 inside calibration/labels_reference.csv.

### Unconditional append of all scanned records overwrites --ids-scored papers and pollutes partial/pass-2 summaries

`scripts/screening/fulltext_judge.py:650` · data-safety · confidence 0.98

```
results += [{"record_id": r, "status": "scanned"} for r in scanned]
```

kept_with_text() populates scanned with every kept record in the tier whose status.csv entry has text_ok == "0" and a .txt file on disk, regardless of --ids or --limit. First, if a user explicitly passes such a record via --ids, lines 604-609 add it to recs and pay for Gemini calls to score it, appending a status "done" record to results; line 641 then appends {"record_id": r, "status": "scanned"} after it, and line 649's dict comprehension ({r["record_id"]: r for r in results}) silently overwrites the freshly scored result with status "scanned". Second, on any partial run (--ids or --limit) - including FULLTEXT_PASS=2 runs over sample-size gate survivors - line 641 injects every scanned record from the full tier into fulltext_scores.jsonl and fulltext_scores.csv, overwriting any previously scored entries for those IDs.

**Fix:** Only append the full scanned list when neither --ids nor --limit is set (if not a.ids and not a.limit:); if --ids is given, only append a scanned record if it is in want and not already present in results.

**Checked:** real, nothing stored is affected.

Read main(): the scanned list is appended whatever --ids or --limit say, and the later dict keeps the 'scanned' entry over a scored one. Today the list is empty: data/pdfs/status.csv has no row with text_ok = 0 (772 rows at 1, one blank) since the OCR of 1 Nov, and both score files hold only status 'done' (599 rows in T1/, 375 in other_criteria/, all 211 survivors scored).

### Default MODEL is a Gemini model while script only uses the Anthropic SDK

`scripts/screening/fulltext_screen.py:45` · bug · confidence 0.98

```
MODEL = "gemini-3.1-pro-preview"      # the model every run used; pass --model to change it
```

fulltext_screen.py has no Gemini client or backend: screen() (lines 206-291) and screen_one() (lines 294-301) call anthropic.Anthropic() exclusively (count_tokens, messages.batches, messages.stream). Running with the default --model sends "gemini-3.1-pro-preview" to the Anthropic API, failing immediately on any non-mock run. In addition, fulltext_review.py imports MODEL as its default --model (lines 40 and 125), so running fulltext_review.py without --model looks for a gemini-3.1-pro-preview store directory that will not match real Anthropic runs.

**Fix:** Set MODEL to the Anthropic model used for full-text screening (matching the SDK calls and docstring), or wire up llm_screen.py's Gemini backend (backend_for, gemini_client, run_gemini, run_gemini_batch) in fulltext_screen.py.

**Checked:** real, nothing stored is affected.

screen() and screen_one() build anthropic.Anthropic() only, while MODEL has been 'gemini-3.1-pro-preview' since commit 1636a7bb (20 Oct, 'instead of a never-run Claude name'); a run without --model or --mock would send a Gemini name to the Anthropic API. fulltext_screen.py is the earlier one-run protocol (fulltext_judge.py's docstring says so): screening/fulltext holds no store named <hash>_<model>_<effort>, no batches.jsonl and no fulltext_decisions.jsonl, in the tree or in the history, so no stored run came from it.

### Default MODEL is Gemini while the script only calls the Anthropic API

`scripts/screening/fulltext_screen.py:45` · bug · confidence 0.98

```
MODEL = "gemini-3.1-pro-preview"      # the model every run used; pass --model to change it
```

MODEL defaults to 'gemini-3.1-pro-preview', contradicting the docstring ('one Claude Opus 5.5 run per paper') and crashing every default non-mock run because screen() (lines 206-291) and screen_one() (lines 294-301) only instantiate anthropic.Anthropic and pass model to client.messages.count_tokens, client.messages.batches.create, and client.messages.stream with Anthropic output_config.

**Fix:** Either restore MODEL to the intended Anthropic Claude model ID or add Gemini backend dispatch (matching llm_screen.backend_for) for count/sync/batch calls.

**Checked:** real, nothing stored is affected.

Duplicate of lead 42: the default model is a Gemini name and the only client is Anthropic's. fulltext_screen.py is the earlier one-run protocol (fulltext_judge.py's docstring says so): screening/fulltext holds no store named <hash>_<model>_<effort>, no batches.jsonl and no fulltext_decisions.jsonl, in the tree or in the history, so no stored run came from it.

### Batch rerun resubmits all papers just collected from an ended batch

`scripts/screening/fulltext_screen.py:245` · data-safety · confidence 0.98

```
for rec, tiers, text, _ in todo if f"{rec['record_id']}__r1" not in pending]
```

todo is constructed on lines 185-192 before checking existing batches. When a user reruns --batch to collect a finished batch (as line 254 instructs), lines 237-239 call _collect(client, store, e) without adding e['custom_ids'] to pending, and line 245 never re-checks store.done(rec['record_id']). Every paper just collected from the ended batch is therefore immediately submitted again as a brand-new batch, doubling API spend (or repeating on every --submit-only/--no-wait rerun) and appending duplicate run-1 entries to the store.

**Fix:** Collect ended batches before building todo (or re-filter reqs with 'and 1 not in store.done(rec["record_id"])'), and avoid running token-count cost estimation or failing the $5 confirmation gate when only collecting an already-submitted batch.

**Checked:** real, nothing stored is affected.

Duplicate of lead 22: papers collected from a finished batch are submitted again because reqs is filtered on pending only. fulltext_screen.py is the earlier one-run protocol (fulltext_judge.py's docstring says so): screening/fulltext holds no store named <hash>_<model>_<effort>, no batches.jsonl and no fulltext_decisions.jsonl, in the tree or in the history, so no stored run came from it.

### Rerunning identity.py restores dropped copies without unfolding canonical records

`scripts/screening/identity.py:331` · data-safety · confidence 0.98

```
entries += [e for e in restored if e["record_id"] not in have]
```

Lines 316-331 restore previously folded duplicates from pool_dropped.jsonl so that rerunning with tighter thresholds or changed preferences starts from the same unmerged records. However, the canonical records loaded from pool.jsonl were mutated in place by fold() (lines 183-211) on the earlier run and are never unfolded. Because canon["dois"] still contains the restored record's DOI(s) (line 185) and canon["arxiv_id"] may hold its arXiv ID (line 191), decide() immediately matches ids_of(e1) & ids_of(e2) (line 134) and forces them back together as "same DOI or arXiv id" regardless of threshold changes. Even when a restored copy had no DOI/arXiv ID and is unlinked on rerun, canon permanently retains its merged_ids, retrieved_by tiers, sources_by_tier, venues, abstract, predatory_list, and dropped_tiers.

**Fix:** Keep an unmodified pre-identity pool snapshot (e.g. written by build_pool.py) as the input to identity.py on reruns, or record per-canonical pre-fold fields so canonical entries are cleanly reset before calling link().

**Checked:** real, a stored result is affected (The recorded reason of 209 dropped records (88 with T1, 127 with T3) in data/abstracts/pool_dropped.jsonl and the per-tier dropped files is 'same DOI or arXiv id' where the link was a shared abstract or title, e.g. 01a43e70d655 (doi 10.70594/brain/17.2/9) under 2ecbf984b9d7 (own doi 10.5281/zenodo.20594722): the rule itself says 'same abstract'. Pool membership and the 103 T1 duplicates of Figure 1 do not change.). **Status:** open: the recorded reason of 209 dropped duplicates; membership unchanged.

pool_dropped.jsonl gives 'same DOI or arXiv id' for 212 of its 247 duplicates; for 209 of them the copy's DOI is not the canonical's own and stands in the canonical's dois only because fold() put it there, so the stored file is the product of a rerun over an already folded pool, where line 134 re-links whatever was folded before. With the ids left out, decide() links all 247 to their group on title and abstract at today's thresholds, and an in-memory replay of main() returns the same 247 duplicates (two groups change surviving id, for another reason: see the report).

### Failed cloud writes are never retried on the next change and lastError is cleared by other records

`scripts/screening/label_mobile.py:262` · data-safety · confidence 0.98

```
if (lastError) { dot.classList.add("err"); note.textContent = "Some labels have not reached your account yet (" + lastError + "). They are kept in this browser and are sent with your next change, or when you reload the page." }
```

When write(idA) fails (leaving idA in pending and setting lastError), editing another record idB in change() (lines 218-226) only calls queueWrite(idB) and never calls flushPending() (which only runs once on the initial snapshot, line 412). When write(idB) succeeds, line 250 clears lastError = "" globally even though idA is still unsent in pending. Contrary to the status message, idA is never sent on the next change, the status indicator switches from red error to a permanent yellow "Saving to your account..." with nothing in flight, and if the coder switches devices or finishes without reloading on the same browser, idA's labels are missing from the remote store collected by --collect.

**Fix:** Call flushPending() after a successful write() whenever pending.size > 0 (and from change() when other records are pending without active noteTimers, as well as on the window "online" event), and only clear lastError once all retries succeed or no writes are failing.

**Checked:** real, nothing stored is affected.

Ran the page's save code against a stub store: after a failed write of record A, a change on B sends B only, clears lastError, and the status reads 'Saving to your account…' with nothing in flight; A goes out only through flushPending, that is on reload. A stays in the browser's copy and in the page's JSON export. The only mobile pages ever built were for T3 batch 2 (git history); that batch's coder exports (git ab1e5c7a~1) are JSON exports of the page's own copy, not a read-back of the store (no *_mobile.json exists in the history), and hold 67 of 67, 67 of 67 and 65 of 66 records complete; the one open record carries the coder's note and was adjudicated.

### localStorage write failure warning is immediately overwritten and labels are silently lost

`scripts/screening/label_ui.py:93` · data-safety · confidence 0.98

```
function save(r,st){st.last_changed=new Date().toISOString();if(complete(st,r)&&!st.labelled_at)st.labelled_at=st.last_changed;LS.set(key(r.id),JSON.stringify(st));status('saved '+st.last_changed.slice(11,19));progress()}
```

When localStorage.setItem fails (e.g., disabled storage, private mode, strict file:// policy, or quota exceeded), LS.set (line 87) writes a warning into #status ('cannot save in this browser — export often'), but save() immediately overwrites #status with 'saved HH:MM:SS'. Worse, LS has no in-memory fallback: on the subsequent render(), load(r.id) returns blank(), discarding every click, and export JSON/CSV (rows(), line 128) reads from LS.get() and exports empty records.

**Fix:** Back LS with an in-memory Map fallback so reads and exports preserve the session even when localStorage throws, have LS.set return a boolean indicating whether localStorage persisted, and only call status('saved ...') when it returns true.

**Checked:** real, nothing stored is affected.

Ran the page script with a localStorage that throws: the warning shows at load and again after every criterion click (render() writes the position), so it is not hidden there; after a flag, t1_n or note change the status reads 'saved HH:MM:SS' although nothing was stored. There is no in-memory copy: the label is gone on the next render and the export row is empty. The three batch-1 exports each hold 240 records, 238 of them complete (the other two per coder: one half-labelled, one flagged or untouched), so storage worked for the labels that were collected.

### Anthropic run_batch re-submits every run it just collected

`scripts/screening/llm_screen.py:453` · bug · confidence 0.98

```
todo = [(rec, k) for rec, k in todo if f"{rec['record_id']}__r{k}" not in pending_ids]
```

In screen(), todo is built before run_batch() collects finished batches. When an earlier Anthropic batch has ended, lines 446-447 collect its answers into store and do not add its custom IDs to pending_ids. Line 453 then filters todo only against pending_ids without checking store.done(rec['record_id']) (unlike run_gemini_batch at line 233). On any follow-up invocation that collects a finished batch (including --batch --no-wait), every request just collected is immediately re-submitted as a duplicate batch, doubling API cost and appending duplicate lines with the same run number into <rid>.jsonl.

**Fix:** Pass retry_errors into run_batch() and exclude runs already settled in store: todo = [(rec, k) for rec, k in todo if f"{rec['record_id']}__r{k}" not in pending_ids and k not in store.done(rec['record_id'], retry_errors)], while also tracking IDs collected in this call so newly errored runs are not immediately re-submitted.

**Checked:** real, nothing stored is affected.

Called run_batch with a stub client whose earlier batch has ended: it collects the 2 answers and submits the same 2 custom ids again, because todo was built before the collection and is filtered on pending_ids only (the Gemini path, line 233, also filters on store.done). Both stored run sets are Gemini (17,915 direct runs under t1v0; 42,725 batch and 1,000 direct runs under t3v1), no record has a run number twice, and batches.jsonl lists Gemini jobs only.

### consolidate() and score() ignore unit == 'not_applicable', diverging from score_set3() and the coding rule

`scripts/screening/n_sample.py:354` · inconsistency · confidence 0.98

```
return "" if not h else "cannot tell" if h.startswith("cannot") else "over" if h.startswith("yes") else "not over"
```

The labelling instructions (line 178) state that papers whose outcomes are measured per recipient/document/record rather than per work unit are coded unit='not_applicable' and fail the criterion. score_set3() (lines 419-423) enforces this by returning 'not per unit' (excluded, not 'over') whenever unit == 'not_applicable'. In consolidate() (lines 352-354) and score() (lines 467-473), unit is ignored. Any paper marked unit='not_applicable' with over_200='yes' is therefore counted by consolidate() as a 'wrong exclusion' in audit_strict/audit_extension (inflating k1/k2 and the reported 95% audit bound), 'pass confirmed' in pass_check, and 'pass' in decision when dec3 is absent; if marked over_200='cannot tell', it is counted as unclear (u) rather than excluded as not per unit, altering b_drop.

**Fix:** Extract a single shared human(s) helper used by consolidate(), score_set3(), and score() that returns 'not per unit' when (s.get('unit') or '').strip() == 'not_applicable', and map 'not per unit' to 'exclusion confirmed' (audits), 'wrong pass' (pass_check), 'exclude' (decision), and not-over (pilot/score).

**Checked:** real, nothing stored is affected.

consolidate() and score() ignore the unit where score_set3() returns 'not per unit'. In the reader's three exports unit = not_applicable occurs in the pilot only (7 labels: 6 with over_200 empty, 1 'no'), never with 'yes' or 'cannot tell', and never in set 2 or 3. Rebuilding labels_reference.csv in memory with consolidate()'s logic gives the stored 188 rows exactly.

### Stale .txt from a rejected or removed PDF is silently kept when a replacement PDF is placed

`scripts/screening/zotero_import.py:250` · bug · confidence 0.98

```
dst, _ = place(src, rid, a.link, a.force)
```

When a wrong PDF is rejected and removed from data/pdfs/pdf/<rid>.pdf (handled at lines 274-276), its extracted text at data/pdfs/txt/<rid>.txt is left on disk. When the replacement PDF is later imported via --csv (or zotero_library.py, which runs without --force) or --scan, place() copies the new PDF and returns (dst, True), but line 250 discards the placed flag and line 258 (and line 268 in --scan) calls extract(rid, a.force) with force=False. Inside extract() (line 155), txt.exists() and not force is True, so it never extracts the new PDF and marks pdf_found=1 with the old wrong document's text.

**Fix:** Capture dst, placed = place(src, rid, a.link, a.force) and call extract(rid, a.force or placed); also unlink TXT / f"{rid}.txt" when a removed PDF is detected at lines 275-276, and in extract() re-extract whenever pdf.stat().st_mtime > txt.stat().st_mtime.

**Checked:** real, nothing stored is affected.

extract() returns the text on disk whenever one exists and force is off (called in scratch with an old text and a new PDF: the PDF is never opened), and place()'s 'placed' flag is dropped at line 250. For the five records whose rejected PDF was replaced (6933be654d01, a3f8f86f8131, c2ee9284bb7d, c7a02562a698, 0510e1fe0707) the page count and the first page of data/pdfs/txt match the PDF now in place; the rejected texts were moved to data/pdfs/rejected with their PDFs, and none of the 807 PDFs is newer than its text.

### CSV parser strips newlines inside multi-line quoted fields, gluing words together

`scripts/search/import_manual.py:123` · bug · confidence 0.98

```
rows = list(csv.DictReader(text.splitlines()))
```

Passing text.splitlines() to csv.DictReader removes line terminators before CSV parsing. When a quoted field—such as a multi-paragraph abstract exported from Scopus or entered in the manual CSV template—spans multiple lines, Python's csv.reader concatenates continuation lines directly without whitespace, fusing the last word of one line with the first word of the next (e.g. 'randomized' followed by a newline and 'experiment' becomes 'randomizedexperiment'). This breaks exact word-bounded matching in localfilter.refine and can silently drop relevant papers.

**Fix:** Pass io.StringIO(text) (or text.splitlines(keepends=True)) to csv.DictReader so embedded newlines inside quoted fields are preserved and later normalized to spaces.

**Checked:** real, nothing stored is affected.

parse_csv on a constructed CSV whose quoted abstract spans three lines returned 'We ran a randomizedexperiment with 300 workers.Productivity rose.', and the record then failed a filter that needs 'randomized experiment'. Every export under data/search/manual/exports and exports_archive is .ris; no .csv export was ever imported (hand_template.csv is a header line outside exports/).

### in_window ignores the month for YYYY-MM dates and keeps post-cutoff records

`scripts/search/localfilter.py:99` · bug · confidence 0.98

```
if len(v) >= 4 and v[:4].isdigit():
```

in_window checks len(v) >= 10 (line 95) for full ISO dates and then falls straight through to a year-only check (int(v[:4]) <= d1.year, lines 97-98). Records with YYYY-MM dates (length 7) — which EconPapers/CEPR emits by default (_ep_parse) and Crossref/ILO emits whenever only year and month are present (_cr_record) — therefore skip month comparison. Any CEPR or ILO paper published in a later month of d1.year (for example, date='2026-11' when d1=date(2026, 9, 30)) is kept outside the closed search window, inflating corpus counts and downstream screening pools.

**Fix:** Insert a YYYY-MM check between the length-10 and length-4 checks: if len(v) >= 7 and v[4] == '-' and v[:4].isdigit() and v[5:7].isdigit(): return v[:7] <= str(d1)[:7].

**Checked:** real, nothing stored is affected. **Status:** fixed 30 Nov 2026.

in_window({'date': '2026-11'}, date(2026, 10, 4)) returns True. Stored data: all 5,181 CEPR pages carry year-month dates, the latest 2026-09 (harvest of 6 Oct); ILO has 7 year-month dates, none after the window; no result file holds a year-month date in or after 2026-10. A re-run from the caches returns the same records; a re-run with --refresh would keep CEPR papers dated October to December 2026 that match the terms.

### Year-sliced cache treats mid-year snapshots as complete after New Year

`scripts/search/s2_search.py:133` · data-safety · confidence 0.98

```
m["retrieved"] >= m["expected"] and y < this_year))
```

cached_pull() marks a cached year y as reusable whenever m['retrieved'] >= m['expected'] and y < date.today().year, without checking when year y was actually harvested (m['harvested_at']). If a search ran in October 2025 (caching 2025.jsonl up to October 2025 with retrieved == expected) and the living review re-runs in January 2026 without --refresh, 2025 < 2026 is True, so 2025.jsonl is silently reused and all papers published in November-December 2025 are permanently missed.

**Fix:** Require a cached year y to have been harvested after year y ended before treating it as reusable, e.g., date.fromisoformat(m['harvested_at'][:10]) > date(y, 12, 31) (in addition to y < this_year and m['retrieved'] >= m['expected']).

**Checked:** real, nothing stored is affected.

The code is as described: a year is reused when retrieved >= expected and y < this year, whenever it was pulled. In the 24 stored query caches (120 year slices) every 2022-2025 slice was pulled in 2026, after its year had ended, and any online run this year pulls 2026 again, so nothing stored is affected. From 1 January 2027 a run without --refresh would take the 2026 slices of September and October 2026 as complete.

### RateLimitError swallowed as SourceError permanently caches truncated backward citations

`scripts/search/snowball.py:126` · data-safety · confidence 0.98

```
except SourceError:                                      # the batch form refused: one by one
```

RateLimitError inherits from SourceError (scripts/search/sources/base.py). When OpenAlex's quota is exhausted during the backward-citation loop in fetch_seed(), line 126 catches RateLimitError as SourceError, falls back to 50 individual requests per chunk against the exhausted API, swallows every subsequent RateLimitError on line 132, leaves out['backward'] empty or truncated, and writes that incomplete JSON to RAW / f'{wid}.json' (line 136). Because line 112 skips any seed whose file exists, resuming --fetch never re-fetches those missing backward citations, and fetch_all()'s except RateLimitError handler (line 147) never fires for that seed. The same pattern in resolve() (lines 87 and 96) swallows RateLimitError, marking every remaining study NOT FOUND and overwriting seeds.json.

**Fix:** Explicitly re-raise RateLimitError before catching SourceError ('except RateLimitError: raise') in fetch_seed() (lines 126 and 132) and in resolve() (lines 87 and 96), and avoid writing the seed cache file unless all chunks completed without quota errors.

**Checked:** real, nothing stored is affected.

Reproduced with stand-in request functions and the cache pointed at the scratch directory: a quota error during the backward step makes fetch_seed try 60 single requests, write the seed file with 0 of 60 references and return without raising; the next call returns that file. In the 114 stored seed files of 24 Nov no chunk looks cut short: 1,964 of 2,127 referenced works with a 2022-or-later OpenAlex id are in the backward lists, no chunk of fifty with five or more such references holds fewer than half, and the seed fetched just before the 2.8-hour pause (W4399163107) has 7 of 9. In resolve() 1 of 115 seeds is unresolved (9a7a19a1d253, no DOI; excluded on review anyway).

### arXiv DOI read from Atom namespace instead of arXiv namespace, always returning None

`scripts/search/sources/arxiv.py:70` · bug · confidence 0.98

```
doi = e.findtext("a:doi", None, NS)
```

NS (line 19) only maps 'a' to the Atom 1.0 namespace (http://www.w3.org/2005/Atom) and 'o' to OpenSearch. In arXiv's Atom API XML, the <doi> element is in the arXiv namespace (http://arxiv.org/schemas/atom, i.e., <arxiv:doi>), not Atom 1.0. Consequently e.findtext("a:doi", None, NS) always returns None, silently discarding the published journal DOI on every arXiv record and breaking DOI-based deduplication against OpenAlex, Crossref, and Semantic Scholar.

**Fix:** Add "arxiv": "http://arxiv.org/schemas/atom" to NS and read doi = e.findtext("arxiv:doi", None, NS).

**Checked:** real, nothing stored is affected.

On a constructed Atom entry with <arxiv:doi>, ArXiv.harvest() returns doi None while arxiv_search._entry, the harvester in use (namespace 'ax'), returns the DOI; 32 of the 247 stored T1 arXiv records carry a DOI. ArXiv.harvest() has no caller: probe.py uses only count().

### Single-study 'other' bucket in by_task yields a zero-width CI and writes invalid JSON NaN into meta.json

`scripts/analysis/meta.py:382` · bug · confidence 0.97

```
keys = labels + (["other"] if any(r["task_label"] not in labels for r in withv) else [])
```

When at least one task_label has >= 3 studies and the remaining rows belong to only 1 study (e.g., 6 writing studies, 3 coding studies, 1 analysis study), line 381 (len(labels) + 1 < len(studies)) passes and line 382 adds an 'other' indicator column that is nonzero for only that single study. Because the GLS coefficient for 'other' fits that cluster's mean with zero residual projection, robust() produces se_cr2 = 0.0, a zero-width 95% CI [pct, pct], and den = 0 -> df = float('nan') (line 205). Because json.dumps() on line 509 permits NaN by default, bare NaN is written into dashboard/data/<release>/meta.json, which is invalid JSON and causes JSON.parse() in the dashboard browser to throw a SyntaxError and fail to render the pooled results.

**Fix:** Only include an 'other' group in by_task when at least 2 (or >= 3, matching the other task groups) distinct studies fall outside labels; if fewer, fit by_task only on rows in labels (or drop 'other' from the model). In addition, return None instead of float('nan') for undefined df in robust() (line 205) and pass allow_nan=False to json.dumps() on line 509 so non-JSON floats can never be written silently.

### consolidate() lets stale outcomes in labels_reference.csv or set3_decisions.csv override labels_set3.json

`scripts/screening/n_sample.py:375` · data-safety · confidence 0.97

```
outcome = dec3.get(rid) or {"over": "pass", "not over": "exclude", "cannot tell": "exclude (unclear)", "": "not decided"}[h]
```

dec3 (lines 359-360) loads set3_decisions.csv or, if absent, prior 'decision' outcomes from labels_reference.csv, and line 375 gives dec3 precedence over the label h read from labels_set3.json. If --consolidate is run before labels_set3.json exists (supported on line 357), labels_reference.csv records outcome='not decided'; on later --consolidate runs after labels_set3.json is added (without set3_decisions.csv), dec3.get(rid) returns the truthy string 'not decided', permanently blocking the new human label from updating outcome. Similarly, after deleting set3_decisions.csv (per line 358's comment) or editing labels_set3.json without re-running --score-set3, stale decisions override updated labels and leave human_over_200 and outcome contradictory.

**Fix:** Compute outcome from the current human label h whenever h is non-empty (using the same not_applicable-aware rule as score_set3), and only fall back to dec3 when h is empty and dec3.get(rid) is neither '' nor 'not decided'.

**Checked:** real, nothing stored is affected.

dec3 (set3_decisions.csv, else the outcomes already in labels_reference.csv) does take precedence over the label, so an old outcome, 'not decided' included, would stick. set3_decisions.csv is absent, and all 38 stored decisions equal what labels_set3.json implies today (5 pass, 21 exclude, 12 exclude as unclear; 0 mismatches, the corrected label 12a1cd676850 included).

### fetch_seed cache never refreshes forward citations and ignores the since parameter

`scripts/search/snowball.py:112` · data-safety · confidence 0.96

```
if path.exists():
```

fetch_seed() immediately returns RAW / f'{wid}.json' whenever the file exists, with no --refresh option and no check on fetched_at or since. In a living-review update cycle (the script's stated purpose, lines 2-4), papers that cite already-included seeds after the seed was first cached are never fetched. In addition, if a seed was initially cached with a later --since (e.g. 2024-01-01) and later fetched with an earlier --since (e.g. 2022-01-01), the narrower cached file is silently returned. Similarly, resolve() (lines 79-80) reuses prior seeds verbatim without refreshing newly indexed referenced_works.

**Fix:** Record and check the cached since date (re-fetching when cached['since'] > since), and add a --refresh or incremental forward-citation update mode (querying from_publication_date:<previous fetched_at> and merging into the cached forward list) for living-review update cycles.

**Checked:** real, nothing stored is affected.

Reproduced: a second fetch_seed call with since=2020-01-01 made no request and returned the cached record with since 2022-01-01. All 114 stored seed files come from the one fetch of 24 Nov 2026 with since 2022-01-01, so nothing is stale yet. At the next update --fetch would return these files unchanged, without any work that cites a seed after 24 Nov, unless the folder is cleared by hand; resolve() likewise keeps a resolved seed's reference list.

### skillSide misclassifies negated or hyphenated low-experience labels as high and drops inexperienced and < N labels

`dashboard/js/calc/who-benefits.js:23` · bug · confidence 0.95

```
const isHigh = HIGH_RE.test(s) || (/\bexperienced\b/i.test(s) && !/less experienced/i.test(s));
```

Because hyphens and spaces are word boundaries, /\bexperienced\b/i matches 'less-experienced', 'not experienced', and 'non-experienced', while neither LOW_RE nor !/less experienced/i catches them, so skillSide returns 'high' for low-experience groups and reverses the comparison. In addition, LOW_RE (line 16) omits 'inexperienced' (present in LOW_FIRST_VS) and hardcodes <\s*10 instead of <\s*\d (while HIGH_RE matches any >), silently dropping subgroups like 'inexperienced' or '< 5 years', and 'low-experienced' matches both isLow and isHigh and is dropped as null.

**Fix:** Exclude negated/hyphenated low forms from isHigh (e.g., /(?:less[-\s]+|in|un|non[-\s]+|not\s+|low[-\s]+)experienced/i), add them and 'inexperienced' to LOW_RE, and generalize <\s*10 in LOW_RE to <\s*\d.

### Per-row signedNative averages incompatible units and discards valid shared native-unit comparisons

`dashboard/js/calc/who-benefits.js:67` · methods · confidence 0.95

```
const lowV = d3.mean(g.low, (x) => x.eff.v), highV = d3.mean(g.high, (x) => x.eff.v);
```

signedNative(d) greedily returns d.pct.v if present and falls back to d.native per individual row. Within a paired comparison: (1) if one level in g.low (or g.high) has d.pct and another only has d.native, d3.mean averages percentage changes with native units; (2) if all of g.low have d.pct while g.high only has d.native (e.g. missing reference mean), sameUnit becomes false and the pair is degraded to a sign-only check (line 107, which also handles zero asymmetrically: + vs 0 is equalizing but 0 vs - is unclear) even though both sides share d.native in the same measure unit; (3) occupationSplit (lines 127-129) similarly normalizes mixed percent and native values by the same maxAbs. Line 74 also sets isPct using only g.low[0] and g.high[0] instead of all levels.

**Fix:** Decide the scale at the group level rather than per row: use d.pct only when every row in the pair (or in the occupationSplit outcome) has d.pct; otherwise use d.native for all rows that share native units, and treat (lowV >= 0 && highV <= 0 && lowV > highV) symmetrically if cross-unit fallback is still needed.

### IID Wilson intervals ignore paper-level clustering of cells, result rows, and quotes

`labeling/compare.py:132` · methods · confidence 0.95

```
body.append(f"\\quad categorical cells: agreement (n = {a['cat_n']}) & {interval(a['cat_agree'], a['cat_n'])} & {interval(t['cat_agree'], t['cat_n']) if t['cat_n'] else '--'} & {interval(c[0], c[1]) if c[1] else '--'} \\\\")
```

The validation sampling unit is the paper, yet accuracy_table() (lines 132, 134, 135), rows_table() (lines 194-195), and checks_table() (line 233) compute binomial Wilson 95% intervals over pooled cells, result rows, and quotes as if every cell/row/quote were an independent draw. Because multiple fields, result rows, and quotes within the same paper are strongly correlated (as row_stats() acknowledges on lines 169-175 by using a paper-cluster bootstrap for row recall and precision), treating n as the cell/row/quote count produces severely anti-conservative (too narrow) published confidence intervals.

**Fix:** Replace the iid Wilson intervals on sub-paper units (accuracy_table categorical/numeric agreement and two-coder agreement, rows_table all-numbers-confirmed and is_main agreement, and checks_table quote-level find rate) with paper-cluster bootstrap intervals (resampling papers with replacement, as in row_stats()) or cluster-robust standard errors, and update the table captions accordingly.

**Checked:** real, nothing stored is affected.

Read: accuracy_table, rows_table and checks_table put Wilson intervals on pooled cells, rows and quotes, while row_stats (l. 150-177) resamples papers; cells of one paper are not independent, so the intervals would be too narrow. It is the documented choice (docstring l. 12, the table captions). Stored: human_cells.csv, papers_labelled.csv and row_alignment.csv hold a header line only, labeling/corrections/ is empty, summary.md says 0 labelled papers and every interval in tables/*.tex prints '--' (written 26 Oct 2026).

### Stratum U paper count in summary.md double-counts double-coded papers

`labeling/compare.py:289` · bug · confidence 0.95

```
f"- labelled papers (reviewed): {n_lab}; random stratum U: {sum(1 for p in papers if p['reviewed'] == '1' and p['stratum'] == 'U')}",
```

papers_labelled.csv contains one row per (record_id, coder) pair, so double-coded papers appear twice (with role 'primary' and 'second'). Line 287 deduplicates by record_id to compute n_lab, and row_stats() filters role in ('primary', 'other'), but line 289 sums raw rows in papers without deduplicating record_id or filtering role. Whenever any stratum-U paper is double-coded, the reported stratum-U paper count in summary.md and stdout is inflated (and can even exceed n_lab).

**Fix:** Count unique reviewed papers in stratum U using len({p['record_id'] for p in papers if p['reviewed'] == '1' and p['stratum'] == 'U'}).

**Checked:** real, nothing stored is affected.

Read: papers_labelled.csv has one row per corrections file, i.e. per paper and coder (collect_labels.py l. 51-63, role primary/second/other); l. 289 counts rows with reviewed == 1 and stratum U without the set over record_id that l. 287 uses, so a double-coded paper counts twice. Stored: the file holds only its header; summary.md prints 'random stratum U: 0'.

### Dropping ties biases longer-card win share above Bradley-Terry predictions

`labeling/complexity/pairwise/full_neon/audit.py:66` · methods · confidence 0.95

```
if not v or v[c] not in ("a", "b"): continue
```

bradley_terry fits "same" judgments as half a win and half a loss (line 116), so 1 / (1 + exp(-(th[c][lo] - th[c][sh]))) predicts the unconditional expected score P(lo wins) + 0.5 * P(same) across all judgments. Skipping "same" on line 151 turns longer_wins / n into the conditional win rate P(lo wins) / (1 - P(same)). Whenever ties occur (t > 0) and longer cards win more than half of decisive comparisons (p > q), the conditional share exceeds the unconditional BT expectation by t*(p - q) / (2*(1 - t)) even under a perfectly calibrated Bradley-Terry model.

**Fix:** Include "same" judgments in the denominator with longer_wins += 0.5 and n += 1 (matching how bradley_terry treats ties on line 116), or use a tie-aware Bradley-Terry model to compute the conditional decisive win probability.

**Checked:** real, a stored result is affected (One pair of figures, immaterial: audit.length.longer_card_wins in cx_overview.json and the Length line of full_neon/README.md ('49.0% of decisive judgments against 48.9% predicted') would read 49.3% against 49.5% of all judgments.). **Status:** fixed 30 Nov 2026.

Recomputed from judgments.json and ranking.csv: as the audit does it, the longer card wins 5,801 of 11,836 decisive judgments (0.490) against a mean fitted probability of 0.489; the fit scores a 'same' as half a win, and 4,516 of 16,352 judgments (27.6%) are 'same', so the like-for-like comparison is 0.493 (ties as halves) against 0.495. The two figures move by 0.3 and 0.6 points and the conclusion (no preference for the longer card) stands either way.

### Circular length-confound test absorbs judge length bias into fitted theta

`labeling/complexity/pairwise/full_neon/audit.py:156` · methods · confidence 0.95

```
pred += 1 / (1 + np.exp(-(th[c][lo] - th[c][sh])))
```

The length-confound check compares how often the longer card wins against the probability predicted by th[c], but th[c] is fitted to the same pairwise judgments. Any task-level judge preference for longer cards (theta_i = complexity_i + beta * length_i) is absorbed directly into th[c], pushing predicted_by_fit up alongside share. Even a judge that picks the longer card 100% of the time yields share close to predicted_by_fit, falsely reassuring readers that card length does not confound the ranking.

**Fix:** Label this comparison explicitly as a residual goodness-of-fit check for non-transitive pairwise length effects rather than a confound test, and evaluate length confounding against an external or controlled criterion (for example, regressing th on word count controlling for task label or binary rating, or re-judging length-equalized cards).

**Checked:** no defect.

The within-pair comparison is by its own comment a residual check ('does the longer card win more often than the fitted strengths predict?', l. 143). The test of a length preference in the positions is the direct one on l. 139-141, reported first in the README's Length line: Spearman of card words with the mean position 0.01. Recomputed: 0.009 (p = 0.92); K 0.03, G -0.04, I 0.05, R 0.00; and the raw share of decisive judgments won by the longer card, which needs no fit, is 0.490.

### Unconditional 100x scaling falsely verifies non-percentage claims

`labeling/headline_plan/trial_plan.py:436` · methods · confidence 0.95

```
ch["verified"] = val is not None and v is not None and (abs(val - v) < 1e-9 or abs(round(val, dec) - v) < 1e-9 or abs(round(val * 100, dec) - v) < 1e-9)
```

For printed_in claims (line 434), round(val * 100, dec) == v is accepted unconditionally even when the claimed number is not a percentage; for formula claims (line 448), abs(out) * 100 is accepted whenever is_pct or v > 1. As a result, non-percentage claims such as 0.5 SD, 12 minutes, 12 points, or 2 times are falsely marked verified = True whenever a cell or formula equals 1/100 of the claimed number (e.g., p_value = 0.005 matching 0.5 SD, or effect_value = 0.12 matching 12 minutes). Falsely verified chains are then preferred by pick() and reported as verified downstream.

**Fix:** Only include the * 100 candidate when the claimed token actually denotes a percentage or percentage points (checked case-insensitively, e.g., "%" in tok or re.search(r"\b(percent|percentage|pp)\b", tok, re.I)), removing the unconditional val * 100 check on line 434 and the v > 1 clause on line 448.

**Checked:** real, nothing stored is affected.

Read: l. 434 accepts round(val*100) for any printed_in claim and l. 448 for any formula claim above 1. Rechecked the 529 verified chains of the 120 stored trial files against the stored estimates: 418 printed and 67 formula chains verify directly, 1 by the lower-bound rule, 1 printed and 42 formula chains only through x100, and all 43 of those carry a % in the claimed token. None is verified through x100 on a number that is no percentage; rerunning the rule without the unconditional x100 changes no decision and no headline.

### 'unclear' (not comparable) units are plotted as 'no clear difference' but omitted from counts and medians

`scripts/analysis/cx_expertise.py:55` · inconsistency · confidence 0.95

```
ylev = {"equalizing": 2, "null": 1, "unclear": 1, "experts": 0}
```

In panel 2, units with verdict == 'unclear' ('not comparable') are plotted at y = 1 in the same grey color as 'null', under a y-axis tick labelled only 'no clear difference' (line 61). Meanwhile, the right-side n and median annotations (lines 64-66) and printed summary (line 70) loop only over ('equalizing', 'experts', 'null'), excluding 'unclear'. Whenever any 'unclear' unit is present, it is visually misrepresented as a null effect and the annotated counts do not match the plotted points or the title's total.

**Fix:** Give 'unclear' its own y-level, tick label ('not comparable'), annotation, and summary line, or exclude 'unclear' units consistently from panel 2 and its title count.

### Number verification ignores signs, letting sign-flipped effects pass

`scripts/analysis/section_summary.py:329` · bug · confidence 0.95

```
return any(abs(x - v) < 1e-9 or abs(round(x, d) - v) < 1e-9 for x in pool)
```

scripts/extraction/claims.py's numbers_in() returns (token, absolute value, decimals), so both seen (line 339), nums_of(text) (line 350), and cur_pool/prev_pool (lines 371-378) discard signs. If a figure reports a negative effect such as -12.3% and the model writes +12.3% (or vice versa), both yield v = 12.3 and found_in() returns True, allowing a reversed-direction effect size to pass verification and be published to dashboard/data/<R>/synthesis.json.

**Fix:** Extract signed values (preserving leading minus signs or negative wording/tokens) when building seen, cur_pool, prev_pool, and sentence numbers, and require sign agreement in found_in() when comparing signed quantities.

### a_of_h stores only one AI-alone arm per human arm, dropping other AI arms and mis-pairing teams

`scripts/analysis/team_vs_solo.py:131` · bug · confidence 0.95

```
if kinds.get(x) == "A" and kinds.get(y) == "H": a_of_h.setdefault(y, x)
```

a_of_h maps each human reference arm h to a single AI-alone arm via setdefault (also on lines 132 and 157), and line 169 restricts candidate AI arms to [a_of_h[h]] whenever h is in a_of_h. For any paper with one human control arm H and multiple AI-alone arms A1, A2 (for example two models), only the first AI arm seen is kept: A2 is silently dropped, team arms corresponding to A2 are compared against A1 instead (producing wrong g_team_vs_ai and g_ai_vs_human values), and if Outcome 1 contrasts (A1, H) while Outcome 2 only reports A2, Outcome 2 is dropped completely. The multi-AI note on line 180 is also bypassed whenever h is in a_of_h.

**Fix:** Map each reference arm h to a set or list of all AI-alone arms paired with it (keyed per task), and when a paper has multiple team and AI arms, prefer (team, ai) pairs explicitly contrasted in record.json or oc.contrasts rather than collapsing h to one AI arm.

### Published HTML hardcodes verification claims, quote counts, and paper count

`scripts/build_page.py:368` · inconsistency · confidence 0.95

```
<p>All records are internally consistent, and 470 of 484 page-cited quotes were machine
```

build_page.py builds the stat strip and table dynamically from overview.json, but the PAGE template hardcodes 'All records are internally consistent, and 470 of 484 page-cited quotes were machine verified against the page they cite' (lines 368-370) as well as 'Seventeen empirical studies' in the lede (line 309). Rebuilding overview.html after any workspace update or re-extraction will publish stale verification counts and claim consistency even if audit.py fails. In addition, claiming verification 'against the page they cite' misstates audit.py's actual rule, which accepts quotes anywhere in a 3-page window (page - 1, page, page + 1).

**Fix:** Read the verification counts and consistency status from audit.py's --json output (or run the audit during build), render the total study count dynamically from len(papers) + len(na), and state the +/-1 page tolerance accurately.

**Checked:** real, nothing stored is affected.

Both sentences are literals in the template. They agree with what is stored: labeling/archive/initial_set/results/audit.json has quotes_ok 470 of 484 and consistency_ok true, and overview.json has 13 papers with tasks and 4 without. The page belongs to the 17-paper baseline of September (overview.html is dated 1 Sep; nothing imports build_page). audit.py does accept a quote on the page before or after (line 95), so 'against the page they cite' is loose.

### Blinded complexity classifier receives paper identity and study results table

`scripts/build_workspaces.py:238` · methods · confidence 0.95

```
verbatim instructions (quoted, page-cited), the description block, a results table, and
```

EXTRACT_TMPL states at lines 207-209 that evidence_fields are the only input to the later scoring step, CLASSIFY_TMPL forbids opening paper.pdf, paper.txt, or extraction.json to prevent scoring from the paper's framing (lines 258-261), and build_page.py tells readers that scoring is blinded (lines 355-358). However, lines 237-240 instruct the extractor to include the paper header and a results table in extraction.md and state that extraction.md is what the classification agent reads, and CLASSIFY_TMPL embeds the paper's authors, year, and title via {title} at lines 247 and 302. Exposing the classifier to the treatment-effect results and well-known paper titles leaks outcomes and authors' framing into the complexity labels, biasing downstream comparisons of AI effects by task complexity.

**Fix:** Generate a separate blinded task-card file for the classifier containing only anonymized task IDs, task descriptions/instructions, and evidence_fields, omitting the results table, authors, and paper title from both the input file and CLASSIFY.md.

**Checked:** real, nothing stored is affected.

True as described, and by design: each of the 13 stored extraction.md files with tasks (labeling/archive/initial_set/workspaces) opens with authors, year and title and holds a results table, and that file is what the classifier read. The pipeline's README defines the blinding as paper against rubric (the classifier never opens the paper), which holds; it is silent on results. This is the September baseline: its 24 Simple/Complex labels feed nothing today (only the old rubric text is still read, by scripts/extraction/codebook.py).

### Reused Metalens dataset retains previously imported papers that are now excluded

`scripts/dashboard/build.py:102` · bug · confidence 0.95

```
def import_papers(c, ds, schema_id, folder, ids, force):
    have = {d.get("filename"): d.get("document_id") or d.get("id") or d.get("doc_id")
            for d in c.get("/api/documents", params={"dataset": ds, "limit": 5000}).json()["documents"]}
```

main() filters out SAME_PAPER (same_study.OUT_OF_ANALYSIS) and both_arms_ai records when building ids (lines 210-211), and ensure_dataset() reuses the existing 'dashboard pilot' dataset whenever schema_id is unchanged. However, import_papers() only loops over ids and never deletes documents already in have that are no longer in ids, even with --force. Any paper previously imported and later excluded stays in the Metalens dataset and is shipped in subsequent releases, contradicting exclusions.py ('A release cut after the change leaves the dropped papers out by itself (build.py)').

**Fix:** When running a full build (without --ids), delete any document in have whose stem is not in ids (or is in SAME_PAPER / both_arms_ai) before calling cut_release().

### Failed or timed-out PDF ingests silently omit papers from the published release

`scripts/dashboard/build.py:130` · data-safety · confidence 0.95

```
if r.status_code != 200:
            print(f"  ✗ {rid}: {r.status_code} {r.text[:160]}")
            continue
```

In import_papers(), when --force is passed, line 115 deletes the existing document from the Metalens dataset before uploading the new copy. If POST /api/ingest-pdf then raises an exception (lines 123-125, e.g., a timeout on a slow quote-location pass) or returns a non-200 status (lines 126-128, e.g., payload exceeding the 1 MB form limit), the paper is skipped and main() still cuts a release and updates dashboard/data/config.json to point at a release silently missing those papers.

**Fix:** Track failed record IDs in import_papers() and abort before cut_release() when any paper fails to ingest (unless an explicit allow-partial flag is supplied).

### Paper with zero headlines in headlines.json has every unit shown as entering the analysis figures

`scripts/dashboard/paper_pages.py:238` · bug · confidence 0.95

```
return (not self.heads) or any(e in self.heads for e in (x.get("main") or []))
```

In main() (line 552), `(heads_all.get(rid) or {}).get("headlines") or []` passes an empty list both when a paper has no entry in headlines.json and when it is present with `"headlines": []` (zero estimates selected for the analysis figures). Page.__init__ (line 68) turns both `None` and `[]` into an empty set, so `not self.heads` evaluates to True for every unit. Consequently, a study that contributes zero headline estimates is rendered with all its estimates in the primary "in the analysis figures" table instead of folding them below the table and displaying the empty-table notice on line 262.

**Fix:** Distinguish absence from an empty headline list: in main(), pass `heads_all[rid].get("headlines", []) if rid in heads_all else None`; in Page.__init__, set `self.heads = None if heads is None else set(heads)`; and in in_figures(), return True only when `self.heads is None` instead of `not self.heads`.

### main_estimates_table() filters per unit with any(), putting non-headline estimates into the analysis-figures table

`scripts/dashboard/paper_pages.py:244` · bug · confidence 0.95

```
rows = rows_in if self.in_figures(u["id"]) else rows_out
```

Each unit in trial_<rid>.json is an outcome-category by task pairing that can span multiple arm pairs and outcomes (lines 156-163), so `x.get("main")` can hold multiple estimate IDs (iterated on line 245). Because `rows` is chosen once per unit using `in_figures(u["id"])` (which checks `any(e in self.heads ...)`), whenever one estimate in `x["main"]` is in the release's headlines, every other estimate in `x["main"]` for that unit—including non-headline arm pairs or variant contrasts—is also placed into `rows_in` and presented under "One row per main estimate the analysis figures use". Also, line 243 indexes `self.decisions[u["id"]]` directly instead of `.get(u["id"]) or {}` as lines 237 and 371 do.

**Fix:** Move the `rows_in` vs `rows_out` decision inside the `for eid in x.get("main") or []:` loop and check each estimate individually (`rows = rows_in if (self.heads is None or eid in self.heads) else rows_out`), and use `x = self.decisions.get(u["id"]) or {}` on line 243.

### typed_schema drops nullable and breaks on JSON Schema type unions

`scripts/extraction/batch.py:81` · bug · confidence 0.95

```
for k in ("required", "enum", "description"):
```

typed_schema() only copies required, enum, and description onto google.genai.types.Schema and silently drops "nullable". Extraction schemas in this project (for example arm_stats.py lines 64-70 for n, mean, sd, se, effect, ci_low, ci_high, and p_value) use {"type": "number", "nullable": True} so unreported statistics come back as null. Without nullable=True on types.Schema, Gemini's constrained decoder forbids null in batch jobs and forces the model to invent numeric values (such as 0) or fail generation. In addition, line 62 computes str(t).upper(), which crashes types.Schema validation if a schema uses a standard JSON Schema union like "type": ["number", "null"].

**Fix:** Copy "nullable" when present (if "nullable" in js: kw["nullable"] = js["nullable"]), handle list-valued "type" entries containing "null" by setting nullable=True and extracting the remaining type, and forward "anyOf" to any_of if present.

**Checked:** real, nothing stored is affected. **Status:** fixed 30 Nov 2026.

Ran typed_schema on constructed schemas (no call): {'type': 'number', 'nullable': True} comes back with nullable None, and a list-valued type becomes the invalid type ['NUMBER', 'NULL'] (a warning, not an exception). Only four scripts send batches (task_card, pairwise, task_label, complexity_binary); none of their schemas has nullable, anyOf or a type list. arm_stats.py, the lead's example, never builds a Collector; its answers are live calls.

### plausibility skips sign_disagrees failure on percent_change when magnitude also differs from raw means

`scripts/extraction/checks.py:490` · bug · confidence 0.95

```
elif implied * ev < 0 and abs(ev) > tol / 2:
```

Because the sign check is an elif of abs(abs(implied) - abs(ev)) > tol (line 461), a wrong-sign percent_change whose magnitude differs from the raw-mean implied percent change by more than tol (common for covariate-adjusted or log-model estimates) enters the if branch, emits only a warn (percent_vs_means), and never raises the sign_disagrees fail. For example, control mean 60 vs treatment mean 48 (implied -20%, tol 5.0) with a covariate-adjusted 26% reduction miscoded as +26 gets warn only and bypasses human review, leaving a sign-flipped effect in the published data.

**Fix:** Evaluate the sign_disagrees check independently of percent_vs_means (whenever not already flagged as percent_as_proportion) so any non-trivial sign disagreement between ev and implied raises fail.

**Checked:** real, nothing stored is affected.

plausibility() on reference and treatment means 60 and 48 (-20%) with a percent change of +26 and with -26 returns the same single warn (percent_vs_means), while +20 and +24 return the sign_disagrees fail: the sign is tested only when the magnitudes agree within the tolerance (the condition of the sign correction in split.assemble). Of the 246 percent-change rows of the 122 records 23 have both arms' means, and in all 23 the magnitudes agree, so the branch that skips the sign is never reached.

### printed_numbers searches quote/text_quote unseen by step 2 and pools non-effect fields with effects

`scripts/extraction/claims.py:379` · inconsistency · confidence 0.95

```
for k in ("quote", "text_quote"):
```

In step 2, record_text() (lines 327-328) shows the model only NUMFIELDS, never quote or text_quote, and MAP_PROMPT (lines 281-283) explicitly instructs the model to mark 'exact' only when the same quantity (effect, mean, percentage) is printed, not merely the same digits. However, printed_numbers() (lines 370-381) pools every field in NUMFIELDS—including se, p_value, p_reported, statistic, n_ref, n_treat, and n_obs—together with all digits and number words in quote and text_quote. A claim number that merely equals a sample size, test statistic, table number in a quote, or standard error is marked 'found', inflating counts['numbers_found'] and raising false 'every stated number printed, but not called exact' flags against a model that never saw quote/text_quote or properly ignored non-effect digits.

**Fix:** Restrict printed_numbers() to the quantity-bearing fields actually shown in record_text() (effect_reported, effect_value, mean_ref, mean_treat, sd_ref, sd_treat, ci_low, ci_high), or keep non-effect fields and quotes in a separate lower-priority tier that does not trigger the 'not called exact' flag.

**Checked:** no defect.

printed_numbers' docstring says it covers 'the estimate's printed fields and the quotes it was read from', and NUMFIELDS, which record_text() shows to the model, already holds se, p_value, n_ref, n_treat, n_obs and statistic: the code pools no field the model did not see, and the lookup in the quotes is what finds a claim's '14%' when the estimate holds a coefficient and its sentence the percentage. Each hit names the field it was found in (claims.md prints 'exact in <estimate>.<field>'), and the flag is a prompt to look, not a verdict. For scale: of the 580 found numbers 246 are found in quote or text_quote and 47 in se, p, statistic or n fields; the proposed restriction would leave 329 found and change 23 of the 30 flags.

### Unit-level sampling_frame.csv collapsed to last row per record_id, corrupting stratum, pi and coder role

`scripts/extraction/collect_labels.py:51` · bug · confidence 0.95

```
frame = {r["record_id"]: r for r in read_csv(FRAME)} if FRAME.exists() else {}
```

sampling_frame.csv is a unit-level table with one row per (record_id, task_id, outcome_id), as documented by sampling_frame.load_frame() and merge.load_frame(). Keying a dict directly by r["record_id"] overwrites all earlier units of a multi-unit paper with whichever row happens to appear last in the CSV. If a paper has a T unit followed by a U unit, stratum becomes U instead of T (inconsistent with merge.load_frame(), which sets stratum to T if any unit is T). If the last unit is unsampled or assigned differently, primary, second and pi are overwritten, misclassifying coders as role="other" and writing wrong sampling weights and strata into human_cells.csv, events.csv, row_alignment.csv and papers_labelled.csv.

**Fix:** Aggregate FRAME per paper via merge.load_frame() (setting stratum to T if any unit is T and collecting sampled units' coders and pi), or join frame metadata at the unit (task_id, outcome_id) level.

**Checked:** real, nothing stored is affected.

Line 51 keys the frame by record_id, and sampling_frame.py now writes one row per task x outcome unit (COLS with task_id, outcome_id), so a new frame would collapse to each paper's last unit. The stored labeling/sampling_frame.csv is the older paper-level file (23 Oct 2026: 4 rows, 4 record ids, no task_id), labeling/corrections/ is empty, and the four output files (26 Oct) hold a header only; the validation now runs through validation_draw.py and validation_report.py, and nothing imports collect_labels.py.

### Adopted binary complexity label uses model's self-reported complex field instead of the rubric's >=3 rule

`scripts/extraction/complexity_binary.py:83` · inconsistency · confidence 0.95

```
adopted = votes[0] if len(set(votes)) == 1 and votes[0] in ("yes", "no") else "split"
```

The module docstring states that a task is called complex when at least three of the four dimensions are yes (the rubric's rule), and line 82 computes rule specifically in case the model's complex field disagrees with its four dimension scores. Yet line 83 sets adopted (published as complex in labels.json and labels.csv) from votes (the model's own complex string) rather than rule. Whenever a run miscounts its own K/G/I/R answers (for example 3 yes scores with complex="no", or 2 yes scores with complex="yes"), labels.csv publishes a complex label that violates the rubric and contradicts the yes_r1/yes_r2 and dimension columns on the same row. Note also that line 82's rule counts empty or malformed dimension responses as "no" rather than missing.

**Fix:** Compute each run's rubric outcome only when all four dimensions in DIMS are "yes" or "no" (else None), derive adopted from rule when both runs agree on "yes" or "no" (else "split"), and retain votes only for auditing.

**Checked:** real, nothing stored is affected.

Read: `adopted` comes from the answers' own `complex` field; the three-of-four rule is computed (l. 82) but only stored as by_rule. Checked labels.json (154 tasks) and the 308 cached answers: no answer's `complex` differs from the rule on its four dimensions, no dimension answer is anything but yes or no, and the adopted label equals the rule's in all 154 tasks (34 complex, 120 not).

### extract_from_passages omits passage/text content from its cache key and skips text_guard, serving stale runs onto new item IDs

`scripts/extraction/extract.py:413` · data-safety · confidence 0.95

```
runs.append(canon_arm_ids(cached_call(cache, client, f"judge:{k}:{p['prompt_hash']}", S.passage_system_prompt(), user,
```

Unlike extract_paper (which invokes text_guard to stale the cache when a PDF's text changes), extract_from_passages never calls text_guard (leaving text_id as None) and keys its cache only by judge:{k}:{p['prompt_hash']} inside {passage_prompt_hash}_{model}. If a paper's PDF is replaced or passages.py is re-run under the same p['prompt_hash'] (e.g., with updated text or a different pass-1 model), extract_from_passages silently returns stale cached judge outputs from the old passages, and items_to_quotes at line 421 maps those old item IDs onto the new p['items'], attaching unrelated quotes and pages to stale extracted numbers.

**Fix:** Include a content hash of items_text(p) (or user) in the cache key (for example, judge:{k}:{p['prompt_hash']}:{items_hash}) and call text_guard (or record the text hash) from load_text(rid).

**Checked:** real, nothing stored is affected.

Read, not run (a run needs a model call): the cache (fulltext_judge.Cache) returns an answer by its key alone, and the key is judge:{k}:{p['prompt_hash']}, the prompt's hash, not the items'; text_guard is not called. For the 8 stored legacy records each judge call in labeling/llm/<hash>_<model>/<rid>.jsonl is dated after the read_at of the passages file with the same hash, so none was answered from an earlier set of items. The path (--from-passages) last ran on 27 Oct 2026.

### corrections_for ignores partially reviewed papers with tasks_verified, dropping coder edits

`scripts/extraction/merge.py:98` · bug · confidence 0.95

```
reviewed = [c for c in all_ if c.get("reviewed")]
```

final_record() (lines 224-266) is explicitly built to apply partial task-level coder reviews where corr['reviewed'] is False and corr['tasks_verified'] is non-empty. However, corrections_for() filters non-adjudicated files solely on c.get('reviewed') and returns None when none are reviewed in full, silently discarding all partial task-level coder corrections and leaving unverified model values in the canonical dataset.

**Fix:** Include partially verified correction files in corrections_for() (e.g., prefer files with c.get('reviewed'), then fall back to files with c.get('tasks_verified'), respecting the primary coder priority in each tier).

**Checked:** real, nothing stored is affected.

With one constructed correction file (reviewed false, tasks_verified ['T1']) in a scratch folder corrections_for() returns None and final_record() falls back to the model's record; given the file itself, final_record() applies the coder's task T1. labeling/corrections/ is empty and all 38 papers of labeling/dataset/ (2 Nov 2026) have source 'model'.

### Tasks deleted by coders during full review are resurrected from the model record

`scripts/extraction/merge.py:263` · bug · confidence 0.95

```
if tid not in done:
```

In final_record(), when a paper is reviewed in full (corr.get('reviewed') is True) and the coder deletes a spurious or duplicate model task so it is absent from h['tasks'], done only contains the kept human task IDs. Lines 262-264 then unconditionally append every task from m_tasks whose tid is not in done, silently restoring the deleted model task and all of its arms and result rows into tasks.csv, arms.csv, results.csv, and dataset.json.

**Fix:** Guard the fallback loop at lines 262-264 with `if not corr.get('reviewed'):` so unverified model tasks are preserved only for partial task-level reviews and never re-added after a full review.

**Checked:** real, nothing stored is affected.

final_record() with a full review (reviewed true) whose coder record holds task T1 only returns tasks T1 and T2: the closing loop appends the model's T2 again. The docstring's 'the model's other tasks stay' fits a partial review; in a full one it undoes a deletion. No correction file exists, so no task was restored.

### cells.csv falsely marks cells as coder-corrected due to unapplied transforms on mp and positional index matching

`scripts/extraction/merge.py:448` · bug · confidence 0.95

```
"corrected": int(source != "model" and not C.value_of(mv) == val and str(mv) != str(val)),
```

Two bugs inflate corrected counts and mispair model_value in cells.csv for reviewed papers: (1) rec has already been mutated by apply_mapping() (line 394) and peer_reviewed() (line 396) while mp (line 437) is fresh from plain(mrec['record']), so study.peer_reviewed and every taxonomy-mapped 'other' cell have mv != val and are marked corrected=1 even when untouched by the coder; (2) model_cells and final_cells are joined solely by list index (tasks[i], arms[j], results[j]), so whenever a coder adds, deletes, or reorders any task, arm, or result (or verifies a non-first task, which final_record() moves to index 0), all shifted cells are compared against the wrong model entity.

**Fix:** Apply the same taxonomy mapping and peer_reviewed assignment to mp before diffing (or compare against pre-mapping values), match cells by stable identifiers (task_id, arm_id, estimate_id/ekey) rather than list position, and only allow corrected=1 on tasks/study fields actually reviewed by the coder.

**Checked:** real, nothing stored is affected.

The model's cells come from plain(mrec['record']) and the final ones from the record after apply_mapping and peer_reviewed, and the two are joined by list position. In the stored cells.csv all 38 peer_reviewed cells have a model value (empty) that differs from the final one, so each would count as corrected under a coder; today all 95,054 cells have source 'model' and corrected = 0.

### Model estimand statements leak into blind stages in the labels validation workflow

`scripts/extraction/metalens.py:483` · bug · confidence 0.95

```
add("passage", e2.get("page"), e2.get("quote"), f"{e2['estimand_id']}: {e2['statement']}", ["model_estimands"], owner=("estimand", e2["estimand_id"]))
```

In split_items(), estimands are added with soft_note=False and note set to the model's estimand ID and statement before cells_of() (lines 485-494) and sentence_checks() (lines 500-501). When any study, task, or arm cell quote or deterministic sentence-check hit shares the same first 120 normalized characters as an estimand quote, add() (lines 448-455) merges the blind-stage field names into it['bears_on'] while leaving it['note'] unchanged. In the labels workflow (terse=True, lines 525-527), it['text'] is overwritten with it['note'], so the model's estimand statement is displayed to the coder during the blind design, define, and label stages instead of being confined to the match stage. blind_leak() (line 357) does not catch this unless the statement contains ' = ' (and conversely will falsely abort the import if an estimand statement legitimately contains ' = ', such as 'n = 500').

**Fix:** Prevent model_estimands items from merging with blind-stage items in seen (for example, key seen by (norm(text or '')[:120], 'model_estimands' in bears_on)), and check in blind_leak() that no evidence item bearing on a non-match field carries an estimand statement rather than only matching ' = ' across all notes.

**Checked:** real, nothing stored is affected.

add() (lines 448-455) merges a later item with the same first 120 normalised characters into the estimand item and keeps its note 'E#: statement'; with terse=True that note becomes the text shown. split_items(sp, LABELS_STAGES, terse=True) run in memory on the 122 stored records: 49 items in 32 papers would show an estimand statement on a design, define or label field (26 on identification_strategy; e.g. 0d428ee367ef 'E10: In Customer service chat resolution, Agentic AI with Human-in-the-loop versus Control on Service Speed...'), blind_leak() flags none of them, and 22 statements in 4 papers contain ' = ' and would stop an import that leaks nothing. No labels import exists: there is no labeling/metalens/import_labels/ (nor in git history); the labels workflow was replaced on 18-19 Nov by the judgment/check/routed presets and the v4 templates. metalens.py itself is in use (--assisted-split).

### Krippendorff's alpha depends on arbitrary canonical A/B orientation

`scripts/extraction/pairwise_round.py:232` · methods · confidence 0.95

```
de = sum(tot[x] * tot[y] for x, y in combinations(sorted(tot), 2)) / (n - 1)
```

collect() maps coder answers onto the arbitrarily oriented canonical labels 'a', 'b', and 'same' from pairs.json and passes them to alpha_nominal(). Because slot 'a' vs 'b' has no substantive meaning, any chance imbalance in how many pairs happen to place the more complex task in canonical slot 'a' skews tot['a'] vs tot['b'], shrinks expected disagreement de, and biases alpha downward: for example, 19/20 coder agreement yields alpha = 0.00 if all 20 pairs happen to favor canonical 'a', even though coders saw randomized A/B order. In addition, nominal distance treats a one-step disagreement ('a' vs 'same') identically to a complete reversal ('a' vs 'b').

**Fix:** Symmetrize the marginal counts for 'a' and 'b' (n_ab = (tot['a'] + tot['b']) / 2, so expected disagreement is invariant to arbitrary canonical A/B relabeling) and consider ordinal/interval distance on the ordered scale ('a' = +1, 'same' = 0, 'b' = -1) alongside nominal agreement.

**Checked:** real, nothing stored is affected. **Status:** fixed 30 Nov 2026.

Called alpha_nominal on constructed units: 20 pairs, two coders, 19 agreements gives alpha 0.00 when every pair's more complex card sits in slot a and 0.90 when the slots are balanced, for the same judgments; the slot is the order of a random draw (draw_pairs). Over random slot assignments the same case gives 0.88 to 0.90 (5th to 95th percentile), so the distortion is small unless the draw is lopsided. Stored: round0/ has no exports/ folder; --collect has never had data.

### Export collector fails to verify card pair identity and overwrites duplicate coders

`scripts/extraction/pairwise_round.py:257` · data-safety · confidence 0.95

```
swapped = j.get(
```

Line 245 (swapped = j.get("a") == canon[pid]["b"]) checks only whether exported card 'a' equals canonical 'b' and never verifies that {j.get("a"), j.get("b")} == {canon[pid]["a"], canon[pid]["b"]}. Combined with the browser localStorage key KEY = `pairwise:${P.round_id}:${P.coder}` (line 121) omitting the round seed or pair hash, rebuilding a round with different pairs silently reuses stale answers from the browser and collect() silently scores judgments of different card pairs as unswapped judgments of canon[pid]. Furthermore, line 247 (by[coder] = ans) silently overwrites earlier exports if two files in exports/ share a coder name.

**Fix:** Validate that (j.get("a"), j.get("b")) is either (canon[pid]["a"], canon[pid]["b"]) or (canon[pid]["b"], canon[pid]["a"]) and raise an error or skip with a warning otherwise; include a hash of pairs.json or the seed in round_id/KEY; and error or merge by exported_at when duplicate coder files exist in exports/.

**Checked:** real, nothing stored is affected. **Status:** fixed 30 Nov 2026.

Read: `swapped` only tests j['a'] == canon['b']; an export whose cards are neither order of the canonical pair is scored as unswapped, by[coder] = ans overwrites a second file of the same coder, and the browser key pairwise:<round_id>:<coder> (l. 121) has neither seed nor pairs. Stored: no exports exist; round 0 was rebuilt on 25 Nov with the same 20 pairs as on 24 Nov (identical hash of pairs in both commits), so answers kept in a browser from the first build still fit.

### continuation_rows includes unlabelled SE rows, letting SE-as-effect errors bypass source_cell_mismatch

`scripts/extraction/pass_checks.py:178` · bug · confidence 0.95

```
cands = continuation_rows(rows, out["row_i"])
        if len(cands) > 1 and value not in (None, ""):
            hit = [j for j in cands if out["col_i"] < len(rows[j]) and C.number_in_quote(value, str(rows[j][out["col_i"]]))]
```

In regression tables where the standard-error row below a coefficient row has an empty first cell (e.g., row 0 = ["Treatment", "0.25**", "0.30***"], row 1 = ["", "(0.08)", "(0.09)"]), continuation_rows() returns [0, 1] because row 1 has an empty first cell and non-empty later cells. If an extraction mistakenly places the SE (0.08) in effect_value instead of the coefficient (0.25), resolve_source() matches row 1 via hit, reassigns out["row_i"] to the SE row, and sets out["cell"] = "(0.08)". Because check_sources() ignores source_row_continuation (line 189) and finds 0.08 inside "(0.08)" (line 202), the fail-level source_cell_mismatch check is completely bypassed, and exhibit_coverage records the hit on the SE row while flagging row 0 as unreferenced.

**Fix:** Exclude spread/SE sub-rows (rows whose non-empty cells in r[1:] are all parenthesized or bracketed) from continuation_rows() (or from cands in resolve_source()), and extend sib in check_sources() (line 196) to also recognize an unlabelled parenthesized/bracketed SE row immediately below row.

**Checked:** real, nothing stored is affected.

check_sources() on a constructed table (row 'Treatment' 0.25**, an unlabelled row (0.08) under it) with effect_value 0.08 raises nothing: the source resolves to the SE row; with 0.99 it raises source_cell_mismatch. Over the pass files of the 122 papers (6,593 estimates) 108 resolve through a continuation row, 33 of them onto a parenthesised cell, all in 381181c99ffb, where the parentheses print negative numbers ('(- 0.43)') and the SE is another value: no stored estimate carries its SE as its effect.

### ppi_mean applies disjoint-sample variance and lambda formulas to overlapping f_all and f_lab

`scripts/extraction/ppi.py:70` · methods · confidence 0.95

```
lam = 0.0 if sf <= 0 else min(1.0, max(0.0, cov / (sf * (1 + n / N))))
    theta = y_lab.mean() + lam * (f_all.mean() - f_lab.mean())
    var = lam ** 2 * _var(f_all) / N + _var(y_lab - lam * f_lab) / n
```

estimate() and _selftest pass f_all containing all N papers (including the n labelled papers f_lab) into the PPI++ variance formula derived for disjoint labelled and unlabelled sets. For a superpopulation target E[Y], the true variance is Var(y - lam*f)/n + (2*lam*Cov(y,f) - lam^2*Var(f))/N, so when 0 < lam < Cov/Var(f) (always true here when Cov > 0), var underestimates the superpopulation variance (at n = N, where theta == y_lab.mean() with true variance Var(y)/N, the formula outputs a strictly smaller variance). For the finite-population corpus target y.mean() (assumed by setting se = 0 on fully labelled strata), the true SRS variance is (1 - n/N) * S^2(y - lam*f)/n with optimal lam = Cov/Var(f), so var is overly wide and fails to vanish as n -> N.

**Fix:** Decide explicitly between finite-population and superpopulation inference: for finite-population corpus estimates, use lam = clip(cov / sf, 0, 1) and var = (1 - n / N) * _var(y_lab - lam * f_lab) / n; for superpopulation PPI++, pass the disjoint unlabelled array f_unl of size N_unl = N - n into ppi_mean and use N_unl in both lam and var.

**Checked:** real, nothing stored is affected.

estimate() and the selftest pass all N papers, the n labelled ones included, as f_all, while var = lam^2*s2(f)/N + s2(y - lam*f)/n is the formula for disjoint sets. 4,000 simulated draws through ppi_mean (model accuracy 0.9): for the corpus mean, the selftest's target, the SE is 1.14x the true SD of the error at n = 20 of N = 114, 1.39x at 40, 2.14x at 80 and stays positive at n = N (coverage 0.98 to 1.00); for a superpopulation mean it is 0.92x to 0.83x (coverage 0.93 falling to 0.89). At N = 600, n = 40 both are within 5%. labeling/ppi_estimates.json (2 Nov) was computed with 0 labelled papers: all 73 estimates are the model-only value with badge ai_only, so this code path never ran on stored data; PPI was dropped on 18 Nov and nothing imports ppi.py.

### MIN_LABELLED guard checks corpus-wide labelled papers instead of labelled papers in the cell

`scripts/extraction/ppi.py:245` · bug · confidence 0.95

```
"badge": "ai_only" if n_lab_u < MIN_LABELLED else ("ppi" if lam > 0 else "classical"), "strata": parts}
    if n_lab_u < MIN_LABELLED:
        out["theta"], out["se"], out["ci"] = model_only, float("nan"), [float("nan")] * 2
```

n_lab_u counts all labelled papers in stratum U (len(lab)) regardless of whether any of them contain rows matching spec['cond']. Once 5 papers are labelled anywhere in U, every rare category cell (mean_g_<field>_<c>) bypasses the ai_only fallback even when 0 or 1 labelled papers actually belong to that category, outputting NaN (when yv_lab.sum() == 0) or an invalid 1-paper interval badged as 'ppi' or 'classical', contrary to the docstring ('Cells with fewer than MIN_LABELLED labelled papers show the model value with the ai_only badge and no interval').

**Fix:** For conditional mean (ratio) specs, count labelled papers in U with yv_lab > 0 (or non-zero support in the cell) and use that cell-level count for the MIN_LABELLED threshold and bootstrap eligibility.

**Checked:** real, nothing stored is affected.

n_lab_u adds len(lab), every labelled paper of U (lines 188, 203), whatever the condition of the cell. Constructed through estimate(): 9 labelled papers of which one has rows of the category -> badge 'classical', theta 0.900, se 0.0000, interval [0.9, 0.9]; 8 labelled papers, none with the category -> badge 'classical', theta NaN; the docstring promises the model value with ai_only in both. labeling/ppi_estimates.json (2 Nov) was computed with 0 labelled papers: all 73 estimates are the model-only value with badge ai_only, so this code path never ran on stored data; PPI was dropped on 18 Nov and nothing imports ppi.py.

### validation_record silently drops all coder data from release exports

`scripts/extraction/pull.py:272` · bug · confidence 0.95

```
pm = paper.get("paper_metadata") or {}
```

pull.py supports both dataset exports (paper['paper_metadata'] and paper['records']) and release exports (paper['result']['paper_metadata']), as handled in human_record (lines 113-131). However, for validation workflows (judgment, check, routed; lines 346-352), main() calls validation_record(p, mode) for both export shapes, and validation_record only reads paper.get('paper_metadata') and paper.get('records'). On any release export of a validation dataset, pm is {} and recs is [], silently writing empty study fields, None tables, None notes, None review flags, and status None to labeling/corrections/<rid>.<coder>.<mode>.json.

**Fix:** Detect the export shape in validation_record (as human_record does, or pass kind): for release exports read pm from (paper.get('result') or {}).get('paper_metadata') or {} and any review fields from paper.get('result').

**Checked:** real, nothing stored is affected.

validation_record reads paper['paper_metadata'] and paper['records'] only, while main() sends both export shapes to it (lines 336, 346-347). Called in memory on a paper of exports/trial_backup_2026-11-18b/judgment_coder1.json with four answers set: the dataset shape returns scale 'micro', one j_tasks row, status 'verified', full_review 'yes'; the same content in the release shape (result.paper_metadata) returns None for all four. All 33 export files on disk are dataset exports and none lies at the top level of labeling/metalens/exports/, the only place pull.py reads.

### Order-dependent ref_done lets non-main or empty estimates shadow the main reference statistics

`scripts/extraction/split.py:949` · bug · confidence 0.95

```
if key not in ref_done and (role == "main" or has_ref):
```

assemble iterates em['estimates'] in raw model output order and emits only the first reference row per key = (vs_arm_id, outcome_id, subgroup, horizon) where role == 'main' or has_ref. Two bugs occur: (1) if a supporting or robustness estimate with has_ref=True (for example, a robustness subsample or an estimate with n_ref but mean_ref=None) precedes the main estimate, it adds key to ref_done, creates a reference row with is_main=False and the non-main estimate's statistics, and drops the main estimate's reference mean; (2) if a main estimate with has_ref=False precedes another estimate sharing key (a supporting descriptive table or another treatment arm's main estimate) that does have mean_ref, the empty reference row blocks it and silently loses the reference mean. Additionally, key uses raw e.get('subgroup') (line 906) while base['subgroup'] normalizes falsy values to 'full sample' (line 903), allowing duplicate reference rows when one estimand has subgroup=None and another has 'full sample'.

**Fix:** Normalize subgroup to e.get('subgroup') or 'full sample' in key, and select the best estimate per key before emitting reference rows (preferring role == 'main' with ref_mean is not None, then any estimate with ref_mean is not None, then has_ref, then role == 'main'), setting is_main True whenever any main estimate uses that key.

### Reversing a percent-change effect of removal uses negation instead of -100*ev/(100+ev)

`scripts/extraction/split.py:998` · methods · confidence 0.95

```
ev = -ev if ev is not None else None
```

When reversed_sign is True (a removal/ban study reporting the effect of losing the AI), lines 955-958 handle percent changes (effect_scale == 'percent' or effect_type == 'percent_change') by negating ev and flipping/negating (lo, hi) while leaving se unchanged. Because a percent change is relative to the starting arm's level (Y_no_ai = (1 + ev/100) * Y_ai), the effect of having AI relative to no AI is -100 * ev / (100 + ev) percent, not -ev. For example, a -20% drop on removal is a +25% gain from AI (not +20%), a +50% time increase on removal is a -33.3% time reduction (not -50%), and any removal increase >= 100% produces an impossible value <= -100%.

**Fix:** Add an elif branch for (est.get('effect_scale') == 'percent' or est.get('effect_type') == 'percent_change') and isinstance(ev, (int, float)) and ev > -100 that sets printed = ev, ev = -100 * printed / (100 + printed), transforms lo and hi via -100 * bound / (100 + bound) when bound > -100 (swapping lo and hi), and scales se = se / (1 + printed / 100) ** 2 via the delta method.

### In-place mutation in merge_estimates produces duplicate estimate_ids on completion pass

`scripts/extraction/split.py:1311` · bug · confidence 0.95

```
seen_id[eid] += 1; e["estimate_id"] = f"{eid}.{seen_id[eid]}"
```

merge_estimates appends the original estimate dicts from answers without copying and mutates e["estimate_id"] in place. When run_estimates finds unanswered estimands (line 1316) and runs the completion pass, it appends the fill answers to answers and calls merge_estimates(answers, ids) a second time (line 1323). Any ID renamed during the first merge (for example, part 2's "E1" mutated to "E1.2") is seen as a distinct base ID "E1.2" on the second merge, so when the fill pass also emits "E1", seen_id["E1"] increments from 1 to 2 and assigns "E1.2" again—producing duplicate estimate_ids in em["estimates"] (and mutating the cached answer dicts in memory). Even in a single call, if a model emits "E1", "E1.2", and "E1", the newly generated "E1.2" collides with the existing one because generated IDs are never checked against already-used IDs. Duplicate estimate_ids break finish()'s corrected/unverified sets (lines 1173-1180), which can wrongly tag an unrelated estimate "sign unverified" (excluding it from pooled panels) or suppress a genuine sign_vs_text warning, and corrupt downstream consumers keyed by estimate_id.

**Fix:** Copy each estimate dict (dict(e)) in merge_estimates instead of mutating answers in place, and track a set of all assigned estimate_ids, incrementing the numeric suffix until f"{eid}.{k}" is not already in the used set.

### Study-level _runs and majority overrides target different containers in annotate() vs annotate_majority()

`scripts/extraction/stability.py:298` · inconsistency · confidence 0.95

```
rec["_runs"] = {"found": n_runs, "of": n_runs, "alt": alt(des["study"])}
```

annotate() writes study-level _runs onto the top-level record dict (rec["_runs"]), whereas annotate_majority() on line 459 applies majority-adopted study values and _runs onto a nested sub-dict (apply(rec.setdefault("study", {}), maj["study"], "study")). Because one() calls annotate() and then annotate_majority(), either: (a) if record.json stores study fields at top level, annotate_majority() writes adopted study fields and _runs into a spurious rec["study"] dict and never updates the actual study fields or rec["_runs"]; or (b) if record.json stores study fields under rec["study"], annotate() puts _runs in the wrong location for 2-run papers and annotate_majority() leaves stale 2-run rec["_runs"] behind. Checking split.py and merge.py settles which layout is canonical.

**Fix:** Use the exact same study container (either rec or rec["study"]) in both annotate() and annotate_majority() matching record.json's schema, and strip any stale _runs from the unused location.

**Checked:** real, nothing stored is affected.

annotate() writes the study's _runs on the record itself (rec['_runs']); annotate_majority() and every reader (metalens.unstable_cells and _conf, merge.runs_cols) use rec['study']['_runs']. All 122 stored records have two extra runs, so the majority step wrote study._runs where it is read; each also keeps the unread two-run rec['_runs'] (its alt fields differ from study._runs in 39 records). A paper with a single extra run would show its readers no study-level disagreement.

### majority() drops runs that omitted an optional field, turning 2-vs-1 majorities into false unsettled cells

`scripts/extraction/stability.py:404` · bug · confidence 0.95

```
votes = [(name, d["raw"]["study"][f]) for name, d in per_run if f in d["raw"]["study"]]
```

compare_design() only inserts field f into out["raw"]["study"] (line 245), tasks (line 253), and arms (line 260) when f is present in either the primary or that run. For an optional field (e.g., focus_topic_secondary) absent in both primary and r2 but present in r3, f is omitted from r2's raw dict. majority() then filters `if f in d["raw"]["study"]` (and similarly on lines 410 and 416), dropping r2's None vote. decide() then sees only 2 readings (None vs value) instead of 3 (None, None, value) and marks the cell "unsettled" instead of "settled" on None.

**Fix:** Collect `(name, d["raw"]["study"].get(f))` for every run in per_run (and for tasks/arms, every run where the task/arm was matched in d["raw"]["tasks"] / d["raw"]["arms"]), without filtering out runs where f is absent.

**Checked:** real, nothing stored is affected.

majority() with a field absent from the primary and from r2 and present in r3 returns 'unsettled' on two readings, where three (none, none, value) would settle on none. In the stored pass files no run that matched a unit lacks a field (0 of 9,192 cells: every design.json carries every field); the 552 cells with two readings are tasks or arms a run did not have.

### Re-running stability.py does not restore primary design values, leaving stale overruled cells in record.json

`scripts/extraction/stability.py:451` · data-safety · confidence 0.95

```
if d["from"] != "primary":
```

When annotate_majority() adopts a non-primary value, set_cell() overwrites the field's value and adds settled_by in record.json. On a subsequent run of stability.py (e.g., after re-extracting a run, adding a run, or running with only --runs r2), if the cell now becomes "agree", "unsettled", or "settled" with from == "primary", annotate_majority() skips updating the cell (lines 443, 451, 455) and annotate() never resets design cells from P["design"] (nor strips runs_settled/runs_unsettled/runs_wording issues on line 294). As a result, record.json silently keeps the stale overruled value and settled_by marker while its issues report the new outcome.

**Fix:** Reset design cells in record.json from P["design"] (clearing settled_by) before applying majority overrides, and include runs_settled, runs_unsettled, and runs_wording in the issue-stripping list in annotate() on line 294.

**Checked:** real, nothing stored is affected.

annotate_majority() applied twice in memory (first r2 and r3 say 'field', then r3 says 'lab'): the record keeps value 'field' with settled_by r2 while the new issue reads "'lab' by 2 of 3 readings". Of the 246 stored design cells with settled_by (task_label apart) 233 equal what the majority recomputed from the pass files adopts today and the other 13 are ai_role cells rewritten afterwards by relabel.py: none is stale.

### MODEL_NAME regex strips hyphenated quantities before number verification

`scripts/extraction/study_summary.py:159` · bug · confidence 0.95

```
MODEL_NAME = re.compile(r"\b[A-Za-z]+[-‑]\d[\w.]*")      # GPT-4, GPT-4o, Claude-3.5: a name, not a quantity
```

Before extracting numbers from each summary sentence on line 180, MODEL_NAME.sub('', ...) deletes every match of any alphabetic word followed by a hyphen and a digit. This strips genuine quantitative phrases such as 'to-7' in 'a 1-to-7 scale' (literally an example in check()'s docstring on line 168), 'top-10' in 'top-10%', 'bottom-25' in 'bottom-25%', 'to-30' in 'up-to-30%', or 'week-4'. Hallucinated numbers in any such construction bypass verification completely and pass as ok.

**Fix:** Restrict MODEL_NAME to known AI model prefixes (such as GPT, Claude, Gemini, Llama, Mistral, Qwen, DeepSeek, PaLM, Gemma, Phi, Command, DALL-E) rather than matching any [A-Za-z]+ followed by a hyphen and digit.

**Checked:** real, nothing stored is affected.

Called the pieces on the lead's examples: MODEL_NAME removes 'to-7' from 'a 1-to-7 scale', 'top-10%' and 'week-4', so those numbers are never looked up. Over the 114 stored summaries (112 ok, 2 check) the pattern removed 27 tokens of 8 kinds, all model names (GPT-4, GPT-4o, GPT-4.1, GPT-5, GPT-2, ChatGPT-4, ChatGPT-4o); no quantity was removed. Rerunning check() on the stored sentences reproduces every stored status.

### Summary verification skips years so hallucinated study years pass as ok

`scripts/extraction/study_summary.py:180` · bug · confidence 0.95

```
for tok, v, d in numbers_in(MODEL_NAME.sub("", s.get("text") or "")):
```

Lines 170 and 178 explicitly pass years=True to claims.numbers_in() when indexing numbers from the record brief (which includes period_start_year and period_end_year, line 42) and estimate context. Line 180 omits years=True, using the default years=False. As a result, any year stated in a generated summary sentence (for example, a hallucinated '2022' when the study ran in '2024', or an uncomma'd 4-digit count in the year range) is ignored by check(), receives status 'ok', and can be published on the study page.

**Fix:** Pass years=True to numbers_in() on line 180: numbers_in(MODEL_NAME.sub("", s.get("text") or ""), years=True).

**Checked:** real, nothing stored is affected.

Read and ran: the record text and the cited estimates are indexed with years=True (l. 170, 178) but the sentence is parsed with the default, so an integer from 1950 to 2049 in a sentence ('2022', '2000 workers', '2,000') is skipped. Over the 114 stored summaries, 1,177 numbers were checked and none was skipped as a year: no stored sentence states such a number.

### res lookup dictionary overwrites earlier rows sharing (record_id, task_id, arm, measure)

`scripts/extraction/synthesize.py:63` · bug · confidence 0.95

```
res = {}
    for r in results:
        res[(r["record_id"], r["task_id"], r["arm"], (r["measure"] or "").strip().lower())] = r
```

A paper routinely has multiple rows in results.csv for the same (record_id, task_id, arm, measure), such as a full-sample estimate alongside subgroup rows, multiple horizons, or multiple vs_arm contrasts. Because res is keyed only by those four fields and overwrites on collision, the last row in results.csv wins. A statement about the full sample then inherits the last subgroup or horizon row's Hedges' g (passed to the model in group_text and printed in the synthesis markdown) and categories.

**Fix:** Index results by subgroup and horizon in addition to (record_id, task_id, arm, measure), and resolve bare task/arm/measure references to the full-sample/main row rather than letting later subgroup rows overwrite it.

**Checked:** real, a stored result is affected (1 statement, listed without its g in 5 of the 15 drafts under labeling/synthesis/ (ai_role__open_ended_assistance, complexity__complex, design_type__randomized_between, finding_type__productivity_quality, outcome_class__performance; 23 Oct 2026) and sent to the model without it. Drafts of the October pilot, superseded by scripts/analysis/section_summary.py; nothing on the live site reads them.). **Status:** not fixed: retired script.

Ran attach() in memory over the dataset the stored drafts were built from (commit d7408324, 23 Oct 2026, read with git show: 27 statements, 66 result rows, 4 papers): 8 of 54 (record, task, arm, measure) keys have several rows and 2 matched statements sit on such a key. 43d60f4bf29e:7 ('T2/T2/Subjective coherence quality') took the last row (subgroup 'correct response', no g) instead of the full-sample main row (g = 0.757). On today's dataset 437 of 1,168 keys have several rows.

### attach() fails to match result_refs with subgroup/horizon brackets or slashes in measure names

`scripts/extraction/synthesize.py:70` · bug · confidence 0.95

```
ref = (s.get("result_ref") or "").split("/")
        row = None
        if len(ref) == 3:
```

summarize.py formats result_ref strings as tid/arm/measure with optional [subgroup] and [horizon] suffixes (e.g. T1/A1/time [novices]) and resolves them case-insensitively with whitespace normalization. In synthesize.py, splitting on "/" without a maxsplit and checking len(ref) == 3 rejects every measure containing a slash (e.g. words/min, tasks/hour), and line 73 looks up ref[2].strip().lower() without stripping [subgroup]/[horizon] suffixes or normalizing task_id/arm case. Whenever row fails to match, line 74 also sets t = None, dropping the statement's task_label, finding_type, ai_role, design_type, outcome_class, complexity, and g so it is silently omitted from every synthesis group except sample_expertise.

**Fix:** Normalize whitespace and case, split with split("/", 2) so slashes inside measure names are preserved, parse optional [subgroup] and [horizon] suffixes from the measure segment (or use result_ref_resolved indices if stored in statements.csv), and match against results.csv consistently with summarize.py.

**Checked:** real, a stored result is affected (14 of 27 statements are in no draft but the sample_expertise ones (e.g. 8e1009b68ca0:4 only in sample_expertise__not_applicable.md; all 7 statements of 7c28763e769d only in sample_expertise__expert.md), which is why those three drafts hold 27 statements and all the others together 10. October pilot drafts, superseded.). **Status:** not fixed: retired script.

Same run of attach() on the 23 Oct dataset: of 24 statements with a result_ref only 10 find their row. The 14 others carry a [subgroup] or [horizon] bracket (10) or trailing text such as ' vs C: -40% (main)' (4); all 14 match a row once that is stripped. No slash inside a measure name occurs there (one does today, 'Calls/Hr'). On today's dataset 29 of 36 references fail.

### Synthesis cache key omits Hedges' g, title, year, PROMPT, and model

`scripts/extraction/synthesize.py:157` · data-safety · confidence 0.95

```
key = hashlib.sha256(json.dumps(sorted((s["id"], s["statement"]) for s in items)).encode()).hexdigest()[:12]
        name = f"{dim}__{re.sub(r'[^a-z0-9]+', '_', str(val).lower()).strip('_')}"
        hit = cache.get(key)
```

group_text(items) sends each statement's Hedges' g, title, and year to the model using PROMPT and a.model, but key hashes only (s["id"], s["statement"]). If coder corrections or a bug fix update g in results.csv, or if PROMPT or --model changes, synthesize.py silently reuses the stale cached paragraph; the output markdown then pairs prose citing old effect sizes with the updated g values under Statements.

**Fix:** Include PROMPT, a.model, and the full prompt payload (e.g. group_text(sorted(items, key=lambda s: s["id"]))) in the SHA-256 cache key.

**Checked:** real, nothing stored is affected.

Read: the key hashes (id, statement) pairs only; g, title, year, PROMPT and the model are in the request and not in the key (the docstring, l. 14, promises only 'a group whose statements have not changed'). Stored: the last 15 records of labeling/synthesis/.cache.jsonl are the 15 drafts on disk and each draft's paragraph is that run's own answer (14 ok, 1 rejected), so no stored paragraph was served from an older call.

### Cache key omits card content and permanently caches degraded cards when design.json cannot be read

`scripts/extraction/task_label.py:129` · data-safety · confidence 0.95

```
key = f"task:{tid}:run={r}"
```

The cache key includes only task_id and run index, while phash() hashes only the prompt, schema, and CARD_VERSION, never the rendered card. Because cards(rid) (lines 85-88) silently swallows any exception reading design.json ('the design file may be mid-write'), a run executed while design.json is missing or mid-write sends a card missing all four complexity dimensions and task_notes and permanently caches the degraded result under task:{tid}:run={r}. Subsequent re-runs after design.json is finished or after estimands.json/design.json is fixed silently return the stale cached labels.

**Fix:** Include a short hash of the rendered card text in the cache key (e.g., f'task:{tid}:card={card_hash}:run={r}'), and do not silently swallow unexpected read/parse errors on design.json when a design file exists.

**Checked:** real, nothing stored is affected.

Read: the key is task:<tid>:run=<r>; the folder hash covers prompt, schema and CARD_VERSION, not the card's content, and cards() swallows a failed read of design.json. Stored: all 122 estimands.json and design.json were last written 18 to 20 Nov, before the first label batch was submitted (27 Nov 00:39); every design.json exists and parses; task ids of estimands.json equal those of task_labels.json in all 122 papers. The card text itself is not stored in the cache, so this rests on the file times.

### annotate() leaves stale settled task_label and entry_type when a task becomes unsettled

`scripts/extraction/task_label.py:194` · bug · confidence 0.95

```
t["task_label_runs"] = {"found": 1, "of": len(runs), "alt": {"task_label": [[k, 1] for k in keys]}, "settled_by": "unsettled", "confidence": r["confidence"]}
```

In the unsettled branch (lines 193-195), annotate() updates task_label_runs and adds a task_label_unsettled warning, but never clears or resets t['entry_type'], t['task_label'], or t['task_label_components']. When re-annotating a record whose task was settled in a prior run and is now unsettled, the old settled entry_type (still carrying settled_by='two runs'), task_label (source='task card'), and components remain in record.json and are read by downstream analyses and the dashboard as settled values.

**Fix:** In the else branch, set t['entry_type'] = {'value': None, 'source': 'task card', 'settled_by': 'unsettled'}, set t['task_label_components'] = [], and clear t['task_label']'s value to None (with source='task card', proposed=None) while keeping pass d's original value in t['task_label_d'].

**Checked:** real, nothing stored is affected.

Read: the unsettled branch (l. 193-195) writes task_label_runs and the issue but leaves entry_type, task_label and task_label_components as they were. Stored: no entry is unsettled (237 entries: 230 by two runs, 7 by a third run), every record.json was annotated once (27 Nov 02:41-02:42), and its entry_type, task_label and components equal task_labels.json in all 237 tasks, as do the 211 entries of the release's task_types.json.

### pilot_fields emits duplicate exhibit_id values when two exhibits share an id

`scripts/extraction/validation_imports.py:633` · bug · confidence 0.95

```
xid = x.get("id"); hit = cited.get(id(x)); panels = x.get("panels") or []
```

cited_by_table explicitly keys by id(x) because papers can have two exhibits sharing an id (for example Table 1 in the main text and Table 1 in the appendix). However, pilot_fields still writes the raw xid as exhibit_id into both meta['exhibits'] (line 636) and meta['exhibit_cells'] (line 648). When two exhibits share an id, both exhibit rows and all of their cells share the same exhibit_id, so downstream lookup by exhibit_id mixes cells from both exhibits into a single exhibit during the check workflow.

**Fix:** Pre-scan exhibits for duplicate x.get('id') values and assign a disambiguated exhibit_id (such as appending ' (p. <page>)' or a sequential suffix) consistently to both ex_rows and cell_rows when an id appears more than once.

**Checked:** real, a stored result is affected (labeling/metalens/import_pilot/1942be59817d.json: 12 main estimates (E1-E3 and E7-E15 _main) sit under Table 1/2/3 of pp. 34-36 (descriptive statistics, ANOVA) although they cite the regression tables of pp. 37-39, which show n_cited 0 and so cannot be drawn for the extraction check; 9505d2b709f9.json: 1 cell (est_29_3, 5.9%) under Figure 8 of p. 15 instead of Figure 8 of p. 17. In all 13 cells and 8 exhibit rows with a wrong n_cited in 2 files (local, gitignored). From the same resolution, labeling/split/1942be59817d/record.json holds 36 false source warnings on those 12 estimates (3 of their 4-5 triage points; below the routing threshold of 6 either way). The dashboard release drops these fields (scripts/dashboard/build.py REVIEW_ONLY).). **Status:** fixed 30 Nov 2026.

4 of the 115 stored pilot imports carry repeated exhibit ids (12 ids in 1942be59817d, 221ab826bf01, 6d27b84170f5, 9505d2b709f9: a 'Table 1' in the text and another in the appendix). The cells are merged before pilot_fields sees them: pass_checks.exhibit_of (lines 73-78) returns the first exhibit with the id, so cited_by_table puts every estimate on the first twin and the second gets n_cited 0. Checked against the transcriptions in exhibits.json: 0.417*** stands in Table 1 of p. 37, not in Table 1 of p. 34.

### norm() maps empty lists to empty tuple instead of None and skips case/whitespace normalization

`scripts/extraction/validation_report.py:56` · bug · confidence 0.95

```
return tuple(sorted(str(x) for x in v))
```

When a multi-select design field (such as focus_topic_secondary or data_source) is left blank and stored as [], norm([]) returns (), which is not None. In coder-model agreement (line 112), hv is () rather than None: if the model stored None, () == None produces a spurious disagreement on an empty field; if the model stored [], () == () counts both-blank as agreement (inconsistent with scalar fields). In coder-coder agreement (line 166), two coders leaving a multi-select field blank both yield () and are counted as agreement, inflating the rate. List items are also not stripped or lowercased, unlike scalar values on line 48.

**Fix:** Normalize list/tuple elements with strip().lower(), drop empty/None items, and return None when the result is empty: items = sorted(str(x).strip().lower() for x in v if x not in (None, "")); return tuple(items) if items else None.

**Checked:** real, nothing stored is affected. **Status:** fixed 30 Nov 2026.

norm([]) returns () and norm(None) None (called directly). Through judgment(): focus_topic_secondary empty on both sides is counted as an agreement (1/1) when the coder's blank is stored as [] and not counted when stored as null; the record holds [] there in 73 of 122 papers. The lead's other branch (() against a record's None) cannot occur today: data_source, focus_topic_secondary and focus_dimension are never None in a record; and a free term in a multi field is turned into 'other' by pull.human_node before the report sees it, so the case/whitespace point has no bite. labeling/corrections/ is empty, the stored report reads '0 coder passes' and the six trial exports of 18 Nov hold no coder answer, so no rate exists to be wrong.

### j_arms silently drops allow_other disagreements and misroutes cross-side arm verdicts

`scripts/extraction/validation_report.py:161` · bug · confidence 0.95

```
side, code = VP.arm_side(r.get("category"))
```

j_arms.category has allow_other=True (validation_presets.py line 159), so a coder can enter a free term when no standard option fits. VP.arm_side() returns (None, free_term) for free terms, which matches neither side == "ref" nor side == "ai" on lines 133-136, silently excluding those disagreements and inflating arm agreement. Furthermore, if a coder picks an ai:... option on a reference arm or a ref:... option on a treatment arm, routing by side tallies the comparison under the wrong arm-type metric instead of recording a disagreement under the arm's actual role. code is also not normalized via norm() before comparison.

**Fix:** Skip only when norm(r.get("category")) is None; branch on VP.is_reference_row(r) (or bool(x.get("is_reference"))) rather than side, tallying hit = (side == "ref" and norm(code) == norm(a.get("control_type"))) for reference arms and hit = (side == "ai" and norm(code) == norm(a.get("ai_role"))) for treatment arms.

**Checked:** real, nothing stored is affected. **Status:** fixed 30 Nov 2026.

arm_side() returns (None, term) for a typed term and lines 133-136 tally only side 'ref' or 'ai', under the metric of the option the coder chose, not of the arm. Constructed on 0281d68636ec: three reference arms answered with a free term are not counted at all; the treatment arm answered with a reference-arm option gives 0/1 under 'arm control_type (reference arm)'; reference arms given a treatment option give 0/3 under 'arm ai_role (treatment arm)'. Tasks and outcomes count a free term as a disagreement. In 37 of 709 arm rows (7 of 89 in round 1) the model's own code is other or none, which the enum does not offer. labeling/corrections/ is empty, the stored report reads '0 coder passes' and the six trial exports of 18 Nov hold no coder answer, so no rate exists to be wrong.

### write_reference does not enforce stop-at-first-false after adjudication, leaking overruled coder cells into labels_reference.csv

`scripts/screening/adjudicate.py:154` · bug · confidence 0.95

```
row[c] = norm_cell(c, ra[rid].get(c)) or norm_cell(c, rb[rid].get(c))
```

When Coder A stops early at a false criterion (e.g. c1=false, leaving c2..c4 blank) and Coder B continues (c1=true, c2=true, c3=true), only c1 appears in labels_disagreements.csv. If adjudication resolves c1=false, write_reference sets row[c1]=false from agreed and then copies Coder B's unverified c2..c4 values into labels_reference.csv without applying common.apply_stop_rule. This violates the stop-at-first-false invariant in stored reference labels and contaminates downstream per-criterion evaluation against labels_reference.csv. Conversely, if adjudication overturns c1=false to true or unclear, c2..c4 are silently copied from Coder B alone without ever being checked by Coder A or the adjudicator.

**Fix:** Import common.apply_stop_rule and apply it to each constructed reference row over row_tiers(row) before writing labels_reference.csv so any criteria after an agreed false are blanked; additionally, when an earlier false is overturned to true or unclear, flag downstream single-coded criteria for adjudication rather than silently copying one coder's answers.

**Checked:** real, nothing stored is affected.

write_reference() fills a cell with either coder's value and never applies the stop rule, so an agreed false can stand beside the other coder's later answers. The stored labels_reference.csv did not come from it: it was written by adjudicate_ui.py --collect, which applies the rule (line 302), and 0 of its 354 rows hold a false next to a non-false cell of the same tier. adjudicate.py's inputs (labels_A.csv, labels_B.csv, labels_disagreements.csv) are no longer in the tree.

### Stop-order disagreements prefill a single coder's 'false' and auto-resolve without adjudication

`scripts/screening/adjudicate_ui.py:145` · bug · confidence 0.95

```
function prefill(r){const f={};if(r.coders.length<2)return f;for(const c of crits(r)){const a=r.coders[0].labels[c.name]||'',b=r.coders[1].labels[c.name]||'';if(a&&b){if(a===b)f[c.name]=a}else if(a||b)f[c.name]=a||b}return f}
```

Because prefill(r) fills any criterion assessed by only one coder, whenever Coder A stops at an earlier criterion (e.g., c1='false', blanking c2) and Coder B stops at a later criterion (c1='true' or 'unclear', c2='false'), prefill(r) leaves c1 unset and prefills c2='false'. verdict(fin, tier) (line 148) sees c2==='false' and immediately returns 'exclude', so resolved(r, st) is true before any adjudicator touches the record. These contested 'reason' records are skipped by 'unresolved only' and nextUnresolved(), exported with resolved: 1, and written by --collect into labels_reference.csv using the later-stopping coder's criterion. Even if an adjudicator clicks 'false' on c1, c2 remains prefilled 'false' (not dimmed as moot on line 179) and both are exported as 'false'.

**Fix:** Do not prefill single-coder values (especially 'false') in a tier that has a criterion disagreement between coders, or require every contested criterion in a tier to be explicitly decided (or mooted by an explicit st.final 'false') before tierDone/resolved returns true.

**Checked:** real, a stored result is affected (No decision: both coders exclude all 34 records. The per-criterion rows of screening/abstract/T1/tables/t1_initial.tex (kept on file, not the manuscript's table) count these cells: without them 'AI as the treatment' has n 80 instead of 104 and agreement 0.72 instead of 0.69 (kappa 0.54 instead of 0.49), per person 0.85 instead of 0.80, design 0.88 instead of 0.84, work outcome 0.87 unchanged. Whether any of the 44 cells is wrong takes the adjudicators.). **Status:** open: for the adjudicators (34 records, no decision changes).

The page does prefill a criterion that only one coder holds and counts the tier as settled (run on constructed records), but not as the lead describes: the labels it is given are the rule-applied ones (labels_long.csv, line 221), in which a coder's true or unclear beside their own false is already blanked, so the other coder's false is prefilled and the record lands in the 'agreed' queue. In the stored reference 44 T1 false cells in 34 records (35 cells in agreed, 8 in flagged, 1 in recorded records; never saved by the adjudicators, not corrected later) rest on one coder's false where the other coder's raw answer was true or unclear, e.g. 057724b12f35: coder2 u,f,-,- and coder3 f,-,f,- give the reference f,f,f,-. The page states the rule ('only one coder assessed the criterion and the other stopped earlier', line 133), so this can be read as intended; in these cells the other coder had not stopped earlier. A borderline call.

### Unrecognised reviewer_include entries are silently treated as exclusions

`scripts/screening/apply_n_rule.py:51` · bug · confidence 0.95

```
inc = rv["reviewer_include"].strip().lower() in YES
```

Line 48 sets reviewed=True for any non-empty reviewer_include string, and line 51 treats any value not in YES as False (exclude). If a reviewer writes 'unclear', 'maybe', 'check', 'incl', 'T1', or a typo such as 'yse' in review_queue.csv, the script silently excludes the paper across all tiers and omits it from unresolved.csv without warning.

**Fix:** Define an explicit NO set (e.g., ('n', 'no', '0', 'false', 'exclude', 'f')) and raise a ValueError when a non-empty reviewer_include value is in neither YES nor NO (or treat 'unclear'/'maybe' as unreviewed).

**Checked:** real, nothing stored is affected.

In the constructed run of apply_n_rule.main() (output in the scratch directory) a reviewer_include of 'unclear' excluded the paper from every tier and left it out of unresolved.csv. apply_n_rule.py belongs to the earlier one-run protocol: its inputs (fulltext_decisions.jsonl, review_queue.csv) and its outputs (final/summary.json, T1_includes_*.csv) exist nowhere in the working tree or in the git history, and the flow figure is built by scripts/search/paper_tables.flow_counts from other files.

### Decisions written to the review file are ignored on re-run and noted or 'other' rows are mishandled

`scripts/screening/batch_reference.py:107` · data-safety · confidence 0.95

```
choice = (d.get("decision") or "").strip()
```

Although the docstring specifies reading 'decision' from the review file and lines 143 and 151-152 overwrite the review CSV in place with decision, decision_cells, and decision_note, line 107 reads choice solely from the decisions CSV (d.get('decision')) and ignores r.get('decision'), while line 108 does read r.get('decision_note') and line 115 reads r.get('decision_cells'). As a result: (1) re-running without the decisions CSV or editing decision directly in the review CSV silently discards every adjudicated coderN choice without a note, replacing it with the suggestion or rule-1 merge and overwriting r['decision'] with 'accept (silence)'; (2) any previously accepted or coder-chosen row that had a note written into r['decision_note'] is coerced to choice = 'other' on a subsequent run without d; (3) if a reviewer typed a note in the UI without selecting a radio button (d['decision'] == '', d['note'] != ''), line 108 forces choice = 'other', fails len(cells) != 4, and drops the record from the reference output; and (4) a genuine choice == 'other' awaiting decision_cells hits continue on line 118 before line 143, so its decision and note are never saved to the review CSV.

**Fix:** Read choice from d.get('decision') falling back to r.get('decision') (treating recorded silence markers as empty), do not coerce an empty choice with a note into 'other', persist r['decision'] and r['decision_note'] even when an 'other' row still needs decision_cells, and reject unknown choice values instead of falling through to elif r:.

**Checked:** real, nothing stored is affected.

Replayed main() in memory on the archived T3 batch-2 files (git ab1e5c7a~1): with the decisions CSV it reproduces the stored labels_reference_batch2.csv cell for cell (100 rows). The choice is read from the decisions CSV alone: without that file 2 records change cells (a036c7e2831a tttt to ttut, 1061a078f17a --f- to tftt), no verdict changes and no record drops. A note without a choice is treated as 'other' on purpose (line 108; rule 1 of the docstring): the 4 such rows and the one 'other' all had decision_cells written by hand and are in the reference.

### Incomplete or malformed cell strings are silently written into the reference labels CSV

`scripts/screening/batch_reference.py:129` · bug · confidence 0.95

```
if "?" in cells:
```

After resolving cells, the script only filters out strings containing '?'. It never rejects cells where verdict(cells) == 'incomplete' (for example, when both coders or a sole coder left a criterion blank '-' with no 'f', or when a hand-entered decision_cells string for choice == 'other' contains '-', uppercase letters like 'TUUU', or invalid characters, since line 116 only checks len(cells) != 4). Such records are still written into labels_reference_batch<batch>.csv with blank criterion columns via WORD.get(ch, ''), silently corrupting the reference dataset and omitting them from both the incomplete list and the include/exclude counts on line 153. Similarly, line 120 checks '"f" not in merged and "?" not in merged' instead of verdict(merged) == 'include', allowing an incomplete merged string with '-' to override a suggested exclusion.

**Fix:** Validate resolved cells before writing: require len(cells) == len(crits), set(cells) <= set('tfu-'), and verdict(cells) in ('include', 'exclude'); otherwise append rid to incomplete and continue. On line 120, replace '"f" not in merged and "?" not in merged' with 'verdict(merged) == "include"'.

**Checked:** real, nothing stored is affected.

Only '?' is rejected at line 129: a string with '-' and no 'f' (verdict 'incomplete'), or with any other character, would be written with blank cells and counted nowhere. In the replay of batch 2 none of the 100 final strings is incomplete or malformed: the 72 that hold '-' all hold an 'f', and the 6 records where rule 1 overrode a suggested exclusion all have a complete merged string.

### An 'open' authors' decision on t1_n suppresses coder disagreement, sets high confidence, and can prefill a value

`scripts/screening/calibration_adjudication.py:246` · bug · confidence 0.95

```
if len(nvals) > 1 and not dn:
```

load_decisions() returns rows whose value can be 'open' as well as settled values. Unlike the criterion loop (line 216), lines 246-251 treat any truthy dn dict as settled: when calibration_decisions.csv marks (rid, 't1_n') as 'open', not dn is False so coder disagreements (len(nvals) > 1) are not added to reasons (potentially excluding the paper from adjudication), line 251 sees dn is not None and sets conf['n']['level'] to 'high', and if len(nvals) == 1 line 250 falls through and prefills entry['t1_n'] with that coder's number instead of leaving it None.

**Fix:** Define settled_dn = dn and str(dn['value']).lstrip('-').isdigit() (or dn['value'] != 'open'), suppress 'n: the coders differ' only when settled_dn is true, append 'n: left open by the authors' to reasons and leave entry['t1_n'] = None with level 'low' when dn and dn['value'] == 'open'.

**Checked:** real, nothing stored is affected.

Read lines 243-253: any ledger row for t1_n, 'open' included, suppresses 'n: the coders differ' and sets the level to high. The historical ledger (calibration_decisions.csv, 55 rows) has two t1_n decisions, both numbers (a39e5de02f82 204, 39247fd7c3ea 181); its only 'open' is on a criterion (94c3d65c0e25, work outcome). The script belongs to the first full-text calibration round, whose working files (the coders' Metalens exports, calibration_labels.csv, calibration_decisions.csv, calibration_T1.csv) were removed from the repository on 21 Nov 2026 (commit ea0eb2d1); it cannot run today, and its result survives only as gold v1 inside calibration/labels_reference.csv.

### Older export of the same dataset silently overrides a coder's newer revision when fields are cleared or status drops

`scripts/screening/calibration_collect.py:119` · data-safety · confidence 0.95

```
if key in rows and rk < ranks[key]:
```

read_exports iterates all JSON exports in folder (sorted by filesystem mtime) and keeps whichever record maximizes _rank(rec) = (RANK[status], answered), where answered (line 85) counts every non-empty field including t1_n, review_notes, and *_overturn, even when both records are verified. Because calibration_fetch.py saves a new dated file per day without deleting earlier exports of the same dataset, if a coder revises a previously verified paper—for instance flipping an early criterion from true to false and clearing downstream criteria and t1_n (coders stop at the first false), removing a note, or changing status from verified to flagged—the newer export has a strictly lower _rank and line 119 silently discards it in favor of the stale label. This also contradicts the module docstring and calibration_fetch.py, which state that the newest export wins.

**Fix:** First keep only the newest export per dataset (identified by dataset id or title, ordered by exported_at or date rather than relying solely on mtime) before combining across distinct datasets, and restrict the answered-field tie-breaker in _rank to unverified records counting only CRITS (matching _rank's docstring).

**Checked:** real, nothing stored is affected.

read_exports keeps the record furthest along and the newer export only on a tie, as its own docstring says (the module docstring says the newest wins). Over the 12 historical exports, 131 coder-paper pairs sit in more than one file and 11 differ in their cells: all 11 are a paper present in two different datasets of one coder (unlabelled in one, labelled in 'part 2'), the case the rule was written for, and the stored calibration_labels.csv has the labelled record each time. No dataset has two exports with different cells. The script belongs to the first full-text calibration round, whose working files (the coders' Metalens exports, calibration_labels.csv, calibration_decisions.csv, calibration_T1.csv) were removed from the repository on 21 Nov 2026 (commit ea0eb2d1); it cannot run today, and its result survives only as gold v1 inside calibration/labels_reference.csv.

### Review-page responses run after authors' decisions and can silently overturn them

`scripts/screening/calibration_collect.py:124` · bug · confidence 0.95

```
return apply_responses(apply_decisions(rows), folder)
```

read_exports applies calibration_decisions.csv (apply_decisions) before the coders' review-page exports (apply_responses). If coder1 originally exported a criterion as false, clicked agree on their review page (showing my_label 'false' to flip it to 'true'), and the authors later recorded a formal decision of 'false' in calibration_decisions.csv, apply_decisions leaves values[crit] as 'false' and apply_responses then sees shown == {cur} == {'false'} and flips it to 'true', silently overriding the authors' decision in calibration_labels.csv and all downstream consumers (calibration_review, calibration_adjudication, calibration_gold). If the authors instead decided 'true', apply_responses emits a spurious mismatch warning.

**Fix:** Apply coders' review-page responses to the raw export values first, then apply the authors' decisions on top so formal decisions always win: return apply_decisions(apply_responses(rows, folder)).

**Checked:** real, nothing stored is affected.

The order is as claimed (decisions, then review-page answers). Ran read_exports on the historical exports in the scratch directory with the historical ledger: the decisions change 27 cells, all of coder1; the 47 review-page answers come from coder2 and coder3 only and flip 24 cells; no row has both a decided and an agreed cell, since coder1 never exported a review page. The script belongs to the first full-text calibration round, whose working files (the coders' Metalens exports, calibration_labels.csv, calibration_decisions.csv, calibration_T1.csv) were removed from the repository on 21 Nov 2026 (commit ea0eb2d1); it cannot run today, and its result survives only as gold v1 inside calibration/labels_reference.csv.

### Per-criterion agreement and Cohen's kappa treat unanswered stop-at-first-false cells as a third category

`scripts/screening/calibration_collect.py:281` · methods · confidence 0.95

```
a_, b_ = [p[c] for p, _ in pairs], [s[c] for _, s in pairs]
```

Under this screening protocol coders stop at the first false criterion, leaving later criteria blank ('', line 253). Lines 280-282 compute per-criterion percent agreement and kappa(a_, b_) over all double-coded pairs without filtering out blank cells, treating '' as a third rating category. Every paper excluded at an earlier criterion by both coders counts as an agreement ('', '') on all downstream criteria, inflating both agreement and kappa: for example, on 30 pairs where 15 are excluded at criterion 1 by both coders and the remaining 15 have only 8/15 (53%, binary kappa 0.06) agreement on criterion 2, this code reports 77% agreement and kappa 0.63.

**Fix:** For each criterion c, filter to pairs where both coders actually answered c—e.g. both = [(p[c], s[c]) for p, s in pairs if p[c] and s[c]]—and compute agreement and kappa on both (guarding for empty both and printing len(both)).

**Checked:** real, nothing stored is affected.

Blank cells are a category in the printed agreement. On the stored calibration_labels.csv (13 double-coded papers reviewed by both) this prints agreement 0.31 and kappa -0.41 on criterion 1, against 1.00 on the 3 pairs where both answered: here the blanks deflate, since 8 'verified' records of coder1 have no cell filled. The figure goes to the console only; no file, README or manuscript carries it (calibration_gold.md compares on cells both sides set). The script belongs to the first full-text calibration round, whose working files (the coders' Metalens exports, calibration_labels.csv, calibration_decisions.csv, calibration_T1.csv) were removed from the repository on 21 Nov 2026 (commit ea0eb2d1); it cannot run today, and its result survives only as gold v1 inside calibration/labels_reference.csv.

### Prompt, grouping regex, and page summaries stop at R4 despite RULES defining R1-R8

`scripts/screening/calibration_review.py:161` · inconsistency · confidence 0.95

```
points the other way (quote the sentence or rule at stake in `rule`, R1 to R4 by name
```

RULES (lines 67-107) defines R1 through R8, but RULE_PROMPT (line 161) only asks the model to cite R1 to R4 by name. Because line 750 detects parked R7 flags by matching \bR7\b in the flag text, any R7 flag where the model follows the prompt and does not write the token R7 leaks out of parked into active rule flags and onto the coders' review pages. In addition, build_page only groups by \bR[1-4]\b (line 470) and documents only R1-R4 (line 463), so R5, R6, and R8 flags are never grouped by rule, while coder_page (lines 591-592) lists parked R7 and omits active R8.

**Fix:** Update RULE_PROMPT to request citing R1 to R8 by name, update the regex on line 470 to \bR[1-8]\b, and align the rule summaries in build_page (line 463) and coder_page (lines 591-592) with the active rules in RULES minus PARKED.

**Checked:** real, nothing stored is affected.

RULE_PROMPT names R1 to R4 while RULES defines R1 to R8, parked flags are recognised by the token R7, and build_page groups on R[1-4]. In the historical calibration_review.csv the model's five 'contradicts' flags are 3 parked (they cite R7) and 2 active; one active flag (coder1, 057d94eaeba5, per-patient accuracy) quotes the criterion's own per-recipient sentence instead of R7, so it was listed with the active flags. The script belongs to the first full-text calibration round, whose working files (the coders' Metalens exports, calibration_labels.csv, calibration_decisions.csv, calibration_T1.csv) were removed from the repository on 21 Nov 2026 (commit ea0eb2d1); it cannot run today, and its result survives only as gold v1 inside calibration/labels_reference.csv.

### elusion() compares T1-only misses against all-tier kept counts, PPV, and exclusions

`scripts/screening/evaluate.py:288` · methods · confidence 0.95

```
n_kept = sum(1 for r in dec if r["status"] == "kept")
```

elusion(found=None, tiers=("T1",)) evaluates whether audited exclusions are relevant using only the requested tiers (T1 by default, line 298), yet computes n_kept (line 286) from all-tier status == "kept", pulls PPV from eval_test_*.json["record"]["not_excluded"]["ppv"]["weighted"] across all tiers (line 311), and counts n_excl (line 293) only over all-tier exclusions (status == "excluded"). On a multi-tier decisions.jsonl (T1/T2/T3), this mixes T1-only misses in the denominator with all-tier relevant records in the numerator (overstating abstract-stage recall) and omits records excluded on T1 but kept on T2 or T3 from both n_excl and the audit sample.

**Fix:** Compute n_kept, n_excl, and the test-split PPV for the exact tiers passed to elusion() (e.g., from r["verdicts"] for those tiers and m["tiers"][t]["not_excluded"]["ppv"]["weighted"] for a single tier), and draw tier-specific exclusion audits from records excluded on those tiers rather than only records excluded across every tier.

**Checked:** real, nothing stored is affected.

n_kept, n_excl and the PPV are taken per record while the audit judges the tiers passed in. decisions.jsonl has carried T1 verdicts only whenever elusion() ran (the file of 20 Oct, git 1bf39a4a: 3,508 decided records, each with a T1 verdict alone; the same for today's 3,432), so record and T1 were the same thing. Its report (reports/elusion.md) left the tree on 21 Nov; the recall the manuscript reports comes from screening/abstract/T1/compare.py.

### elusion() silently treats an unfilled audit stratum as zero misses in total misses and recall

`scripts/screening/evaluate.py:309` · methods · confidence 0.95

```
misses = tuple(sum(x[i] for x in parts) for i in range(3))
```

When one audit sheet (e.g., audit_excludes.csv) is filled and the other (audit_title_only.csv) is still empty, lines 295-297 skip the unfilled stratum via continue without adding to parts. Line 307 then sums only the filled stratum and prints "estimated misses, all exclusions" and "recall of the abstract stage" (and writes reports/elusion.md), silently treating the unaudited exclusions as having zero misses and overstating recall.

**Fix:** Only compute and report combined "all exclusions" misses and overall recall when every stratum with n_excl > 0 has audited rows; otherwise report per-stratum figures only and state that overall recall cannot yet be computed.

**Checked:** real, nothing stored is affected.

An unfilled stratum is skipped and the total is printed all the same (lines 295-307). In the one report it wrote (archived elusion.md, git ab1e5c7a~1) the unfilled title-only stratum had 0 exclusions, so nothing was left out; today no pool record lacks an abstract (0 of 12,119).

### score() treats partially filled papers as labelled and passed on, contradicting the UI completion rule

`scripts/screening/excl_audit.py:238` · inconsistency · confidence 0.95

```
ds = [decision(lab[rid]) for lab in coders.values() if rid in lab and any(lab[rid].get(c) for c in ("c1", "c2", "c4"))]
```

The audit page (JS done(s) on line 114 and instructions on line 175) defines a paper as decided only when at least one criterion is "false" or all three of c1, c2, c4 are non-empty. However, score() (lines 238 and 267) accepts any paper with a single non-empty field (such as c1="true" with c2="" and c4=""), for which decision() (line 219) returns "unsure". Such unfinished papers are counted as labelled and "passed", causing them to rejoin the pipeline and inflating the reported share not confirmable and its Clopper-Pearson bound.

**Fix:** Match JS done(s) in Python: define a helper is_done(cells) returning "false" in vals or all(vals) for (c1, c2, c4), and ignore or flag entries that do not satisfy is_done() instead of counting them as "passed".

**Checked:** real, nothing stored is affected.

score() counts a paper with any cell filled as labelled; in the constructed run a paper with c1 = true alone became 'unsure' and passed on, where the page shows it as not decided. In the stored export none of the 44 judge exclusions is filled in part (41 exclude, 3 pass), so the 3 passed on, the share and its bound stand. One decoy is: d6b0162e61d4 (c2 = true only, the result of the review of 20 Nov that changed c2 from false), stored as reader_decision 'unsure'; decoys never pass on and the README's '2 of the 10' is unchanged.

### score() confirms an exclusion when only one of two coders has labelled the paper

`scripts/screening/excl_audit.py:239` · bug · confidence 0.95

```
per[rid] = "unlabelled" if not ds else "confirmed" if all(x == "exclude" for x in ds) else "passed"
```

The docstring states that with two coders a paper is a confirmed exclusion only when both confirm. Because ds (line 238) filters out coders who have not labelled rid, whenever only one of two coders has labelled a paper and marked it exclude, ds is ["exclude"] and all(x == "exclude" for x in ds) evaluates to True. That misclassifies singly-read papers as confirmed exclusions, understating the count of passed-on papers and the one-sided 95% Clopper-Pearson upper bound.

**Fix:** Require every coder to have confirmed before marking a paper confirmed: use len(ds) == len(coders) and all(x == "exclude" for x in ds), and classify papers missing a coder's read as incomplete/unlabelled rather than confirmed.

**Checked:** real, nothing stored is affected.

ds leaves out a coder who has not read the paper, so one coder's 'exclude' confirms it: in the constructed two-coder run 42 of 44 papers were confirmed although the second coder had read one paper. The docstring asks for both coders. The stored audit has a single reader.

### Batch collection drops _tiers and _input, corrupting fulltext_review.py verdicts and quote checks

`scripts/screening/fulltext_screen.py:238` · bug · confidence 0.95

```
_collect(client, store, e)
```

Synchronous mode (line 274) and mock mode (lines 201-202) attach ans["_tiers"] = tiers and ans["_input"] = info before storing answers, but batch mode delegates collection to llm_screen._collect(client, store, e), which has no access to per-paper tiers or truncation info and writes raw answers without _tiers or _input. Downstream, fulltext_review.py line 70 falls back to `tiers = ans.get("_tiers") or [t for t in ("T1", "T2", "T3")]`. Because OUTPUT_BLOCK (line 55) tells the model to return answer="unclear", uncertainty="high", quote="", page=0 for unassessed tiers, every batch-screened paper not assessed for all three tiers gets evaluated across all three tiers: unassessed tiers become uncertain_tiers (preventing record-level excluded from ever being True), empty quotes trigger quote_failed (no_quote), and high uncertainty triggers high_uncertainty, corrupting fulltext_decisions.jsonl, quote_checks.csv, and review_queue.csv.

**Fix:** Store per-custom_id tiers and input info in the batch metadata (or look them up from ids_tiers and paper_text) and write a full-text collector that injects _tiers and _input into each parsed answer before store.add(). In fulltext_review.py, also fall back to load_set() (already imported on line 40) rather than all three tiers when _tiers is missing.

**Checked:** real, nothing stored is affected.

llm_screen._collect stores the parsed answer without _tiers and _input, and fulltext_review.decisions_from_store then falls back to all three tiers; the sync and mock paths attach both. fulltext_screen.py is the earlier one-run protocol (fulltext_judge.py's docstring says so): screening/fulltext holds no store named <hash>_<model>_<effort>, no batches.jsonl and no fulltext_decisions.jsonl, in the tree or in the history, so no stored run came from it.

### Per-tier dropped pool files omit duplicate_of, duplicating dropped records on every rerun

`scripts/screening/identity.py:364` · bug · confidence 0.95

```
dump(tp, prior_t + [dict(projection(d, t), drop_reason=d["drop_reason"]) for d in dropped if t in (d.get("retrieved_by") or [])])
```

fold() attaches both duplicate_of and drop_reason to dropped records (lines 213-214). On line 364, projection(d, t) projects d to the flat per-tier schema (stripping extra keys, which is why drop_reason had to be re-attached manually) but omits duplicate_of. Consequently, duplicate rows written to {t}_pool_dropped.jsonl lack duplicate_of. On any subsequent run of identity.py --apply, line 363 (if not e.get("duplicate_of")) fails to strip the previous run's duplicate entries and line 364 appends all duplicates again, multiplying duplicate counts in per-tier dropped files read by downstream funnel counts. Running identity.py directly on a per-tier pool also fails to restore prior duplicates at line 323.

**Fix:** Pass duplicate_of=d["duplicate_of"] alongside drop_reason on line 364, and update line 363 to also filter legacy entries lacking duplicate_of whose drop_reason starts with "duplicate of ".

**Checked:** no defect.

build_pool.projection() is dict(e, sources=..., verified_by_filter=..., matched=...) (line 383): it copies every key, duplicate_of included (called on a constructed entry). The stored per-tier dropped files carry duplicate_of on every duplicate row (103 of 103 in T1, 152 of 152 in T3) and no record id twice, so line 363 does strip the earlier duplicates.

### Failed cloud writes are never retried on later changes and are hidden by the next successful write

`scripts/screening/label_mobile.py:262` · data-safety · confidence 0.95

```
if (lastError) { dot.classList.add("err"); note.textContent = "Some labels have not reached your account yet (" + lastError + "). They are kept in this browser and are sent with your next change, or when you reload the page." }
```

When write(id1) fails (e.g., transient network drop), id1 stays in pending and lastError is set (line 252). Contrary to the status message, change(id2, ...) (lines 218-227) only calls queueWrite(id2) and never calls flushPending(). When write(id2) succeeds, line 250 unconditionally resets lastError = "" even though id1 is still failed and unretried in pending. status() then falls into the busy branch (pending.size > 0) and shows 'Saving to your account...' indefinitely with no write in flight, hiding the error and stranding id1 locally if the coder closes the tab or switches devices without reloading.

**Fix:** Call flushPending() when making a subsequent change (or after any write() succeeds while pending.size > 0) so failed records are actually retried, and only clear lastError when pending is empty or a retry succeeds.

**Checked:** real, nothing stored is affected.

Same defect as lead 46 (same line): shown by running the page's save code against a stub store; the failed record waits for a reload while the status says 'Saving to your account…'. The only mobile pages ever built were for T3 batch 2 (git history); that batch's coder exports (git ab1e5c7a~1) are JSON exports of the page's own copy, not a read-back of the store (no *_mobile.json exists in the history), and hold 67 of 67, 67 of 67 and 65 of 66 records complete; the one open record carries the coder's note and was adjudicated.

### Navigating while #t1n or #notes is focused leaks values across records and writes t1_n to the wrong paper

`scripts/screening/label_mobile.py:331` · bug · confidence 0.95

```
if (t1n && document.activeElement !== t1n) t1n.value = (l.t1_n === null || l.t1_n === undefined) ? "" : l.t1_n;
```

go(i) (line 339) changes idx and calls render(true) without blurring the currently focused input. When a coder on T1 types a sample size into #t1n and swipes horizontally on #rec (lines 353-357, passive touch listeners that do not blur focused inputs on mobile browsers), #t1n has not fired its "change" event (line 347), so the value is never saved to the previous record; render(true) then skips updating t1n.value because document.activeElement === t1n, leaving the old value displayed on the new record. When #t1n later blurs, the change listener executes change(RECS[idx].id, { t1_n: e.target.value }) with the new idx, attributing the previous paper's sample size (which drives the T1 sample-size gate) to the adjacent paper and losing it from the original paper. Similarly, closing the tab before blurring #t1n silently drops the value, and swiping while #notes is focused leaves the previous record's note in the textarea for the new record (line 332), overwriting the new record's note on any edit.

**Fix:** In go(i), blur document.activeElement before updating idx so any pending change event commits to the old record and render(true) always populates the new record's inputs; also bind #t1n to the "input" event (with debounced write like #notes) so values persist even if the page is closed before blur.

**Checked:** real, nothing stored is affected.

By reading: go() changes idx without blurring, render() leaves a focused #t1n or #notes as it is, and #t1n commits on 'change' to RECS[idx] as it then stands, so a size typed before a swipe goes to the next record. The size field exists on T1 pages only (lines 425-428), and mobile pages were built for T3 batch 2 only: its four exports have t1_n empty in all 267 rows and no note that repeats on another record.

### rescreen.csv re-invalidates newly screened records on every run, including --estimate

`scripts/screening/llm_screen.py:544` · data-safety · confidence 0.95

```
if r["record_id"] in again and p.exists():
```

screen() renames existing <rid>.jsonl files for every record listed in screening/abstract/rescreen.csv, but never deletes rescreen.csv or checks whether p is older than rescreen.csv. Once a record is re-screened and a new <rid>.jsonl is written, the very next invocation (e.g. resuming, running on the pool again, or checking costs) sees p.exists() is True, moves the fresh results to .<stamp>.old, and forces those records to be screened again indefinitely (and overwrites .old if run twice in the same minute). Worse, this runs before the estimate_only early returns (lines 563 and 576), so a read-only --estimate mutates the cache. Also, line 539 parses rescreen.csv with raw line splitting rather than read_csv; checking scripts/screening/build_pool.py would settle whether rescreen.csv has multiple columns (which would make line 539 silently match nothing).

**Fix:** Do not rename files when estimate_only is True. Only rename p when p.stat().st_mtime < rescreen.stat().st_mtime (or archive/remove rescreen.csv once processed), include seconds in the backup stamp, and parse rescreen.csv via read_csv(rescreen) using r['record_id'].

**Checked:** real, nothing stored is affected.

With SCREENING_DIR pointed at scratch, screen() moved the runs of a listed record aside on each of three calls (the third time the fresh runs of the second) and once more under estimate_only with a Gemini model. rescreen.csv has one column, so the line parse is right. Stored: no rescreen.csv exists (pool_update's sandbox writes it into a temporary folder), neither run store holds a .old file, and every record has exactly five runs.

### Cache key omits paper text hash, returning stale verdicts after PDF replacement or OCR

`scripts/screening/n_first.py:104` · data-safety · confidence 0.95

```
key = f"n_first:{PHASH}" + (f":run={run}" if run != "r1" else "")
```

The cache key hashes only SYSTEM and SCHEMA (PHASH) plus the run tag, omitting any hash of the input text or title. When a wrong PDF is replaced (common.rejected_pdfs()) or a scanned PDF is OCR'd (ocr_scanned.py), data/pdfs/txt/<rid>.txt changes, but re-running n_first.py hits the old cache entry and silently returns the stale sample-size verdict from the superseded text.

**Fix:** Include a short SHA-256 hash of the prompt user payload (title and text) in the cache key so updated paper texts trigger a fresh model call.

**Checked:** real, nothing stored is affected.

The cache key is n_first:<prompt hash>[:run=r2] with nothing of the text (fulltext_judge.screen_paper, by contrast, sets the old calls aside when the text's hash changes). For the 599 papers of the gate every answer is dated 4 Nov 2026 and every text file was last written between 18 Oct and 1 Nov: 0 texts are newer than their answers, the six rejected PDFs that were read (replaced on 19 Oct and 1 Nov) included.

### routing() and routing_v2() auto-decide single-run records and silently exclude unvalidated over strings

`scripts/screening/n_first.py:134` · bug · confidence 0.95

```
disagree = len(overs) > 1 or (len(nums) > 1 and abs(nums[0] - nums[1]) > 0.05 * max(1, max(nums)))
```

Three edge cases slip into automatic decisions: (1) If a record has only one run in n_first.csv (e.g. from --runs r1), len(overs) == 1 and len(nums) == 1 give disagree = 0 and route = 0, causing routing_v2() to label it certain_pass or certain_exclude ("both runs..."); conversely, with 3+ runs, abs(nums[0] - nums[1]) ignores runs beyond the first two. (2) SCHEMA defines over_200 as an unconstrained string without enum; if both runs return a non-canonical string like "True" or "yes" with certainty = 1, unit = "individual", n_max = 300, line 137 does not flag unknown, route stays 0, and routing_v2() line 166 ("certain_pass" if g["verdict"] == "true" else "certain_exclude") silently excludes the paper. (3) Line 136 allows r["units"] == "", so studies = [] with n_max = 0 and over = "false" bypasses not_individual.

**Fix:** Add enum constraints to SCHEMA for over_200, unit, and basis; in routing(), force routing when len(rs) < 2, compare max(nums) - min(nums) for disagree, set unknown when any over is not in ("true", "false", "true_firms"), and require r["units"] == "individual"; in routing_v2(), explicitly require g["verdict"] == "false" for certain_exclude and route any other verdict.

**Checked:** real, nothing stored is affected.

All three paths exist in the code and none is taken in the stored runs: every one of the 599 papers has two runs; over_200 takes only 'true', 'false', 'unknown' (311, 837, 50 rows); and the 17 papers with an empty unit list in a run are all in group E (routed), because an empty study list came with n_max = -1 each time. The stored routing files equal what routing() and routing_v2() return on n_first.csv.

### Records already in another tier are silently dropped from the new tier pool and screening batch

`scripts/screening/pool_update.py:112` · bug · confidence 0.95

```
rows = [dict(r, batch=a.batch, added_at=stamp) for rid, r in after_tier[t].items() if rid in new_ids and rid not in before_tier[t]]
```

Lines 101-102 classify a record from the update source as new only when its record_id is absent from before (the all-tiers pool.jsonl), and line 107 sets new_ids from new only. If an update source (such as T1 citation snowballing) discovers a paper that was previously in pool.jsonl only under T2 or T3, it is classified as merged ('in pool as <id>'), excluded from new_ids, never appended to T1_pool.jsonl (because rid in new_ids defeats the rid not in before_tier[t] check), never written to updates/<batch>_ids.txt for T1 screening, and never gains T1 in pool.jsonl's retrieved_by.

**Fix:** For each tier t, identify records newly entering that tier as rid in after_tier[t] and has(after[rid]) and rid not in before_tier[t] without restricting to new_ids; append them to <t>_pool.jsonl, include those ids in updates/<batch>_ids.txt (and log them distinctly in the batch CSV), and update retrieved_by and sources on the existing pool.jsonl entries.

**Checked:** real, nothing stored is affected.

By the code a source record that merges into a pool record held under another tier is logged 'in pool as <id>' and gains no tier; the docstring says such records are 'logged and not added'. In the one update applied (update1, 24 Nov: 27 added, 5 in the pool, 4 duplicates) all 5 merged records were T1 records before (pool.jsonl and T1_pool.jsonl).

### Automated exclusion rules override human verdicts and final inclusion status

`scripts/search/autoanalysis_compare.py:45` · bug · confidence 0.95

```
if rid in v2 and v2[rid]["verdict_v2"] == "exclude": return "excluded at full text: sample size ≤ 200 (gate)", v2[rid].get("group", "")
```

In stage(rid), automated model exclusions—the sample-size gate v2 (line 45) and the pass-2 judge cutoff sc[rid][0] < 0.05 (line 49)—are checked before the final included set (line 51) and SAME_STUDY (line 50), and human decision tables rd (line 46) and aud (line 48) only return when the human verdict is exclude. Consequently, any paper that v2 or sc initially flagged for exclusion and that a human reviewer (in rd or the exclusion audit aud) subsequently overruled and included is misclassified in autoanalysis_comparison.csv and summary counts as excluded at full text.

**Fix:** Check final inclusion (if rid in included and if rid in SAME_STUDY) before the automated exclusion checks, and resolve human verdicts in rd before falling back to v2 and human verdicts in aud before falling back to sc.

**Checked:** real, nothing stored is affected.

Recomputed in memory with the file write removed: stage() calls two included reports 'excluded at full text: judge below the cut', 6373bb8fdd1e and 3774fb533286, the two judge exclusions the audit passed on and included. Neither is among the 91 AutoAnalysis papers matched to our pool: with inclusion checked first, 0 of the 420 rows of team_notes/autoanalysis_comparison.csv change, and the stored file equals the recomputation row by row. The gate line (45) cannot misplace a paper, because flow_counts never includes a gate exclusion.

### download_econpapers permanently caches transient errors and rate limits as missing papers

`scripts/search/institutional_search.py:302` · data-safety · confidence 0.95

```
except SourceError as e:        # a gap in the numbering answers 404
```

fetch() raises SourceError (and its subclass RateLimitError) for HTTP 429, 5xx errors, timeouts, and network dropouts as well as HTTP 404 gaps. Catching all SourceError in download_econpapers both swallows RateLimitError (preventing main() from stopping cleanly) and writes {'n': n, 'status': ..., 'rec': None} into pages.jsonl and seen (lines 303-305). On every future run n is already in seen, so real CEPR papers hit by a temporary outage or rate limit are never retried and are silently lost from the review.

**Fix:** Re-raise RateLimitError explicitly, only persist rec=None to pages.jsonl when the error is actually HTTP 404 (expose status code on SourceError or match HTTP 404), and skip caching (or abort) on transient 5xx/network failures so they are retried on resume.

**Checked:** real, nothing stored is affected.

Reproduced with a stand-in request function and the cache in the scratch directory: a 503 give-up and a quota error are written to pages.jsonl with rec None and are not asked again on the next run. The stored CEPR cache has 5,182 pages for the numbers 16800-21981 without a gap: 5,181 with status 200 and a paper, 1 with 'HTTP 404' (number 21402); no passing failure is cached.

### sources_table and pool_table mislabel duplicate removals as failing search terms

`scripts/search/paper_tables.py:212` · inconsistency · confidence 0.95

```
("\\quad removed: failed the search terms once the abstract was filled in", dropped),
```

In sources_table() (line 212) and pool_table() (line 151), all records in *_pool_dropped.jsonl are reported as 'removed: failed the search terms once the abstract was filled in'. However, _tier_stats() (lines 241-243), sources_table_both() (lines 281-284), flow_figure() (line 723), prisma_figure() (line 757), and flow_table() (line 804) split *_pool_dropped.jsonl into records failing the search terms and duplicate records discovered after abstract backfill (dropped_duplicates). Consequently, sources_table and pool_table overstate search-term removals and contradict sources_table_both and the flow figures. (Line 175 in sources_table also opens {tier}_pool_dropped.jsonl without checking .exists().)

**Fix:** Split dropped into dropped_terms and dropped_duplicates in both sources_table() and pool_table(), matching _tier_stats() and sources_table_both(), and check .exists() before opening the dropped file in sources_table().

**Checked:** real, nothing stored is affected.

Generated in memory: sources_table('T1.primary') prints 539 under 'failed the search terms' (436 failed the terms, 103 are late duplicates), for T3 580 (428 and 152); pool_table prints 1,097 (247 of them dropped only as duplicates). main() writes these two tables only where \label{tab:sources_T1}, a tab:sources_T3 beside another main label, or \label{tab:pool_all} exists, and no .tex file in overleaf/ has one; the manuscript's tab:sources comes from sources_table_both, which splits the row (436 and 103). The parked overleaf/T3.tex still shows 580 in one row, written by sources_table_both before it split the row.

### keep_captions silently reverts updated search windows, run dates, and rule captions to stale text

`scripts/search/paper_tables.py:535` · data-safety · confidence 0.95

```
after = after.replace(new, old, 1)
```

keep_captions(t0, t), called unconditionally at line 901, replaces every regenerated tab:* caption with the old manuscript caption whenever old != new. Because sources_table (lines 221-222) and sources_table_both (lines 293-302) embed the frozen date window and search run dates in their captions, gate_table (lines 566-579) changes its caption between v1 and v2 routing, and generated appendix tables may also embed statistics in captions, re-running paper_tables.py after a new search run updates the table numbers while silently keeping stale dates, windows, or rule descriptions in the captions.

**Fix:** Move dynamic metadata (search window, run dates) into table rows or notes outside the editable caption, or preserve captions only when explicitly marked rather than reverting every changed caption.

**Checked:** real, nothing stored is affected.

The docstring states the rule (captions edited in the manuscript win), but the code cannot tell an edited caption from the one it generated last time: with a later search date simulated in memory, keep_captions put back 'searched 16 to 19 October 2026' in appendix.tex and 'searched 5 to 6 October 2026' in T3.tex, whose caption is the generator's own and unedited. Today the stored captions of tab:sources and tab:sources_T3 carry the same window and dates the generator would write and tab:terms is identical, so nothing is stale; tab:t1_gate, whose caption depends on the rule, is not in the manuscript.

### na_pass counts routed papers as 'passed by the two runs' in gate_check_table

`scripts/search/paper_tables.py:609` · bug · confidence 0.95

```
c["na_pass"] = sum(1 for rid, s in L.items() if s.get("unit") == "not_applicable" and rid in rt and verdict(rid) is True)
```

In gate_check_table(), na_pass is reported as 'passed by the two runs' (line 624), matching the 'Passed by the two runs' row (ps, line 623). While ps restricts to automatic unrouted decisions (rt[r]['route'] == '0', lines 611 and 613), na_pass does not check rt[rid]['route'] == '0'. Because routed papers (route == '1', including papers routed specifically because not_individual == '1') can still carry verdict 'true' or 'true_firms', na_pass overcounts how many unit-not-applicable papers were automatically passed by the two runs.

**Fix:** Add and rt[rid]['route'] == '0' to the condition computing c['na_pass'].

**Checked:** real, nothing stored is affected.

na_pass does lack the route test that the 'Passed by the two runs' row applies. From coder_labels: the pilot has 7 papers with unit not applicable, none with a passing verdict (6 routed, 1 excluded by the two runs); the second set has none. The cell is 0 and 0 now and 0 and 0 with the restriction, and tab:t1_gate_check is not in the manuscript.

### T1 abstract exclusions undercounted for multi-tier records and mismatched with screened total

`scripts/search/paper_tables.py:656` · bug · confidence 0.95

```
"abs_excluded": sum(1 for d in dec if d["record_id"] in pool_ids and d.get("status") == "excluded"),
```

In flow_counts(), decisions.jsonl stores multi-tier abstract decisions where status is 'kept' whenever a record is kept for any tier (as line 654's check on included_tiers and fulltext_tiers shows) and 'excluded' only when excluded from all tiers. Counting abs_excluded (and abs_gate on line 657) only when status == 'excluded' omits every T1-pool record that failed T1 but was kept for T2 or T3, so abs_excluded + kept falls short of screened in the published PRISMA and flow figures. In addition, pool_ids (line 652) reads only T1_pool.jsonl and omits T1_pool_excluded.jsonl even though screened (st['screen']) includes both, while kept (line 654) is not restricted to pool_ids.

**Fix:** Build pool_ids from both T1_pool.jsonl and T1_pool_excluded.jsonl (if present), restrict kept to d['record_id'] in pool_ids, and count abs_excluded as all decided records in pool_ids that are not kept for T1 (rather than requiring cross-tier status == 'excluded').

**Checked:** real, nothing stored is affected.

decisions.jsonl holds T1 decisions only: included_tiers and fulltext_tiers are 'T1' or empty, and the 8,687 records outside the T1 pool carry no_decision. No T1-pool record is kept for another tier only, T1_pool_excluded.jsonl is empty and all 682 kept records are in the pool, so excluded 2,750 + kept 682 = screened 3,432; the lead's formula gives 2,750 as well.

### Unescaped commas in OpenAlex title.search filter cause HTTP 400 and silently drop seeds

`scripts/search/snowball.py:91` · bug · confidence 0.95

```
d = _get({"filter": f"title.search:{s['title'][:200]}", "per-page": 3, "select": "id,doi,display_name,cited_by_count,referenced_works"})
```

In OpenAlex's filter query syntax, commas separate AND-ed filter clauses (as used on line 117) and '|' separates OR values. When a seed without a working DOI has a title containing a comma (very common in economics and management papers, e.g. 'AI, Productivity, and Wages'), OpenAlex splits the filter at the comma, rejects the trailing fragment as an invalid filter with HTTP 400, and line 96 ('except SourceError: pass') silently swallows the failure and marks the seed NOT FOUND so none of its citations are snowballed.

**Fix:** Strip or replace OpenAlex filter delimiters (commas, pipes, and colons) from the title before passing to title.search, or query with OpenAlex's top-level 'search' parameter ({'search': s['title'][:200], ...}) which does not split on commas.

**Checked:** real, nothing stored is affected.

OpenAlex's answer to a comma inside title.search could not be reproduced (no network); the title is sent unescaped and any error is passed over, as the lead says. In data/search/openalex/seeds.json 112 of 115 seeds resolved by DOI (11 of them have a comma in the title and never reached the title route); the three without a DOI have no comma, 2 resolved by title and 1 did not (9a7a19a1d253, excluded on review). No stored seed is affected whichever way OpenAlex answers; the current release has no paper without a DOI and with a comma in its title.

### snowball --write pre-subtracts pool.jsonl, causing prior snowball records to vanish on rebuild

`scripts/search/snowball.py:211` · data-safety · confidence 0.95

```
recs = kept if term_filter else with_ab
```

report() filters cands down to records not already in data/abstracts/pool.jsonl (line 193) before building with_ab and kept, and write() writes only that pre-subtracted set to openalex_snowball[_terms]_<variant>_<date>.json, contradicting the docstring (lines 14-17). After a first --write and build_pool run (as instructed on line 228), those snowball records are now in pool.jsonl; on the next --write cycle, line 193 excludes all of them and writes only the new delta to a newer dated file. When build_pool then rebuilds the pool from latest(source, variant), all records from the earlier snowball run are silently dropped. Likewise, running --write --term-filter then build_pool then --write drops the term-filtered records from the full openalex_snowball file.

**Fix:** In write(), construct recs from all in-window candidates with an abstract (and run refine() over that full set when term_filter is True) rather than from the pool.jsonl-subtracted list new. Keep new_to_pool in report() and counts for diagnostics only, and let build_pool/pool_update handle deduplication.

**Checked:** real, nothing stored is affected.

Replayed report() in memory with requests disabled: a --write --term-filter today would hold 5 records; 27 of the 32 in openalex_snowball_terms_T1.primary_2026-11-24.json would be gone because they are now in pool.jsonl. They are the 27 records update1 added, and this file is their only source. The update path in use (pool_update.py) appends to the pool and keeps them; a full build_pool rebuild from the latest file per source, which write() still prints as the next step, would drop them. The docstring says every candidate with an abstract is written (222 match the T1 terms without the subtraction, 32 with it).

### Subgroup pairing and outcome grouping keys omit d.task, merging distinct tasks with the same measure name

`dashboard/js/calc/who-benefits.js:58` · bug · confidence 0.93

```
const k = `${d.rec.id}|${d.measure}|${d.row.get("arm")}|${d.horizon || ""}`;
```

In multi-task papers where two tasks share a generic measure name (such as 'Time', 'Score', 'Accuracy', or 'Quality') under the same arm and horizon, omitting d.task from k merges both tasks into one paired bucket—averaging across tasks or pairing one task's low-skill row with another task's high-skill row. The same omission occurs in covered and dedup (lines 64 and 83, where a paired comparison on one task suppresses an interaction on another task) and in occupationSplit's outcomes grouping (line 132: `${x.study}|${x.measure}`), which merges distinct tasks into one outcome for multi and sameDirection counts.

**Fix:** Include d.task in the pairing key k (`${d.rec.id}|${d.task}|${d.measure}|${d.row.get("arm")}|${d.horizon || ""}`), in covered/dedup (`${d.rec.id}|${d.task}|${d.measure}`), and in occupationSplit's outcomes key (`${x.d.rec.id}|${x.d.task}|${x.measure}`).

### Importing a multi-tier JSON on a single-tier page strips other tiers' labels and blocks re-import

`scripts/screening/label_ui.py:135` · data-safety · confidence 0.93

```
$('#imp').addEventListener('change',e=>{const f=e.target.files[0];if(!f)return;f.text().then(t=>{const d=JSON.parse(t);let n=0;for(const row of (d.records||[])){const cur=load(row.record_id);if(row.last_changed&&(!cur.last_changed||row.last_changed>cur.last_changed)){const st=blank();for(const c of CRIT)if(row[c.name])st.labels[c.name]=row[c.name];st.t1_n=row.t1_n??'';st.notes=row.notes||'';st.fla
```

Import writes to the batch-agnostic key label:${CODER}:${record_id} for every record in d.records (not just records in RECS), copying only criteria in the current page's CRIT into blank(). If a coder opens a single-tier page (generated with --tier T3, so CRIT holds only T3 criteria) on a new browser or with older local data and imports a full-tier JSON export, all T1 labels are silently dropped while row.last_changed is kept. Opening the full-tier page and re-importing the same JSON then imports 0 records because row.last_changed > cur.last_changed is false, leaving the T1 labels lost.

**Fix:** Restrict import to record_ids present in RECS (e.g., check against a Set of RECS ids), and/or preserve any criteria keys present in cur/row outside CRIT rather than resetting to blank().

**Checked:** real, nothing stored is affected.

Ran the import on a T3-only page with an empty store and a full export: the record is stored without labels under its old last_changed, and the same file imported on the full page then reports 0 newer records. The export file itself is not touched. The batch-1 exports date from 14-15 Oct, before single-tier pages existed (--tier came on 23 Oct, b48d2ff9), and hold every tier's labels; the batch-2 exports hold batch-2 records only.

### score_paper with human-corrected descs silently skips human-added tasks

`scripts/extraction/complexity.py:70` · bug · confidence 0.92

```
for t in m["record"].get("tasks") or []:
```

score_paper accepts descs ({task_id: four texts}) to score human-corrected task descriptions at merge time, but only iterates over the tasks present in the model record m["record"]. Any task added by a human coder that was not extracted by the model is present in descs yet silently skipped, leaving it without complexity scores in labeling/complexity/<rid>.json.

**Fix:** When descs is provided, iterate over descs.items() (or over the union of model task IDs and descs keys) so human-added tasks are scored as well.

**Checked:** real, nothing stored is affected.

Read: the loop runs over the model record's tasks, so a task present only in `descs` would not be scored. No caller passes `descs`: the only call is main()'s score_paper(rid, client, a.runs, a.model), and merge.py imports load_complexity alone. labeling/corrections/ is empty and the eight labeling/complexity/<rid>.json files date from 27 Oct 2026 (the single-pass flow; complexity now comes from pairwise.py and complexity_binary.py).

### Disproportionately stratified set-2 audit is scored with an unweighted Clopper-Pearson bound over all N1 exclusions

`scripts/screening/n_sample.py:392` · methods · confidence 0.92

```
b = (N1 * up(k1, n1) + N2 * up(k2, n2)) / (N1 + N2); b_drop = (N1 * up(k1, n1 - u1) + N2 * up(k2, n2 - u2)) / (N1 + N2)
```

draw_excluded() (lines 258-263) draws set 2 (audit_strict) disproportionately across three bands (50% from 100-200, 25% from 50-99, 25% from <50) while omitting pilot papers, not as a simple random sample of N1 (certain_exclude). Both consolidate() (lines 390-392) and score_set3() (line 450) nevertheless apply unweighted Clopper-Pearson up(k1, n1) to the pooled sample and multiply by N1. Because the <50 and 50-99 bands each get only ~15 draws despite potentially representing a large fraction of N1, unweighted up(k1, n1) fails to guarantee 95% coverage if errors occur in those undersampled bands (e.g., if <50 is 60% of N1 with an 18% error rate, the true error share is 10.8% and P(0 errors in 15) = 5.1% > 5%, yet up(0, 60) reports 4.9%), while errors in the oversampled 100-200 band are over-weighted relative to N1.

**Fix:** Compute the audit_strict bound using each drawing band's actual population count N_b in certain_exclude (e.g., sum(N_b * up(k_b, n_b)) / N1 or a stratified exact/hypergeometric bound), and account for any certain_exclude records excluded from the three bands.

**Checked:** real, a stored result is affected (The reported bound 0.059, 'at most 23 of the 388' (README, manuscript): about 0.079 (31 papers) when the first-rule stratum's valid bound replaces the pooled one in the code's own sum; about 0.14 (56 papers) when the three bands and the extension each get their own bound, summed; unchanged at 0.058 (23 papers) under one joint 95% statement over the four strata, which is not what the code computes. No paper's decision changes.). **Status:** open: the audit's bound is computed as if the 60 were a simple random sample; a joint bound over the four strata gives the reported 23 of 388; the text should name the size bands.

Set 2 is not a simple random sample of the 304 first-rule exclusions: draw_excluded() takes 30 of the 78 papers at 100-200, 15 of 94 at 50-99 and 15 of 122 under 50 (frame 294; 10 pilot papers left out), and the code pools the 60 into one Clopper-Pearson bound (0.049). Recomputed with no wrong exclusion in any band: on its own the first-rule stratum's valid bound is 0.075 (all error in the band under 50: 0.181 x 122 = 22 of 294). The manuscript (02_methodology.tex, line 65) and the README describe the draw as 60 from the strict form of the rule and do not mention the bands.

### arXiv HTTP 200 error feeds are returned as count=1 or yielded as paper hits, and missing totalResults raises RuntimeError instead of SourceError

`scripts/search/sources/arxiv.py:53` · bug · confidence 0.92

```
el = root.find("o:totalResults", NS)
```

On query-syntax errors or pagination past arXiv's 30,000-result limit, the arXiv API responds with HTTP 200, opensearch:totalResults=1, and a single <entry> whose <id> starts with 'http://arxiv.org/api/errors#' and <title> is 'Error'. count() returns 1 instead of failing, and harvest() (lines 64-89) yields the error entry as a paper record with title='Error'. In addition, line 55 raises RuntimeError rather than SourceError when totalResults is missing (and ET.fromstring can raise ParseError), violating Source.count()'s contract in base.py.

**Fix:** In both count() and harvest(), wrap ET.fromstring in a SourceError handler, raise SourceError (imported from .base) when o:totalResults is missing, and inspect entries for an <id> starting with 'http://arxiv.org/api/errors#', raising SourceError with the entry's <summary> text.

**Checked:** real, nothing stored is affected.

On a constructed error feed, count() returns 1 and harvest() yields a record titled 'Error'; a missing totalResults raises RuntimeError (probe.py catches it) and an unparseable body raises ParseError (not caught). Whether arXiv sends error feeds with status 200 could not be checked offline; with status 400 base.fetch raises SourceError before the parsing. Stored: no arXiv count of 1 in data/search/queries/probe_baseline.json (15 to 26,792, no errors, 18 Sept 2026), harvest() has no caller, and none of the 893,201 cached rows of the harvester in use is an error entry.

### Pairwise judgment localStorage key omits cfg.release, contaminating exports across releases

`dashboard/js/compare.js:18` · data-safety · confidence 0.90

```
const key = () => `pairwise:${state.who || "anonymous"}`;
```

Judgments are stored under pairwise:<coder> without including cfg.release (or a dataset hash). When a new release updates data/<release>/pairwise.json, prior judgments remain in localStorage and are exported on line 48 stamped with the new cfg.release. If pair_id values are reused across releases for different task pairs, previous ratings silently appear as answers for the new pairs and partial edits mix old and new dimension answers under the new a/b card IDs.

**Fix:** Include cfg.release in the storage key, e.g. `pairwise:${cfg.release}:${state.who || "anonymous"}`, and optionally filter exported judgments to current pair_ids.

### Unresolved screener exclusions in the labelled sample are counted as non-relevant in the pooled elusion denominator

`screening/abstract/T1/compare.py:210` · bug · confidence 0.90

```
"labelled_excluded_by_screener": sum(1 for r in ids if not kept_m[r]),
```

In initial_table, meets_criteria omits coder-unclear records with no full-text resolution (m["unresolved"]) from meets and therefore from lost (labelled_excluded_relevant). However, labelled_excluded_by_screener (l_n in recall_table, line 277) counts every record in ids excluded by the screener without excluding m["unresolved"]. For any coder-unclear record that the screener excluded and that has not yet been read in full, it is included in the pooled elusion denominator a_n + l_n while being forced to contribute 0 to the numerator a_k + l_k, biasing pooled elusion downward and implied recall upward. Meanwhile, the caption on line 220 claims all len(m["unresolved"]) records were kept by the screener without checking kept_m[r].

**Fix:** Exclude m["unresolved"] from labelled_excluded_by_screener (sum(1 for r in ids if not kept_m[r] and r not in set(m["unresolved"]))), and either verify that no unresolved record was excluded by the screener or report kept and excluded unresolved counts separately in the caption.

**Checked:** real, nothing stored is affected.

The count at line 210 does not leave out m['unresolved']. Recomputed from the folder's files: the 3 unresolved records (0ae57f3a2520, 8161929b9a47, cefd257cec26) are all kept by the screener, so none is among the 159 labelled exclusions, the caption's statement holds and the pooled elusion stays 2/309.

### gold_table treats partially labelled rows as keeps instead of requiring labelled()

`screening/abstract/T1/compare.py:384` · inconsistency · confidence 0.90

```
rows = [r for r in batch1 if r["record_id"] in dec and any(r.get(f"ref_{c}") for c in C)]
```

initial_table (line 185) and followup_table (line 235) require records to satisfy labelled(agg) (at least one false criterion or all four criteria set). By contrast, gold_table (which writes the published t1_summary.tex and appendix_t1_screening.tex) includes any row with any(r.get(f"ref_{c}") for c in C) and any coder assessment with any(r.get(f"{side}_{c}") for c in C) (line 389), then evaluates kept(r, p) as all(... != "false") (line 383). Any incomplete reference or coder row that has at least one non-false entry and blank remaining criteria is silently classified as keep, changing n and biasing agreement, kappa, recall, and specificity relative to initial_table.

**Fix:** Filter gold_table rows with labelled({c: r.get(f"ref_{c}", "") for c in C}) and each coder's assessment with labelled({c: r.get(f"{side}_{c}", "") for c in C}) before computing kept().

**Checked:** real, a stored result is affected (The coder1 row of tables/t1_summary.tex and appendix_t1_screening.tex (the table the manuscript carries): 133 records and recall 0.58 (15/26) as stored; 132 records and 0.56 (14/25) with labelled() required. Agreement stays 0.83 [0.76, 0.89]; the screener's row and the two other coders' rows do not change.). **Status:** fixed 30 Nov 2026.

gold_table() takes a coder's row as soon as one cell is filled and counts a blank as not false. One such row exists: 82f4b0f82296, coder1 with criterion 1 blank and the other three true (category 'late'), counted as a keep that agrees with the gold. All 200 reference rows are complete, so line 384 itself changes nothing.

### Two-sample SE-to-SD conversion applied to single-run (n = 1) AI-arm contrasts

`scripts/analysis/team_vs_solo.py:80` · methods · confidence 0.90

```
return se * math.sqrt(n1 * n2 / (n1 + n2)), f"the SE of a {'difference' if c['effect_type'] == 'mean_difference' else 'coefficient'} and both sizes"
```

Step 1 of Outcome.scale restricts SD pooling to human/team arms with n > 1, but step 2 only sorts AI contrasts after human-only contrasts and checks 'if se and n1 and n2:' (line 79). If an outcome lacks SDs and human-only contrast SEs and falls back to a contrast between a human/team arm (n1) and a single-run fixed AI benchmark (n2 = 1), the contrast SE is a one-sample SE (s / sqrt(n1)). Multiplying by sqrt(n1 * 1 / (n1 + 1)) recovers s / sqrt(n1 + 1) instead of s, underestimating sp by roughly sqrt(n1) and inflating Hedges' g by an order of magnitude (for example ~10x at n1 = 100). Line 79 also accepts negative se if ci_low > ci_high in se_of, which would invert the sign of every g on that outcome.

**Fix:** Require se > 0 and n1 > 1 and n2 > 1 for the two-sample formula; if one arm is a single-run fixed benchmark (n == 1) and the other has n > 1, recover sp = se * math.sqrt(n_other) (and take abs(c['ci_high'] - c['ci_low']) in se_of).

### Contrast sign and ratio orientation between arm_id and vs_arm_id is unspecified

`scripts/extraction/arm_stats.py:68` · methods · confidence 0.90

```
"arm_id": {"type": "string"}, "vs_arm_id": {"type": "string"}, "effect": {"type": "number", "nullable": True}, "effect_type": {"type": "string"},
```

Neither PROMPT (lines 44-46) nor SCHEMA defines the orientation of effect with respect to arm_id and vs_arm_id; PROMPT does not even mention those two field names. It never states whether effect is arm_id - vs_arm_id or vs_arm_id - arm_id (or arm_id / vs_arm_id for ratios), nor how ci_low and ci_high orient relative to that direction. For papers reporting contrasts in prose or regression tables, the model can assign arm_id and vs_arm_id inconsistently with the printed sign of effect, inverting which arm performed better in downstream scripts/analysis/team_vs_solo.py comparisons.

**Fix:** Explicitly define the convention in PROMPT (and schema descriptions): state that arm_id is the focal arm and vs_arm_id is the reference arm, that effect equals arm_id - vs_arm_id for differences/coefficients/standardized differences (and arm_id / vs_arm_id for ratios), and instruct the model to match arm_id/vs_arm_id to the paper's printed sign (or state clearly whether to negate effect and swap/negate CI bounds).

**Checked:** real, nothing stored is affected.

Read: PROMPT never names arm_id or vs_arm_id nor says which way `effect` runs, and scripts/analysis/team_vs_solo.py (l. 96-107) reads it as arm_id minus vs_arm_id. Stored (labeling/ai_alone/stats, 11 papers, 113 contrasts): for the 53 contrasts with both arms' means in the same outcome the sign equals mean(arm_id) - mean(vs_arm_id) in all 53; the other 53 with an effect cannot be tested that way. The contrasts behind the 13 of 19 figure points that use one (Gonzalez-Rostani and Raviv: T1/T4/T5 vs C coefficients; Dong and Yakura: T1 vs C) read as treatment against reference in their quotes.

### Both orderings of the same pair are weighted as independent observations

`scripts/extraction/pairwise.py:258` · methods · confidence 0.90

```
comps.append((v, j if v == i else i, 1.0))
```

Each unordered pair (i, j) is judged twice by the same model in forward (p{k}) and reversed (p{k}r) order, and lines 249-253 append every vote with weight 1.0 (total weight 2.0 per pair). Because repeated queries of the same card pair by the same model are strongly correlated rather than independent Bernoulli trials, counting each order as a full comparison doubles the Fisher information, artificially shrinks Bradley-Terry SEs by up to sqrt(2), and halves the effective ridge penalty relative to the data.

**Fix:** Normalize each pair's votes by 1 / len(votes) (so each order contributes weight 0.5 when both orders are present, and a single order contributes 1.0), giving every judged pair a total weight of 1.0 in both the likelihood and npairs.

**Checked:** no defect.

Both orders entering the fit is the stated design (docstring l. 13-15; full_neon/README: 2,685 pairs, 5,370 judgments feed the model), and the README says what the SEs are ('which pairs were drawn, not whether a person would agree'). The claimed understatement does not show: over 60 refits on resampled pairs (both orders kept together) the SD of a position is 0.43 to 0.56 of the stored SE (K 0.19 vs 0.36). Halving the weights with the ridge halved too leaves every position and rank as it is (SE x 1.41); with the ridge unchanged it is only a stronger shrinkage: 98 of 154 ranks move, by at most 5 (Spearman 0.9994).

### derive_contrast keys reference arms only by arm_id, colliding across tasks

`scripts/extraction/split.py:405` · bug · confidence 0.90

```
ref = {a["arm_id"]: a.get("control_type") for a in es.get("arms") or [] if a.get("is_reference")}
```

estimands_prompt instructs the model to name each task's reference arm "C" (with task_ids listing the tasks it belongs to). In a multi-task paper whose tasks have different reference-arm designs (for example, task T1 is an RCT with arm_id "C", task_ids ["T1"], control_type "no_ai", and task T2 is a before-and-after study with arm_id "C", task_ids ["T2"], control_type "no_ai_prior"), ref silently overwrites earlier tasks' control_type with the last task's. Every estimand in T1 referencing "C" is then checked against T2's control_type and has its contrast_type overwritten (e.g., from ai_vs_no_ai to pre_vs_post), which directly alters which estimates enter published analyses.

**Fix:** Key reference arms by (task_id, arm_id) using each arm's task_ids list (falling back to arm_id only for arms with empty task_ids) and look up (e.get("task_id"), e.get("vs_arm_id")) for each estimand.

### Split extraction cache has no PDF text-change guard or text hash

`scripts/extraction/split.py:1419` · data-safety · confidence 0.90

```
cache = Cache(sdir / f"{rid}.jsonl")
```

Unlike scripts/extraction/extract.py, which calls text_guard(rid, raw, sdir) to set old cached calls aside when a paper's PDF text changes, run() neither calls text_guard nor includes a hash of raw or text in sdir (split_{h}_{model}) or in the pass cache keys (exhibits:1, estimands:1, estimates:1, design:<hash>). If a paper's PDF is replaced (for example, replacing a wrong document, updating a working paper, or adding OCR), re-running split.py silently serves all four passes' stale answers from the old PDF while verifying quotes against the new PDF, storing numbers extracted from the wrong document.

**Fix:** Call extract.text_guard(rid, raw, sdir) before opening Cache in run(), or include a hash of text in the cache filename or pass cache keys.

### collect() and counts() ignore four-pass split records under labeling/split/

`scripts/extraction/taxonomy_update.py:81` · inconsistency · confidence 0.90

```
for p in sorted(MODEL_DIR.glob("*.json")):
```

Both collect() (line 81) and counts() (line 119) scan only flat JSON files in extract.MODEL_DIR via extract.load_model, whereas the four-pass extractor stores records at labeling/split/<rid>/record.json and records.all_records() reads both folders with the split record winning. Any paper extracted only by the split pipeline (or re-extracted there) has its 'other' proposals omitted from taxonomy updates and its category usage omitted from the prompt counts.

**Fix:** Load records via records.all_records() (filtering by want if ids is given) instead of globbing extract.MODEL_DIR and calling extract.load_model.

**Checked:** real, nothing stored is affected.

collect() called in memory returns 6 proposals from 2 of the 8 legacy records; the 122 split records hold 3,069 'other' cells with a proposed term in 98 papers that it never reads, and counts() reads the same folder. No labeling/taxonomy/proposals/ folder exists: the 13 mappings and 5 amendments in force were entered by hand (batches user-2026-11-20 and review-2026-11-25), so no stored proposal batch was built on the partial list.

### PRISMA excluded_by_first_false counts unresolved papers and drops or misattributes reviewer exclusions

`scripts/screening/apply_n_rule.py:81` · methods · confidence 0.90

```
excluded_by = Counter(r["first_false"] for r in final if not r["included_tiers"] and r["first_false"])
```

summary.json supplies counts for the PRISMA flow, but first_false comes solely from the model's d['reasons'] (line 64) and excluded_by filters only on 'not r["included_tiers"] and r["first_false"]'. Consequently: (1) a paper the model included (empty d['reasons']) that a reviewer excluded is silently omitted from excluded_by_first_false, so exclusion reasons do not sum to total exclusions; (2) an unreviewed multi-tier paper that is uncertain on one tier and excluded on another has included_tiers='' and non-empty first_false, so it is double-counted in both unresolved_uncertain and excluded_by_first_false; (3) a multi-tier paper excluded on T2 by the model and on T1 by the reviewer is attributed solely to T2's model reason.

**Fix:** Exclude unresolved records from excluded_by_first_false, and for papers excluded via reviewer override where no matching model exclusion reason applies, record an explicit reviewer-exclusion reason (or reviewer notes) so PRISMA exclusion counts reconcile.

**Checked:** real, nothing stored is affected.

In the constructed run of apply_n_rule.main() a paper the reviewer excluded with no model reason was missing from excluded_by_first_false, and an unreviewed paper uncertain on T1 and excluded on T2 was counted both there and under unresolved_uncertain. apply_n_rule.py belongs to the earlier one-run protocol: its inputs (fulltext_decisions.jsonl, review_queue.csv) and its outputs (final/summary.json, T1_includes_*.csv) exist nowhere in the working tree or in the git history, and the flow figure is built by scripts/search/paper_tables.flow_counts from other files.

### Output reference filename omits --tier, overwriting other tiers in the same batch, and contradicts the docstring

`scripts/screening/batch_reference.py:144` · data-safety · confidence 0.90

```
out_ref = SCREEN / f"labels_reference_batch{a.batch}.csv"        # beside labels_reference.csv: common.load_reference reads both
```

Line 96 filters sample to a single stratum (r['stratum'] == a.tier), yet line 144 writes the result to SCREEN / f'labels_reference_batch{a.batch}.csv' in overwrite mode ('w') without including the tier in the filename. If the same batch number is used for more than one tier/stratum (for example T1 and T3 in batch 2), running batch_reference.py for the second tier silently overwrites and deletes the first tier's reference labels read by common.load_reference(). Furthermore, the docstring (lines 22-23) states it 'Writes labels_reference_<batch>.csv next to the review file', whereas the code writes directly into SCREEN under a different filename.

**Fix:** Include the tier in out_ref (e.g., labels_reference_{a.tier.lower()}_batch{a.batch}.csv, ensuring common.load_reference() discovers it) or merge with existing rows by record_id instead of truncating, and update the docstring to match the actual output path and filename.

**Checked:** real, nothing stored is affected.

The output name carries the batch only and the file is opened with 'w'; the docstring names another file and place. labels_sample.csv has a single stratum in each later batch (batch 2: 100 T3; batch 3: the 27 update records), so no second tier has written over a first. The file itself left the tree on 21 Nov with the T3 tier.

### latest() selects search result files by filesystem mtime rather than run date

`scripts/screening/build_pool.py:161` · data-safety · confidence 0.90

```
return max(files, key=os.path.getmtime) if files else None
```

Selecting the latest search result file per source via os.path.getmtime is non-deterministic across git clone, git checkout, archive extraction, or file copies/touches: an older search result file checked out or touched after a newer one silently replaces the newer search file, causing the entire screening pool to be built from stale search results.

**Fix:** Select the latest file deterministically by parsing the date/timestamp encoded in the filename (or a timestamp field inside the JSON file) rather than os.path.getmtime.

**Checked:** real, nothing stored is affected.

latest() returns the file with the newest modification time. On disk that is the file with the newest date in its name in all 66 source-and-variant groups (41 of them with more than one file), so the sandbox build of an update reads the right files today; a clone or a touched file would change that silently.

### Step 2 cluster merges pick surviving record_id alphabetically instead of prioritizing labelled records

`scripts/screening/build_pool.py:340` · data-safety · confidence 0.90

```
return seen[0], seen[1:], True
```

When a new search result bridges two records that previously had distinct record_ids in prior pool files (e.g. supplying both the DOI of one and the arXiv ID or title of the other), record_id() keeps seen[0] by lexicographical order of hex SHA-1 prefixes rather than consulting identity.prefer_ids() (which Step 5b uses to preserve coder-labelled and calibration IDs). If a human-labelled record_id sorts after an unlabelled one, the labelled ID is demoted to merged_ids and orphaned. Furthermore, manual abstract lookup (line 495), predatory exception lookup (line 540), and prior_abstract lookup (line 556) only check e["record_id"] and ignore e["merged_ids"].

**Fix:** Pass prefer_ids() into record_id() and pick max(seen, key=lambda r: (prefer.get(r, 0), -seen.index(r))) or sort by (-prefer.get(r, 0), r), and also check e["merged_ids"] when looking up manual abstracts, predatory exceptions, and prior_abstract.

**Checked:** real, nothing stored is affected.

record_id() returns the alphabetically first of the earlier ids (called on a constructed cluster holding two). In the stored pool no record carries a merged id from this step: all 247 merged ids are identity.py duplicates listed in pool_dropped.jsonl, and the one labelled id among them (8677343d394c) was folded into another labelled record.

### Records gaining an abstract for the first time are excluded from rescreen.csv

`scripts/screening/build_pool.py:556` · bug · confidence 0.90

```
if prior_abstract.get(e["record_id"]) and e.get("abstract")
```

Line 431 initializes prior_abstract[rid] = e.get("abstract") or "". For a record that existed in the previous pool.jsonl without an abstract (e.g. screened from title alone when --drop-no-abstract was not used), prior_abstract[rid] is "", which is falsy. When a subsequent build supplies an abstract via --backfill or manual_abstracts.csv, prior_abstract.get(e["record_id"]) evaluates to False, so the record is omitted from rescreen.csv and never re-screened with its newly obtained abstract.

**Fix:** Check e["record_id"] in prior_abstract and e.get("abstract") and (not prior_abstract[e["record_id"]] or jaccard(tokens(prior_abstract[e["record_id"]]), tokens(e["abstract"])) < RESCREEN_BELOW).

**Checked:** real, nothing stored is affected.

An empty earlier abstract is falsy at line 556, so a record that gains its first abstract is not listed. The pool is built with --drop-no-abstract (pool_update's default): none of the 12,119 pool records lacks an abstract, and a record without one is not in pool.jsonl, so it enters as new when it gets one. The input-token counts of the stored runs show none of the 192 backfilled T1 records (161 Crossref, 31 by hand) screened from its title alone.

### Navigating while #t1n or #notes is focused keeps the old record's text and can save it to the wrong record

`scripts/screening/label_mobile.py:331` · bug · confidence 0.90

```
if (t1n && document.activeElement !== t1n) t1n.value = (l.t1_n === null || l.t1_n === undefined) ? "" : l.t1_n;
```

go(i) (line 339) updates idx and calls render(true) without blurring the active field. On mobile devices, touch swiping on #rec (lines 353-357) or tapping a button on iOS Safari does not blur a focused input/textarea. If a coder types a T1 sample size into #t1n on record A and swipes to record B, #t1n's change event (line 347) has not fired yet, so record A's t1_n is lost; render() skips updating t1n.value because document.activeElement === t1n; and when #t1n later blurs, line 347 writes record A's sample size onto RECS[idx].id (record B). Likewise, swiping while #notes is focused leaves record A's note visible on record B (line 332), and any subsequent typing overwrites record B's note with record A's text.

**Fix:** In go(i), blur document.activeElement if it is #t1n or #notes before mutating idx, so any pending change event fires against the old record and render(true) repopulates both fields for the new record.

**Checked:** real, nothing stored is affected.

Same defect as lead 133 (same line), by reading: go() does not blur, render() skips a focused field, and the size commits to the record shown when the field loses focus. Size field on T1 pages only; mobile pages were built for T3 batch 2 only, whose exports have t1_n empty in all 267 rows and no repeated note.

### Promise.all disables cloud saving if optional user or downloads capability rejects, while hiding JSON export

`scripts/screening/label_mobile.py:399` · data-safety · confidence 0.90

```
try { [db, user, downloads] = await Promise.all([c.use("db"), c.use("user"), c.use("downloads")]) } catch (e) { db = null }
```

Although user (line 401) and downloads (lines 268, 382) are treated as optional, bundling all three into Promise.all means a rejection from c.use("user") or c.use("downloads") enters the catch block, sets db = null, and forces mode = "device" (line 400) even when db succeeded. Worse, in that fallback state inside a Claude artifact (where window.claude.use is a function and downloads is null), line 266 instructs the coder to 'Save them as JSON before clearing the browser' while lines 268-269 set canExport = false and hide the #export button, leaving labels trapped in localStorage.

**Fix:** Resolve each capability independently, e.g., [db, user, downloads] = await Promise.all(["db", "user", "downloads"].map(k => c.use(k).catch(() => null))), so optional capabilities cannot disable db; when mode === "device" and !canExport, provide a copy-JSON fallback instead of instructing the coder to use a hidden button.

**Checked:** real, nothing stored is affected.

By reading: the three capabilities are awaited in one Promise.all, so a rejection of any one leaves db null and the page in device mode; inside an artifact without the downloads capability the export button is hidden while the note says to save as JSON. Whether use() rejects or resolves to null for a missing capability is the host's behaviour and was not tested here. The three coders of T3 batch 2 all delivered JSON exports (67 of 67, 67 of 67, 65 of 66 records complete).

### Promise.all over db, user, and downloads disables cloud saving or hides JSON export if any single capability rejects

`scripts/screening/label_mobile.py:399` · data-safety · confidence 0.90

```
try { [db, user, downloads] = await Promise.all([c.use("db"), c.use("user"), c.use("downloads")]) } catch (e) { db = null }
```

Wrapping all three optional capabilities in a single Promise.all means a rejection from any one aborts destructuring and forces db = null and downloads = null. If c.use("downloads") or c.use("user") rejects (for example on a mobile host without downloads, a case lines 268, 384, and 401 treat as optional), account storage is silently disabled and mode falls back to "device". Conversely, if c.use("db") rejects (such as a viewer without store write access, explicitly covered by the docstring on lines 10-12), downloads is also never assigned; because window.claude.use exists and downloads is null, status() sets canExport = false and hides #export while telling the coder to "Save them as JSON", leaving their labels trapped in browser storage with no export path.

**Fix:** Resolve each capability independently so one rejection does not discard the others, e.g. [db, user, downloads] = await Promise.all(["db", "user", "downloads"].map(k => Promise.resolve().then(() => c.use(k)).catch(() => null))); and ensure status() does not instruct the user to save JSON when #export is hidden.

**Checked:** real, nothing stored is affected.

Same line and defect as lead 169, by reading: one rejection in the Promise.all leaves all three unassigned, db included, and with window.claude.use present and no downloads the export button is hidden. Not run against a real host. The T3 batch-2 exports are complete (67 of 67, 67 of 67, 65 of 66).

### Pairwise Cohen's kappa mixes rater order when coder_a and coder_b are swapped

`scripts/search/paper_tables.py:394` · methods · confidence 0.90

```
vs = [verdicts(rid, t) for rid in ids for t in row_tiers(sample[rid])]
```

In agreement_table(), the by-coder-pair rows group records by sorted canonical pair (lines 392-393), but verdicts(rid, t) (line 378) always returns (k(a['coder_a']), k(a['coder_b'])) in assignment order rather than (k(pair[0]), k(pair[1])). Whenever a pair appears in both (c1, c2) and (c2, c1) orders across labels_assignment.csv, kappa([v[0] ...], [v[1] ...]) pools the two coders' marginals across rater slots, which inflates chance agreement p_e whenever the two coders' keep rates differ and biases Cohen's kappa downward. Also, if a pair in asg has no completed records in both for the requested tier, len(vs) is 0 and line 395 raises ZeroDivisionError.

**Fix:** Evaluate each pair's verdicts in canonical order (k(pair[0]), k(pair[1])) instead of assignment order, and skip pairs with no verdicts.

**Checked:** real, a stored result is affected (2 of the 3 pair kappa cells of tab:agreement_T3 in overleaf/T3.tex: coder1 and coder2 0.46 -> 0.45, coder2 and coder3 0.16 -> 0.18. T3.tex is parked (main.tex does not input it), the T1 manuscript has no tab:agreement (its pair values would move 0.37 -> 0.38 and 0.42 -> 0.44), and the table can no longer be regenerated: labels_long.csv was removed on 21 Nov 2026, so main() skips it.). **Status:** not fixed: a parked table (T3.tex).

Recomputed from labels_long.csv as it stood before its removal (git show c63f0eba^, read into the scratch directory): the code reproduces the three pair rows of tab:agreement_T3 in overleaf/T3.tex (kappa 0.46, 0.54, 0.16). Every pair occurs in both orders about half the time (coder1 and coder2: 15 and 17 records), and with each coder kept in one column kappa is 0.45, 0.54, 0.18. No pair is without verdicts, so the division by zero does not occur.

### Calibration papers left open below 0.05 are either silently excluded or double-counted

`scripts/search/paper_tables.py:684` · inconsistency · confidence 0.90

```
c["below_gold_open"] = sum(1 for rid in low if gv.get(rid) == "open"); c["below_audit"] = sum(1 for rid in low if rid not in gv)
```

flow_table() (line 814) states that below_gold_open ('calibration paper left open (passes on)') passes on, yet flow_counts() never adds below_gold_open to included_ids and prisma_figure() (line 749) counts judge = c['below'] - (c['passed_on'] or 0) as excluded by the judge. If an open calibration paper below 0.05 is not in audit/labels_reference.csv with passed_on == 'yes', it is silently dropped from included_ids and counted as excluded in the PRISMA figure; conversely, if it is in audit/labels_reference.csv with passed_on == 'yes', flow_figure (line 731) and flow_table (line 814) double-count it in both below_gold_open and passed_on while excluding it from below_audit. In addition, any calibration paper in low with verdict_v2 == 'include' is dropped from all three sub-counts.

**Fix:** Track open calibration papers below 0.05 consistently across flow_counts(), prisma_figure(), flow_figure(), and flow_table(): include them in the passed-on set without double-counting them in both below_gold_open and audit passed_on, and account for any other calibration verdicts in low.

**Checked:** real, a stored result is affected (1 paper (a796d7ebc3ec), excluded with no person confirming it, against the stated rule. In Figure 1 (overleaf/02_methodology.tex) and dashboard/data/screening.json '59 by the judge' would be 58, and either the reports rise by one (117 -> 118 in the stored figure, 114 -> 115 from today's files) or, if a full read excludes it (likely: a modelling paper that cites others' trials), the 'full reading' line rises by one.). **Status:** open: one calibration paper (a796d7ebc3ec) left open below the cut is counted as excluded by the judge; a person should read it.

One calibration paper is below the cut with the gold verdict 'open': a796d7ebc3ec ('Economic impact and productivity modeling of AI agents', judge 0.0). screening/README.md (the audit section) and flow_table's own row say it passes on, but flow_counts leaves it out of included_ids (it is neither at 0.05 or above nor in audit/labels_reference.csv), prisma_figure counts it among the 59 'by the judge' (62 less the 3 passed on), scripts/dashboard/screening_flow.py does the same, and it has no extraction record. The double count does not occur and no calibration include is below the cut.

### Routed sample-size exclusions not subtracted from audit-passed papers and audit/routed sets not partitioned

`scripts/search/paper_tables.py:702` · bug · confidence 0.90

```
inc = (kept - set(out)) | (passed - set(out))
```

In flow_counts(), settled_out (routed papers excluded on sample size by a reader, line 691) is subtracted from kept (line 701) but not from passed (judge exclusions passed on by the audit, line 697), and c['routed_settled'] counts all of settled_out without restricting to papers above the 0.05 cut. If a routed paper below 0.05 is both passed on by the audit and excluded in settled_out, it remains in included_ids while also being counted as excluded in routed_settled. If a paper in settled_out stayed below 0.05, prisma_figure double-counts it in judge and routed_settled (failing the line 752 assertion) and flow_figure/flow_table misreport it as a subset of kept2_routed. Likewise, c['audit_excluded']['kept'] (line 700) uses set(out) - passed without intersecting with kept, double-counting any excluded audit row already in settled_out or below 0.05.

**Fix:** Subtract settled_out from passed as well, compute c['routed_settled'] strictly over papers removed at that step (i.e. settled_out & (above_cut | passed)), and restrict audit_excluded['kept'] to kept & set(out) and audit_excluded['passed on'] to (passed - (settled_out or set())) & set(out).

**Checked:** real, nothing stored is affected.

From the stored files: all 33 reader exclusions are routed papers at or above the cut; none is below it, none is among the 3 papers the audit passed on and none among the 5 full-read exclusions, which are 4 kept papers and 1 passed-on paper. With the lead's corrections the included set stays at 114 and every count of Figure 1 the same (388 + 59 + 33 + 5 + 114 = 599). A reader exclusion below the cut would trip the assertion at line 752; only a paper passed on by the audit and then excluded by the reader would pass silently.

### OpenAlex work['ids'] has no 'arxiv' key, leaving arxiv_id always None

`scripts/search/sources/openalex.py:74` · bug · confidence 0.90

```
arxiv_id=(ids.get("arxiv") or None),
```

OpenAlex's Work.ids object only contains openalex, doi, mag, pmid, and pmcid; it does not include an 'arxiv' key. Every OpenAlex hit therefore gets arxiv_id=None. Because OpenAlex stores arXiv preprints via DataCite DOIs (https://doi.org/10.48550/arxiv.<id>) and locations[*].landing_page_url (https://arxiv.org/abs/<id>), while arxiv.py drops DOIs, the same preprint harvested from both OpenAlex and arXiv shares neither doi nor arxiv_id, impairing cross-source deduplication.

**Fix:** Derive arxiv_id from w.get("doi") when it starts with or contains '10.48550/arxiv.' (stripping that prefix), falling back to any landing_page_url in w.get("locations") containing 'arxiv.org/abs/', and pass that value into hit(..., arxiv_id=...) for normalization by _norm_arxiv().

**Checked:** no defect.

The premise fails against the OpenAlex answers stored here: snowball._work reads the same ids.get('arxiv') (snowball.py line 61), and of the 9,111 works cached on 24 Nov 2026 1,542 carry an arXiv id, among them all 797 with a 10.48550/arxiv DOI (the id agrees with the DOI in each) and journal versions such as 2303.10130 with a Science DOI. OpenAlex.harvest() also has no caller, and no arXiv paper is held as two records in pool.jsonl or T1_pool.jsonl.

### aggregate() and unanimous_cells drop blank LLM runs, allowing incomplete runs to exclude records and count as unanimous

`screening/abstract/T1/compare.py:94` · bug · confidence 0.85

```
vals = [v for v in values if v]
```

The docstring (lines 10-11) and main_table caption (line 371) state that a criterion is true or false only if all runs say so and a record is excluded only when a criterion is false in every run. Because aggregate() strips empty strings before checking all(v == "false" for v in vals), a record where one or more of the 5 runs failed or left a cell blank while the remaining run(s) said false is aggregated as false and excluded (even from a single non-blank run). Similarly, line 130 computes unanimous = {c: len({r[c] for r in rs if r[c]}) == 1 for c in C}, counting a criterion with blank runs as answered identically in all five runs.

**Fix:** Convert values to a list without dropping blanks; return "" only if not any(vals), return "true" or "false" only if every run in vals equals "true" or "false" (so missing runs yield "unclear" and retain the record for full text), and define unanimous as len({r[c] for r in rs}) == 1 and bool(rs[0][c]).

**Checked:** real, nothing stored is affected.

aggregate() drops blanks before testing unanimity, here and in common.aggregate (called: one answered 'false' of five runs excludes). llm_labels.csv holds 3,419 records with five runs each and no blank criterion cell (0 of 68,380), and both run stores have five answered runs for every record.

### quote_sites skips populated fields with empty or missing quotes, bypassing quote and number checks

`scripts/extraction/checks.py:85` · bug · confidence 0.85

```
if wrapped(v) and v["ev"] == "value" and not v["qg"] and isinstance(cell, dict) and cell.get("quote"):
```

Both line 85 (cell.get("quote")) and line 90 (r.get(qk)) omit entries whose quote is None or empty string, even when the backed field(s) hold non-None values (e.g., sample_size={"value": 500, "quote": "", "page": None} or a result row with effect_value=15.0 and effect_quote=""). Consequently, verify_quotes never sees them (making its st == "empty" handling on line 105 largely unreachable) and numbers_in_quotes never checks their numbers, allowing ungrounded values to pass without any issue.

**Fix:** Include wrapped ev=='value' cells when cell.get('quote') or cell.get('value') is not None (excluding items-evidenced cells if split records use 'items' on such fields), and include result quote groups when r.get(qk) or r.get(qk + '_cells') or any(val is not None for _, val in backed).

**Checked:** real, nothing stored is affected.

For a constructed record with sample_size = {value: 500, quote: ''} and a row with effect_value 15.0 and an empty effect_quote, quote_sites() is empty and no issue of any kind is raised. In the 122 stored records no result row has a number and an empty quote; 148 wrapped cells have a value and no quote: 117 are 'none' or 'not_stated', 1 is sample_size -1, 11 are countries = ['online, unspecified'] (2 papers), and 19 took their value from another run in stability.py after the checks had run (set_cell keeps the primary's empty quote).

### Category mean_g double-counts subgroup rows and weights papers by row count

`scripts/extraction/dashboard.py:98` · methods · confidence 0.85

```
data["by_category"][field] = [{"value": k, "papers": len({x[0] for x in v}), "rows": len(v), "mean_g": sum(x[1] for x in v) / len(v)}
```

mean_g is computed as an unweighted average across all rows in main_rows. Line 144 shows that main_rows can contain non-full-sample subgroup rows alongside full-sample rows, so papers reporting subgroup breakdowns with is_main=1 have their participants counted multiple times in mean_g. In addition, averaging equally over rows rather than aggregating within paper first (or inverse-variance / cluster-robust pooling) weights a paper with ten main rows ten times more heavily than a paper with one main row, biasing every category mean shown on the dashboard.

**Fix:** Filter main_rows to full-sample estimates (e.g. subgroup in ("", "full sample")) before computing by_category, and aggregate g within each record_id before averaging across papers (or use pooled study-level estimates).

**Checked:** real, nothing stored is affected.

Read: mean_g is the plain mean over main rows, subgroup rows marked is_main included; the page says so in part ('Mean g by category (main AI-vs-no-AI rows ...)', with papers and rows printed beside each mean). The stored labeling/dashboard.html (26 Oct 2026, 5 papers, 14 main rows with g) holds no subgroup row among them; its row means differ from full-sample paper-level means only through row counts (performance 0.366 vs 0.361, output quality 0.253 vs 0.386 with 5/3/1 rows per paper). Rebuilt on today's dataset it would matter more (performance +0.57 vs +0.73; 5 of 29 rows are subgroups).

### unit_of produces a 3-tuple while pull.units_verified produces 2-tuples, making unit_verified always 0

`scripts/extraction/merge.py:385` · inconsistency · confidence 0.85

```
unit_of = lambda t, r: (str(t.get("task_id")), str(C.value_of(r.get("outcome")) or r.get("measure") or ""), " ".join(str(C.value_of(r.get("subgroup")) or "full sample").split()).lower())
```

Per the signature of scripts/extraction/pull.py:units_verified (and sampling_frame.py), verified units are keyed at the (task, outcome) 2-tuple level across all subgroups and horizons. merge.py constructs unit_of(t, r) as a 3-tuple (task_id, outcome_or_measure, subgroup) and tests `unit_of(t, r) in units_verified` on lines 429 and 451; a 3-tuple can never match a 2-tuple, so unit_verified is always 0 in results.csv and cells.csv. (Similarly, load_frame() line 79 indexes r['subgroup'], which will raise KeyError if sampling_frame.csv no longer has a subgroup column.)

**Fix:** Align unit_of(t, r) with pull.py:units_verified by returning the 2-tuple (str(t.get('task_id')), str(C.value_of(r.get('outcome')) or r.get('measure') or '')) (or matching on unit_of(t, r)[:2] for units_verified membership), and verify against pull.py's body.

**Checked:** real, nothing stored is affected.

unit_of() gives (task, outcome, subgroup) and pull.units_verified() pairs (task, outcome): ('T1', 'O1', 'full sample') in {('T1', 'O1')} is False, so unit_verified can never be 1. No correction file exists, so 0 is also the right value today for all 2,637 rows of results.csv and 95,054 of cells.csv. The stored sampling_frame.csv has no task_id column, so load_frame() skips every row and never reaches r['subgroup'].

### main() drops routed stratum R into random stratum U, violating PPI assumptions

`scripts/extraction/ppi.py:531` · inconsistency · confidence 0.85

```
d = frame.setdefault(r["record_id"], {"stratum": "U"})
            if r.get("stratum") == "T":
                d["stratum"] = "T"
```

The module docstring (line 18) and estimate() docstring (line 160) specify three strata (T, R, U) so that routed papers R (reviewed because of model flags/uncertainty) are kept out of the random validation stratum U; the selftest (lines 405-415) explicitly demonstrates that mixing routed papers into U breaks PPI coverage. However, main() only recognizes stratum 'T' and defaults everything else — including any 'R' rows or routed papers reviewed outside the random draw — into 'U'. (Inspecting scripts/extraction/sampling_frame.py and scripts/extraction/route.py would confirm how routed papers are marked in sampling_frame.csv.)

**Fix:** Preserve stratum 'R' (e.g. if r.get('stratum') in ('T', 'R'): d['stratum'] = r['stratum']) and ensure papers routed by route.py are assigned to stratum 'R' rather than 'U'.

**Checked:** real, nothing stored is affected.

main() (lines 528-533) gives a paper stratum T or else U: the rule replayed on frame rows T, R, U returns T, U, U. sampling_frame.draw writes only T and U (lines 92, 105), so nothing can mark a routed paper as R although the docstrings of the module and of estimate() provide for it; a routed paper reviewed in full would enter U as if drawn at random. The stored frame has no unit row and labeling/ppi_estimates.json (2 Nov) was computed with 0 labelled papers: all 73 estimates are the model-only value with badge ai_only, so this code path never ran on stored data; PPI was dropped on 18 Nov and nothing imports ppi.py.

### Reviewer tier re-routing outside d['tiers'] silently excludes the paper from all tiers

`scripts/screening/apply_n_rule.py:56` · bug · confidence 0.85

```
verdicts = {t: ("include" if inc and t in tiers else "exclude") for t in d["tiers"]}
```

verdicts is constructed only over d['tiers'] (the tiers that retrieved the record). If a reviewer approves a paper (reviewer_include='yes') and assigns it to a different tier in reviewer_tier (e.g., retrieved under ['T2'], re-routed to reviewer_tier='T1'), 'T2' is marked 'exclude' because it is not in tiers, and 'T1' is never added to verdicts, so the paper ends up with included_tiers='' and is silently dropped from every inclusion list.

**Fix:** Build verdicts over the union of d['tiers'] and tiers (preserving TIERS order), e.g., for t in TIERS if t in d['tiers'] or (inc and t in tiers), so reviewer-assigned tiers are included.

**Checked:** real, nothing stored is affected.

In the constructed run of apply_n_rule.main() a paper retrieved under T2 that the reviewer included under T1 ended with no included tier. apply_n_rule.py belongs to the earlier one-run protocol: its inputs (fulltext_decisions.jsonl, review_queue.csv) and its outputs (final/summary.json, T1_includes_*.csv) exist nowhere in the working tree or in the git history, and the flow figure is built by scripts/search/paper_tables.flow_counts from other files.

### Sentinel t1_n = -1 ('not stated') is misclassified as 'no: n under the threshold'

`scripts/screening/calibration_gold.py:126` · bug · confidence 0.85

```
g["t1_n"] = int(n) if str(n).lstrip("-").isdigit() else ""
```

Line 126 explicitly uses .lstrip("-") so negative integers are kept as integers in g["t1_n"]. Across the screening pipeline (see common.parse_n and common.abstract_n_gate), -1 is the sentinel for sample size not stated. When an included paper has t1_n = -1 (or "-1"), g["t1_n"] becomes -1, which fails g["t1_n"] >= THRESHOLD (100) and fails g["t1_n"] == "", so line 128 classifies the paper as "no: n under the threshold" instead of "n unknown". Inspecting the full-text Metalens/adjudication files would confirm whether -1 appears in full-text t1_n values, though .lstrip("-") indicates negative sentinels are expected.

**Fix:** Treat negative t1_n values (in particular -1) as unknown: parse the integer and set g["t1_n"] = val if val >= 0 else "" (or check g["t1_n"] == "" or g["t1_n"] < 0 for "n unknown" on line 128).

**Checked:** real, nothing stored is affected.

Line 126 keeps a negative number and line 128 then reads it as under the threshold. No -1 reaches it in the stored data: calibration_adjudication.as_int turns '-1' into None upstream, the adjudication export's t1_n values are None or positive, the ledger's two are 204 and 181, and gold v1 has no negative t1_n (its 5 includes without a number are 'n unknown'). The script belongs to the first full-text calibration round, whose working files (the coders' Metalens exports, calibration_labels.csv, calibration_decisions.csv, calibration_T1.csv) were removed from the repository on 21 Nov 2026 (commit ea0eb2d1); it cannot run today, and its result survives only as gold v1 inside calibration/labels_reference.csv.

### Leaving c2 blank after marking c1=false retains stale v1 t1_work_outcome as author-verified v2 gold

`scripts/screening/gold_v2.py:321` · methods · confidence 0.85

```
if rid in key and any(s.get(k) for k in ("c1", "c2", "c4")):      # a coder who finds criterion 1 false may leave the rest blank
```

Line 321 explicitly allows a coder who finds criterion 1 (c1) false to leave c2 blank, but line 323 skips any blank field (if not s.get(k): continue) while line 329 sets v2_source to authors:<name>. For a gold v1 paper with t1_work_outcome="true" whose c1 becomes "false" under t1v3 (e.g., AI not used during the measured task), leaving c2 blank leaves the stale v1 t1_work_outcome="true" in labels_reference.csv stamped as author-verified under v2, biasing per-criterion evaluation on criterion 2 (checking pass2_eval.py would confirm whether per-criterion c2 scoring excludes rows where c1 is false).

**Fix:** When s.get("c1") == "false" and not s.get("c2"), clear r["t1_work_outcome"] = "" (consistent with common.apply_stop_rule) instead of preserving the stale v1 value, or require coders to fill c2.

**Checked:** real, a stored result is affected (1 gold cell in calibration/labels_reference.csv (d2a572062d17, t1_work_outcome: 'true', not assessed under t1v3). Its verdict stays exclude (criteria 1 and 4 are false; the paper is not a gate survivor), the cut is untouched, and pass2_eval's criterion-2 agreement goes from 120/131 to 119/130, 92% both ways (118/129 = 91% only if b735897a5d58's cell were blanked too).). **Status:** open: one gold cell (d2a572062d17); no reported figure changes.

build() skips a blank cell and still stamps the row authors:<round>. In the four label files one paper has criterion 1 false with criterion 2 left blank where the old cell came from gold v1: d2a572062d17 (round 2: c1 false, c2 blank, c4 false; t1_work_outcome 'true' carried over, v2_source authors:review_round2). The three round-3 papers (c1 false only) keep a c2 that coders set under t1v3 in rounds 1 and 2, so those cells are not stale; b735897a5d58 (c1 unclear, c2 and c4 blank) keeps both v1 cells and is open.

### Leaving criterion 2 blank after marking criterion 1 false retains stale gold-v1 true cells

`scripts/screening/gold_v2.py:321` · bug · confidence 0.85

```
if rid in key and any(s.get(k) for k in ("c1", "c2", "c4")):      # a coder who finds criterion 1 false may leave the rest blank
```

When a coder follows the comment on line 321 and marks c1='false' while leaving c2 (or c4) blank, lines 323-324 ('if not s.get(k): continue') leave the old gold-v1 value (e.g. t1_work_outcome='true') intact while stamping v2_source as 'authors:<name>'. Because t1v3 narrowed criterion 2 to work outputs measured while AI is in use, a paper failing criterion 1 on in-use AI has an unverified or invalid v1 t1_work_outcome='true' preserved in labels_reference.csv. Checking pass2_eval.py and the exported label JSONs (not in this bundle) would settle whether per-criterion criterion-2 scores are affected.

**Fix:** When c1 is set to 'false' and another shown criterion (c2, or c4 on a with_c4 round) is left blank, clear that unassessed cell to '' (matching common.apply_stop_rule) instead of keeping gold v1's value, or require coders to answer all shown criteria.

**Checked:** real, a stored result is affected (1 gold cell in calibration/labels_reference.csv (d2a572062d17, t1_work_outcome: 'true', not assessed under t1v3). Its verdict stays exclude (criteria 1 and 4 are false; the paper is not a gate survivor), the cut is untouched, and pass2_eval's criterion-2 agreement goes from 120/131 to 119/130, 92% both ways (118/129 = 91% only if b735897a5d58's cell were blanked too).). **Status:** open: the same cell as 182.

Duplicate of lead 182. build() skips a blank cell and still stamps the row authors:<round>. In the four label files one paper has criterion 1 false with criterion 2 left blank where the old cell came from gold v1: d2a572062d17 (round 2: c1 false, c2 blank, c4 false; t1_work_outcome 'true' carried over, v2_source authors:review_round2). The three round-3 papers (c1 false only) keep a c2 that coders set under t1v3 in rounds 1 and 2, so those cells are not stale; b735897a5d58 (c1 unclear, c2 and c4 blank) keeps both v1 cells and is open.

### Imports svgIn, widthOf, and esc are absent from shared.js signatures

`dashboard/js/charts/timeline-bars.js:2` · inconsistency · confidence 0.45

```
import { svgIn, widthOf, esc, SLOTS, OTHER } from "./shared.js";
```

This module imports svgIn, widthOf, and esc from ./shared.js, but none of those three identifiers appear in the exported signatures of dashboard/js/charts/shared.js (which lists SLOTS, OTHER, and the formatting/DOM/description helpers). If shared.js does not export or re-export them (for example via an export { ... } block omitted by the signature list), loading timeline-bars.js fails immediately with an ES module SyntaxError and breaks the home-page chart. Inspecting dashboard/js/charts/shared.js for exports or re-exports of svgIn, widthOf, and esc would settle this.

**Fix:** Check dashboard/js/charts/shared.js; if svgIn, widthOf, and esc were moved or removed, import them from the module that defines them or restore their exports in shared.js.

### Validation sampling population may include duplicate and excluded-on-review records

`scripts/extraction/sampling_frame.py:53` · methods · confidence 0.45

```
for rid, m in all_records().items():
```

`same_study.py` states that duplicate reports (`SAME_STUDY`) and papers excluded on review (`EXCLUDED_ON_REVIEW`) stay in `labeling/split/` and must be left out of the validation draws, and `route.py` explicitly excludes `same_study.OUT_OF_ANALYSIS`. `sampling_frame.py` never imports `same_study` or filters `OUT_OF_ANALYSIS`, and `records.all_records`'s signature mentions only filtering by `status`. If `all_records()` does not already drop `OUT_OF_ANALYSIS`, duplicate studies (such as four records of Brynjolfsson et al.) and excluded papers enter the sampling frame, distorting stratum sizes `N_s`, inclusion probabilities `pi`, and downstream PPI estimates. Reading `scripts/extraction/records.py` (`all_records`) would settle whether `OUT_OF_ANALYSIS` is already excluded there.

**Fix:** If `all_records()` does not exclude `same_study.OUT_OF_ANALYSIS`, skip `rid in OUT_OF_ANALYSIS` inside `population()` (and sort `units` by `ukey(u)` inside each stratum in `draw()` so the seeded shuffle does not depend on `all_records()` iteration order).

**Checked:** real, nothing stored is affected.

records.all_records() filters on status only. population() called in memory returns 1,622 units in 123 papers, 147 of them from the 11 papers of same_study.OUT_OF_ANALYSIS (7 other reports of a study, 4 excluded on review; cdac0b88059a is also in the test set). No draw was made from it: the stored labeling/sampling_frame.csv (23 Oct) holds 4 paper-level dry-run rows and no unit row, and round 1 was drawn by validation_draw.py, which leaves OUT_OF_ANALYSIS out (line 32). The unit frame was dropped with PPI on 18 Nov; only collect_labels.py imports the module, for the FRAME path.

### tailRank imported from charts/shared.js is absent from the module's exported signature list

`dashboard/js/papers-page.js:4` · inconsistency · confidence 0.30

```
import { tailRank } from "./charts/shared.js";
```

papers-page.js imports tailRank from ./charts/shared.js, but tailRank does not appear in the provided export signatures of dashboard/js/charts/shared.js. If tailRank is not exported there, papers.html fails to load with a SyntaxError. Inspecting dashboard/js/charts/shared.js would settle whether tailRank is truly absent or was omitted by the signature summary.

**Fix:** Verify dashboard/js/charts/shared.js and export tailRank if missing, or update the import path.

### pctText imported from charts/shared.js is absent from the module's exported signature list

`dashboard/js/study.js:5` · inconsistency · confidence 0.30

```
import { pctText, gText, describeEstimate, armLabel } from "./charts/shared.js";
```

study.js imports pctText from ./charts/shared.js, but pctText does not appear in the provided export signatures of dashboard/js/charts/shared.js. If pctText is not exported there, ES module resolution throws a SyntaxError and breaks both papers.html and every study page. Inspecting dashboard/js/charts/shared.js would settle whether pctText is genuinely missing or was omitted by the signature summary (for example via a multi-identifier export const line or a re-export block).

**Fix:** Verify dashboard/js/charts/shared.js and ensure pctText is exported if missing, or import the replacement formatter.

## Medium (418)

### Empty more-complex half throws an uncaught TypeError in g and pct modes

`dashboard/js/charts/complexity.js:179` · bug · confidence 1.00

```
text = `<b>${units.length}</b> of the ${tasks.length} tasks have a headline estimate of ${outName.toLowerCase()} as a standardised difference from a randomised or quasi-experiment at the individual level${gLeft.length ? ` (${gLeft.length} such estimates from other designs or from teams are left out)` : ""}. The median is g = ${gt(d3.median(units, (u) => u.y))}; the more complex half by ${cName} ha
```

Line 174 defines hi = units.filter((u) => xv(u) > med) and lo = units.filter((u) => xv(u) <= med). Unlike the direction branch (line 186, which guards empty arrays with us.length ? ... : "—"), both the Hedges' g branch (line 179) and the percent branch (line 183) pass d3.median(hi, (u) => u.y) directly to gt() or pctTxt(), which call .toFixed(). When units.length === 1 (plausible for Time saved in Hedges' g, which line 192 notes has few estimates) or when at least half of units tie at the maximum value of xv, hi is empty, d3.median returns undefined, and .toFixed() throws a TypeError. Because button clicks call redraw() outside drawComplexity's try/catch, the error is uncaught and prevents findings and about from rendering. Similarly, when units.length < 2 or either series is constant, spearman() can yield NaN (printed verbatim) or null (throwing on rho.toFixed(2)).

**Fix:** Guard d3.median(hi, ...) and d3.median(lo, ...) against undefined (rendering "—" when a half is empty, matching line 186) and check Number.isFinite(rho) before calling rho.toFixed(2) in both the g and pct branches.

### body.innerHTML += detaches click listeners on Outcome and Count buttons when rows is empty

`dashboard/js/charts/direction.js:155` · bug · confidence 1.00

```
if (!rows.length) { body.innerHTML += `<p class="muted small">No estimates of this kind under the current filter.</p>`; return; }
```

Lines 142-153 append the Outcome and Count control rows to body and attach click event listeners to their buttons. Whenever rows.length is 0 (for example, a split/outcome combination with zero matching rows), body.innerHTML += serializes and re-parses body's children into new DOM nodes, silently stripping all event listeners from the Outcome and Count buttons so the user can no longer click them to switch outcomes or count modes.

**Fix:** Append the empty-state paragraph without rebuilding body's DOM, using body.insertAdjacentHTML("beforeend", `<p class="muted small">No estimates of this kind under the current filter.</p>`); as done on line 75.

### Diverging-bar tooltip prints two rows both labelled 'studies' in the default study-count mode

`dashboard/js/charts/direction.js:234` · bug · confidence 1.00

```
d.values = [{ label: unit, value: `${s.items.length} (${pct}%)` }, { label: "studies", value: papers.length }];
```

In the default countMode = "studies" (byStudy === true), unit is "studies", so d.values produces two entries with the identical label "studies": the first showing s.items.length (study x task-type units) with a share, and the second showing papers.length (distinct studies). In the folded "Other" task-type row, a single study can contribute multiple task types, causing the tooltip to show two different numbers both labelled "studies".

**Fix:** Label the first row byStudy ? "study × task-type units" : "estimates" (or omit the second row when byStudy && s.items.length === papers.length).

### Table and bar tooltip mislabel mixed study units as 'No clear effect (p >= 0.05 / CI spans 0)'

`dashboard/js/charts/direction.js:250` · inconsistency · confidence 1.00

```
+ rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(labelOf(tables.entries, "task_label", d.taskLabel || "other"))}</td><td>${esc(d.measure)}${d.horizon ? ` · ${esc(d.horizon)}` : ""}</td><td>${esc(LABEL[directionOf(d)] || "")}</td>${split ? `<td>${esc(split[split.of(d)] ? split[split.of(d)].label : "")}</td>` : ""}<td class="n">${esc(d.effReported || "")}</td><td c
```

In study-count mode (byStudy === true, the default), a study x task-type unit with conflicting significant results (e.g., 1 better and 1 worse) has direction "null", which the caption (line 135), summary paragraph (line 179), and legend (line 213) label "No clear or mixed effect". However, the table's Direction column (line 250, using LABEL["null"]) and the diverging-bar tooltip title (line 232, using DIR[s.dir].label) both render "No clear effect (p ≥ 0.05 / CI spans 0)", contradicting the adjacent "As reported" counts (e.g., "1 better · 0 no difference · 1 worse").

**Fix:** Use byStudy && DIR[s.dir].study ? DIR[s.dir].study : DIR[s.dir].label in the tooltip title (line 232), and use "No clear or mixed effect" for direction "null" when byStudy is true in the table (line 250).

### Plotted lines, dots, and densities for split group b ignore DIR[dir].b shown in the legend

`dashboard/js/charts/over-time.js:68` · inconsistency · confidence 1.00

```
const colourOf = (s) => (s.g ? DIR[s.dir].a : DIR[s.dir].one);
```

When split is active (groups = ["a", "b"]), the legend on line 41 sets each swatch colour to g ? DIR[k][g] : DIR[k].one, displaying group b in DIR[k].b. However, colourOf on line 68 always returns DIR[s.dir].a whenever s.g is truthy, so the step lines (line 71), dots (line 75), and density curves (line 85) for group b are drawn in group a's colour instead of DIR[s.dir].b, contradicting the legend.

**Fix:** Change line 68 to const colourOf = (s) => (s.g ? DIR[s.dir][s.g] : DIR[s.dir].one); (or, if both split groups are meant to share colour DIR[k].a and differ only by dashing and opacity, change line 41 to use DIR[k].a so the legend matches the chart).

### unitLabels replaces single-task multi-estimate units with '1 tasks' and corrupts 'Tasks included' tooltips

`dashboard/js/charts/shared.js:101` · bug · confidence 1.00

```
return Object.assign(u, { taskName: items.length === 1 ? items[0].taskName : `${new Set(items.map((d) => d.taskName)).size} tasks`,
```

When a study x task-type unit has two or more estimates on the same task (e.g., two AI arms vs control in main mode, or multiple outcomes on one task in estimates mode), items.length === 1 is false even though there is only one distinct taskName. unitLabels overwrites u.taskName in place with the ungrammatical string "1 tasks" instead of the task's name. This appears in the table (direction.js line 250) and also causes the diverging-bar tooltip (direction.js line 226) to print strings like "Tasks included: 1 tasks; 2 tasks" instead of actual task names.

**Fix:** Deduplicate task names first (const names = [...new Set(items.map((d) => d.taskName).filter(Boolean))];) and set taskName: names.length === 1 ? names[0] : `${names.length} tasks`. In direction.js line 226, collect actual task names from d._items when present: s.items.flatMap((d) => (d._items ? d._items.map((x) => x.taskName) : [d.taskName])).

### body.innerHTML += strips tab click listeners and traps users on an empty tab

`dashboard/js/charts/who-benefits.js:137` · bug · confidence 1.00

```
if (!occRows.length) { body.innerHTML += `<p class="muted small">No occupation/role subgroup estimates under the current filter.</p>`; return; }
```

Click listeners for all three tab buttons are attached via addEventListener on line 40 before tabs is appended to body on line 41. When a user switches to the Occupation/role tab with occRows.length === 0 (line 137) or the Other splits tab with otherRows.length === 0 (line 187) while another tab has rows, body.innerHTML += serializes and re-parses body, replacing the tab buttons with fresh DOM nodes that have no event listeners. Clicking any tab button afterward does nothing, trapping the user on the empty tab.

**Fix:** Use body.insertAdjacentHTML("beforeend", `<p class="muted small">...</p>`) or appendChild on a newly created paragraph element at both line 137 and line 187 instead of mutating body.innerHTML.

### Docstring promises stratum R reporting and reading two CSVs that the code never uses

`labeling/compare.py:11` · inconsistency · confidence 1.00

```
from the double-coded papers, routed papers (R) and the test set (T) are reported apart.
```

The module docstring states that routed papers (stratum R) and the test set (T) are reported separately and that dataset/papers.csv and sampling_frame.csv are read (lines 8-11). In the code, stratum R is never evaluated or tabulated anywhere (only strata U and T are passed to accuracy(), and checks_table() only partitions stratum U by routing flag), and neither dataset/papers.csv nor sampling_frame.csv is ever opened.

**Fix:** Either implement separate reporting for stratum R (e.g., passing accuracy(cells, ('R',)) and row_stats(..., strata=('R',)) into the tables or summary) or update the docstring to accurately reflect the inputs read and strata reported.

### Hardcoded local macOS path exposes personal username and breaks portability

`labeling/headline_plan/trial_plan.py:17` · privacy · confidence 1.00

```
ROOT = Path("/Users/einsie0004/Documents/research/49_AI_review")
```

Hardcodes a personal filesystem path containing the username einsie0004. Besides exposing a personal detail in the repository, the script fails with ModuleNotFoundError or FileNotFoundError on any other machine or checkout directory, contradicting the usage comment on line 3.

**Fix:** Replace with ROOT = Path(__file__).resolve().parents[2].

### Hardcoded personal filesystem path containing author username

`scripts/analysis/cx_expertise.py:13` · privacy · confidence 1.00

```
S = sys.argv[1]; ROOT = "/Users/einsie0004/Documents/research/49_AI_review"
```

ROOT hardcodes an absolute local path containing a personal username ('einsie0004') instead of using scripts/paths.py, exposing user details in the repository and breaking execution on any other machine.

**Fix:** Derive ROOT via Path(__file__).resolve().parents[2] or import ROOT from scripts.paths.

### Unreachable SPANS PAGES branch misclassifies all page-spanning quotes as PARTIAL

`scripts/diagnose_misses.py:37` · bug · confidence 1.00

```
elif norm(quote)[:40] in whole:
```

Line 30 defines n = norm(quote)[:100], so norm(quote)[:40] is always a prefix of n. Because line 37 tests 'elif norm(quote)[:40] in whole:' before line 39 tests 'elif n in whole:', any quote where n in whole is True will already satisfy norm(quote)[:40] in whole. Consequently, the SPANS PAGES branch on lines 39-40 is unreachable dead code and every cleanly page-spanning quote is misclassified as 'PARTIAL - opening 40 chars present, full string not contiguous'.

**Fix:** Swap the two elif branches so 'elif n in whole:' (SPANS PAGES) is checked before 'elif norm(quote)[:40] in whole:' (PARTIAL).

### --thinking CLI option is parsed and documented but completely ignored

`scripts/extraction/arm_stats.py:125` · bug · confidence 1.00

```
ap.add_argument("--ids", required=True); ap.add_argument("--model", default="gemini-4-neon"); ap.add_argument("--thinking", type=int, default=16384)
```

main() parses --thinking (default 16384, also documented on line 8), but a.thinking is never passed to run() or cached_call(), never included in the cache store path, and never recorded in the output JSON. Passing a custom --thinking value has no effect and silently reuses cache entries from any other thinking setting.

**Fix:** Forward a.thinking to run() and cached_call() (and include it in the cache path and output metadata), or remove --thinking from argparse and the docstring if live cached_call() does not accept a thinking budget.

### show() crashes with TypeError when a paper has no abstract

`scripts/extraction/claims.py:593` · bug · confidence 1.00

```
print(f"introduction: lines {it and it['lines']}, pp. {it and it['pages']}, {it and it['chars']:,} chars, ending at {it and it['how']}; {len(c['intro_sentences'])} sentences")
```

When cut() finds neither a PDF abstract nor a pool abstract, it returns {'abstract': None, 'sentences': [], 'intro': None, 'intro_sentences': []} (line 194). In show(), it is None, so {it and it['chars']:,} evaluates format(None, ','), raising TypeError: unsupported format string passed to NoneType.__format__.

**Fix:** Format chars conditionally, e.g. {f"{it['chars']:,}" if it else None}, or return early after printing that no abstract was found.

### measured_on category block includes non-performance outcomes contrary to heading

`scripts/extraction/dashboard.py:95` · inconsistency · confidence 1.00

```
if field not in ("outcome_class", "measured_on") and r.get("outcome_class") != "performance":
```

The section heading on line 128 tells readers 'work-performance outcomes except in the first block' (which is outcome_class), but line 95 also exempts the second block (measured_on) from the outcome_class == 'performance' filter. Readers are misled into thinking the measured_on mean_g figures reflect work-performance outcomes only when they actually pool all outcome classes.

**Fix:** Either remove "measured_on" from the exemption tuple on line 95 so it only includes performance outcomes, or update the heading on line 128 to state that both outcome_class and measured_on include all outcome classes.

### Hardcoded '(37 compared)' paper count in report header

`scripts/extraction/design_disagreements.py:126` · bug · confidence 1.00

```
f"<p class='lead'>Pass d of the primary run against run <b>{E(run)}</b> over {len({r for f in rows for r, *_ in rows[f]} | set())} papers with a disagreement (37 compared), {date.today().isoformat()}. "
```

gather(run) dynamically scans every matching stability.json under SPLIT, but page(run) hardcodes '(37 compared)' in the lead paragraph instead of reporting the actual number of papers compared. For any run with fewer or more than 37 papers, the reported total is wrong and can even be smaller than the displayed count of papers with a disagreement.

**Fix:** Have gather(run) count and return the number of papers whose stability.json matched run (e.g. n_papers), and interpolate {n_papers} in place of the literal 37 on line 126.

### dry=True still writes and overwrites match.json when A or B is empty

`scripts/extraction/match_runs.py:142` · data-safety · confidence 1.00

```
if dry:
```

The `if dry: return out` guard is nested inside the `else:` branch (lines 135-159). When `not B` (line 131) or `not A` (line 133), execution skips the `else:` branch and falls through to lines 160-162, creating or overwriting `labeling/split/<rid>/runs/<run>/match.json` on disk even during a `--dry` run.

**Fix:** Check `if dry: return out` before writing `match.json` at line 160 (or inside the `not B` / `not A` branches as well).

### load_frame never populates d['pi'], leaving the pi column blank in cells.csv and papers.csv

`scripts/extraction/merge.py:74` · bug · confidence 1.00

```
d = out.setdefault(r["record_id"], {"record_id": r["record_id"], "stratum": "U", "pi": "", "primary": "", "second": "", "sampled_units": [], "n_units": 0})
```

load_frame() initializes d['pi'] to '' on line 74 and appends r.get('pi') into d['sampled_units'] on line 79, but never assigns d['pi']. main() then writes fr.get('pi', '') into both cells.csv (line 450) and papers.csv (line 461), so the sampling inclusion probability column pi is always empty across the entire dataset.

**Fix:** Populate per-unit pi lookup in load_frame() for cells.csv and a defined paper-level pi (or representative sampled-unit pi) in d['pi'] for papers.csv.

### write_imports crashes with TypeError when a requested split record does not exist

`scripts/extraction/metalens.py:965` · bug · confidence 1.00

```
m = sp["record"] if split else load_model(rid)
```

When --split, --assisted-split, --labels, or --values is invoked with --ids containing a record_id that has no labeling/split/<rid>/record.json, load_split(rid) returns None (line 884). Line 965 then indexes sp['record'] before the 'if not m' guard on line 966, raising TypeError and aborting the batch import.

**Fix:** Change line 965 to: m = (sp or {}).get('record') if split else load_model(rid).

### Passing an empty ids list to import_papers pushes every JSON file in the folder

`scripts/extraction/metalens_push.py:41` · bug · confidence 1.00

```
ids = list(ids) if ids else sorted(p.stem for p in folder.glob("*.json"))
```

The docstring specifies that every pair in the folder is ingested only when ids is None. Because the code checks truthiness (`if ids`) instead of `if ids is not None`, passing an empty list [] (for example, via `--ids empty_worklist.txt` on line 93 or a filtered empty list from a caller) silently falls back to ingesting every *.json file in the folder.

**Fix:** Change line 41 to `ids = list(ids) if ids is not None else sorted(p.stem for p in folder.glob('*.json'))`.

### migrations.py states merge.py reads _re_review.csv, but merge.py never opens it

`scripts/extraction/migrations.py:10` · inconsistency · confidence 1.00

```
corrections/_re_review.csv (merge.py and the dashboard read the mark). A paper is also marked
```

migrations.py's docstring states that merge.py reads corrections/_re_review.csv so papers with orphaned corrections or model drift are flagged. However, merge.py never reads _re_review.csv, so marked papers pass through merge.py and --strict without any warning in checks.csv or flag in papers.csv.

**Fix:** Load CORRECTIONS / '_re_review.csv' in merge.py, emit a warning/fail issue in checks.csv for marked papers, and surface the re-review flag in papers.csv (or update migrations.py's docstring if merge.py is not meant to read it).

### Pair sampling generates nearly 2x the requested --per-task pairs and API cost

`scripts/extraction/pairwise.py:152` · bug · confidence 1.00

```
for j in rng.sample(others, min(a.per_task, len(others))):
```

For every task i, lines 150-153 sample a.per_task partners j and add the undirected pair tuple(sorted((i, j))) to pairs. Because other tasks also sample i, the expected degree of each task is k * (2 - k / (n - 1)) rather than k = a.per_task (for n = 200 and --per-task 16, each task appears in ~30.7 unordered pairs instead of 16), contradicting the docstring ('each task in about --per-task pairs') and nearly doubling the number of LLM calls and API cost.

**Fix:** Construct a near-regular undirected graph with target degree a.per_task (for example, sample until each task reaches degree a.per_task, or sample roughly a.per_task / 2 directed edges per task accounting for overlap).

### Tie judgments are double-counted in reported judgment totals

`scripts/extraction/pairwise.py:265` · bug · confidence 1.00

```
"position_agreement": (ag[0] / ag[1]) if ag[1] else None, "judgments": len(comps)}
```

On line 251, each 'same' vote appends two 0.5-weight tuples ((i, j, 0.5) and (j, i, 0.5)) to comps, whereas a win appends one 1.0-weight tuple. Reporting "judgments": len(comps) in scores.json (and printing it as comparisons on line 296) therefore counts every tie twice, inflating the reported judgment count by the number of ties.

**Fix:** Compute the judgment count from total weight, sum(wt for _, _, wt in comps) (or increment an explicit counter once per vote), rather than len(comps).

### Offline rating page loses all answers when localStorage is blocked

`scripts/extraction/pairwise_round.py:127` · bug · confidence 1.00

```
const save = (o) => { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) { /* storage blocked */ } };
```

Although save() catches exceptions when localStorage is unavailable (common on file:// pages under strict browser settings or private mode), there is no in-memory fallback: every click handler calls save(a) followed by draw(), which calls load() from localStorage and receives {}. Every selection is immediately wiped from the UI and #export outputs empty judgments.

**Fix:** Keep an in-memory object (e.g. let mem = load();) updated by save(o), return mem from load(), and persist to localStorage on a best-effort basis.

### _dec uses :g formatting and miscounts decimal places on scientific notation

`scripts/extraction/pass_checks.py:440` · bug · confidence 1.00

```
s = f"{float(v):g}"
```

When _dec falls back to numeric formatting (always for CI bounds at line 551 and whenever printed cell strings are absent at lines 427–428), f'{float(v):g}' produces scientific notation for |v| < 1e-4 or |v| >= 1e6, which breaks line 422 (len(s.split('.')[1]) if '.' in s else 0). For v=0.00005, s is '5e-05' (no dot), returning 0 decimals and h=0.5—widening z_bounds/p_range to [0, inf) / [0, 1] and silently disabling p, star, t, and CI consistency checks. For v=1.5e-5, s.split('.')[1] is '5e-05' (returns 5 instead of 6). For v=1500000.0, s is '1.5e+06' (returns 5 instead of 0, making h 100,000x too small).

**Fix:** Check math.isfinite(float(v)) and compute decimal places with decimal.Decimal(str(float(v))).normalize().as_tuple().exponent, returning max(-exp, 0).

### p_se_inconsistent fires falsely when reported p lies inside the rounding interval

`scripts/extraction/pass_checks.py:578` · bug · confidence 1.00

```
if implied is not None and p is not None and cutoff_disagreement(p, implied[0]) and cutoff_disagreement(p, implied[1]):
```

Checking cutoff_disagreement against both endpoints implied[0] and implied[1] without checking whether p lies inside [implied[0], implied[1]] triggers a false warning whenever the rounding interval spans across two cutoffs (or a cutoff and a 3x factor) with p in the middle. For an exact, consistent 2-decimal estimate such as effect_value=0.02, se=0.01, p_value=0.0455 (z=2.00), z_bounds returns [1.0, 5.0] and implied is [5.73e-7, 0.3173]; cutoff_disagreement(0.0455, 5.73e-7) is True (opposite sides of 0.01) and cutoff_disagreement(0.0455, 0.3173) is True (opposite sides of 0.1), so p_se_inconsistent fires falsely. The exact same bug occurs in significance_issues at line 457.

**Fix:** Skip the check when implied[0] <= p <= implied[1], or compute nearest = min(max(p, implied[0]), implied[1]) and test cutoff_disagreement(p, nearest) at both line 559 and line 457.

### Overwriting origin from abstract/front to outside makes n_abstract always zero and breaks items_text

`scripts/extraction/passages.py:242` · bug · confidence 1.00

```
if it["origin"] in ("abstract", "front"):
            it["origin"] = "outside"                   # the abstract is not evidence of what was done
```

Lines 242-243 replace every 'abstract' and 'front' origin with 'outside' before line 253 computes n_abstract = sum(... if it.get('origin') in ('abstract', 'front')). As a result n_abstract is always 0 in both the saved JSON and the CLI progress log (line 303), and items_text (lines 268, 272) can never sort abstract items last or label them ', from the abstract' as its docstring claims.

**Fix:** Either preserve the original origin value (or record it in a separate field) before downgrading check to 'outside_sections' so n_abstract accurately reflects abstract/front leakage, and update items_text and its docstring to match whether abstract items are excluded or retained.

### known_same_study misses sibling duplicates and SAME_TRIAL pairs

`scripts/extraction/same_study_check.py:119` · bug · confidence 1.00

```
known = SAME_STUDY.get(x["rid"]) == y["rid"] or SAME_STUDY.get(y["rid"]) == x["rid"]
```

When multiple duplicate records map to the same kept record in `same_study.SAME_STUDY` (for example `cdac0b88059a`, `0c76071b5bb3`, and `75479789327d` all map to `19c6bc80b34f`), comparing two of those duplicates to each other yields `known = False` because neither maps directly to the other. Pairs already recorded in `same_study.SAME_TRIAL` (e.g., `9b7be4a75ae7` with `1637600cacb0` or `a3204a47fc83`) are also unmarked.

**Fix:** Import `SAME_TRIAL` alongside `SAME_STUDY`, map each record id to its canonical study id (`canon = lambda r: SAME_STUDY.get(r, SAME_TRIAL.get(r, r))`), and set `known = canon(x["rid"]) == canon(y["rid"])`.

### review_section() always prints "0 runs and the primary" because m["design_majority"] lacks "runs"

`scripts/extraction/stability.py:349` · bug · confidence 1.00

```
lines.insert(-1, f"- design cells over {len(dm.get('runs', []))} runs and the primary: {dm.get('agree', 0)} agree, {dm.get('settled', 0)} settled by a majority (uncertainty marker), {dm.get('unsettled', 0)} unsettled (for a coder)")
```

annotate_majority() stores `{"runs": runs, **dict(summary)}` on rec_file["stability"]["design_majority"] (line 470) but returns only `dict(summary)` (line 471), which one() assigns to m["design_majority"] (line 500) and passes to write_review_section(). Because dm never has a "runs" key, `len(dm.get('runs', []))` is always 0, misreporting the run count in every multi-run review.md.

**Fix:** Return `{"runs": runs, **dict(summary)}` from annotate_majority() (or read design_majority from rec["stability"] inside review_section()).

### annotate_majority() includes adopted None as an alternative in alt and issue messages

`scripts/extraction/stability.py:445` · bug · confidence 1.00

```
others = {k: v for k, v in d["votes"].items() if k != str(value_of(d["adopted"]))} if d["adopted"] is not None else d["votes"]
```

Line 445 checks `if d["adopted"] is not None` to separate settled cells from unsettled cells. When a majority of readings have None for a field and one run gives a value, decide() returns status="settled" with adopted=None and votes={"None": 2, "val": 1}. Because d["adopted"] is None, others evaluates to all of d["votes"], inserting ["None", 2] into alt[f] and emitting an issue reading "None by 2 of 3 readings; also None (2), val (1)".

**Fix:** Check `if d["status"] != "unsettled"` instead of `if d["adopted"] is not None`.

### annotate_majority() overstates _runs["found"] when a task or arm is absent in one of the runs

`scripts/extraction/stability.py:458` · bug · confidence 1.00

```
container["_runs"] = {"found": (n_runs + 1 if found_min == n_runs + 2 else found_min), "of": n_runs + 1, "alt": alt}
```

In apply(), found_min is initialized to n_runs + 1 (line 440) and never updated on "agree" cells (line 443) or bounded by d["of"]. If a task or arm is present in primary and r2 (agreeing on all fields) but missing from r3 (so d["of"] == 2 out of 3), apply() sets `_runs = {"found": 3, "of": 3, "alt": {}}`, falsely claiming all 3 runs found it. Additionally, tasks/arms missing in all extra runs are skipped on lines 462 and 466, retaining stale `of: 2` from annotate(), and `found_min == n_runs + 2` is unreachable dead code.

**Fix:** Update `found_min = min(found_min, d["of"])` for every cell (including "agree" and "wording"), remove the dead `n_runs + 2` check, and update `_runs["of"]` to `n_runs + 1` for unmatched tasks and arms.

### --all crashes writing unstable.csv when the first paper has 1 extra run and a later paper has 2+

`scripts/extraction/stability.py:630` · bug · confidence 1.00

```
w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(sorted(rows, key=lambda r: -(r["share_unstable_estimates"] or 0)))
```

one() only sets m["design_majority"] when len(per_run) >= 2 (lines 498-500). If rows[0] has only one extra run, "design_majority" is absent from rows[0].keys(). When any later paper in the batch has 2 or more extra runs, its row contains "design_majority", causing csv.DictWriter (with default extrasaction="raise") to raise ValueError and abort before writing unstable.csv.

**Fix:** Build fieldnames from the ordered union of keys across all rows (`list(dict.fromkeys(k for r in rows for k in r))`) and pass `restval=""`, as unsettled() does on lines 598-601.

### counts() counts task/arm/result nodes instead of distinct papers while reporting them as paper counts

`scripts/extraction/taxonomy_update.py:135` · inconsistency · confidence 1.00

```
out[v["field"]][x] += 1
```

counts() increments out[v['field']][x] once per node across study, task, arm, and result entries, whereas user_text() (line 147) labels each number '({cnt} papers)' and PROMPT (line 58) describes it as 'how many papers use each'. For task-, arm-, or result-level open fields, a single paper with many rows inflates a category's reported paper count manyfold and skews the model's mapping/candidate decisions.

**Fix:** Track distinct record IDs per (field, code) (e.g., store a set of rids per code and take len()) so the reported numbers are actual paper counts.

### draw_<workflow>_ids.txt is written before creating labeling/metalens/

`scripts/extraction/validation_draw.py:84` · bug · confidence 1.00

```
(T.EXTRACTION / "metalens" / f"draw_{wf}_ids.txt").write_text("\n".join(ids) + "\n", encoding="utf-8")
```

Line 80 writes draw_judgment_ids.txt and draw_check_ids.txt inside T.EXTRACTION / 'metalens', which is the same directory as DRAW.parent, but DRAW.parent.mkdir(parents=True, exist_ok=True) is not called until line 82. On a fresh run where labeling/metalens/ does not yet exist, line 80 crashes with FileNotFoundError.

**Fix:** Call DRAW.parent.mkdir(parents=True, exist_ok=True) before the 'for wf in ("judgment", "check"):' loop when not a.dry.

### routed() scores criterion rows against model_right and corrected, guaranteeing 0/n

`scripts/extraction/validation_report.py:238` · inconsistency · confidence 1.00

```
t.add(("resolved: model right", r.get("kind") or "?"), v == "model_right"); t.add(("resolved: corrected", r.get("kind") or "?"), v == "corrected")
```

In validation_presets.py lines 248 and 254-255, criterion rows take verdicts keep_paper or exclude_paper, never model_right or corrected. Because routed() only checks v == "model_right" and v == "corrected" for every kind, criterion rows always report 0 / n (0.00) under both metrics in validation_report.md and .csv, while omitting keep_paper/exclude_paper rates (as well as cannot_tell and not_applicable shares for other kinds).

**Fix:** Branch on kind == "criterion" to tally keep_paper and exclude_paper (or report verdict shares across each kind's applicable verdicts).

### Worklist progress counter includes stale localStorage IDs, producing wrong or negative 'to go' counts

`scripts/screening/abstract_worklist.py:88` · bug · confidence 1.00

```
document.getElementById('count').textContent=done.size+' ticked, '+(trs.length-done.size)+' to go'; }}
```

The docstring states that after regenerating the worklist following a pool rebuild, ticked rows whose records now have abstracts disappear. Because done is loaded from localStorage and never filtered against the rows currently in trs, done.size keeps counting disappeared records (and records from other tiers if regenerated with --tier). Consequently 'ticked' is overstated and trs.length - done.size understates remaining work and turns negative whenever done.size > trs.length.

**Fix:** Count only rows present in the current table, e.g. const ticked = trs.filter(tr => done.has(tr.dataset.rid)).length; document.getElementById('count').textContent = ticked + ' ticked, ' + (trs.length - ticked) + ' to go';.

### norm_journal() converts NFKD combining accents into spaces, breaking accented journal matching

`scripts/screening/build_pool.py:122` · bug · confidence 1.00

```
s = re.sub(r"[^a-z0-9]+", " ", s.replace("&", " and ")).strip()
```

Line 120 applies unicodedata.normalize("NFKD", ...), decomposing accented characters into a base ASCII letter plus a combining mark (e.g. "Économie" -> "e\u0301conomie"). Replacing [^a-z0-9]+ with a space turns the combining mark into a space ("e conomie"), so accented journal names fail to match their ASCII counterparts in predatory_journals.csv or predatory_exceptions.csv (unlike norm_title(), which deletes non-alphanumeric characters).

**Fix:** Strip combining marks before collapsing punctuation, e.g. s = "".join(c for c in s if unicodedata.category(c) != "Mn") right after unicodedata.normalize("NFKD", ...).

### SSRN status annotation runs after saving cache and appends duplicates on every run

`scripts/screening/build_pool.py:306` · bug · confidence 1.00

```
if d.startswith("10.2139/ssrn") and not cache[d].get("abstract"):
```

In backfill(), BACKFILL.write_text(...) is called on line 304 before the post-loop on lines 305-307 appends "ssrn_landing:not-scriptable (HTTP 403)". Worse, lines 305-307 iterate over all dois (not just todo) without checking whether the status is already present, so every repeated --backfill run appends another duplicate status string to every unabstracted SSRN DOI in abstract_backfill.json (persisted when backfill_s2_batch or backfill_titles saves cache) and bloats why_missing in manual_abstracts.csv.

**Fix:** Append "ssrn_landing:not-scriptable (HTTP 403)" inside the todo loop for SSRN DOIs that got no Crossref abstract (before saving BACKFILL), or guard with an existence check before writing BACKFILL.

### Summary output conflates identity-merged duplicates with exact-filter failures

`scripts/screening/build_pool.py:598` · inconsistency · confidence 1.00

```
print(f"   dropped after abstract backfill (failed the exact filter): {len(dropped):,} papers"
```

Line 552 executes dropped.extend(duplicates) before printing the summary, so len(dropped) reported as "dropped after abstract backfill (failed the exact filter)" actually sums both filter failures and the identity.py duplicates reported separately on line 601. This also makes pool_dropped.jsonl contain identity duplicates whereas the docstring (line 49) describes it as papers dropped from every tier's filter and <tier>_pool_dropped.jsonl excludes duplicates.

**Fix:** Keep filter-dropped records and identity duplicates separate for the summary count (or subtract len(duplicates) in line 598) and either store duplicates in a separate file or document that pool_dropped.jsonl includes both.

### With 'Hide decided' enabled, typing the first character of an 'other' note immediately hides the card

`scripts/screening/label_review_page.py:108` · bug · confidence 1.00

```
c.classList.toggle('done',!!ok);c.classList.toggle('todo',!ok);if(ok)n++;c.style.display=(hide&&ok)?'none':'';}}
```

When the reviewer toggles 'Hide decided' on (hide = true), selects 'other (say what in the note)' on an undecided card (leaving ok falsy while the note is blank), and starts typing the required note into .txt, the input listener (line 113) calls save() -> paint() on the very first non-whitespace character. Line 107 immediately evaluates ok as truthy and line 108 sets c.style.display = 'none', vanishing the card and blurring the text field mid-word. The rest of the reviewer's typing is lost and the card is saved and exported as decided with a one-character truncated note unless the reviewer switches back to 'Show all' and hunts down the card.

**Fix:** Do not hide a card while focus is inside it (e.g. check !c.contains(document.activeElement) before setting display = 'none') and re-run paint() on focusout, or only hide decided cards when the 'Hide decided' toggle is clicked.

### Ratio band [0.8, 1.25] is printed as "within ±20%", inflating the agreement figure quoted in README

`scripts/screening/n_gate_check.py:85` · inconsistency · confidence 1.00

```
f"full-text n / abstract n median {statistics.median(ratio):.2f}, within ±20%: {sum(1 for x in ratio if 0.8 <= x <= 1.25) / len(ratio):.0%}")
```

The condition 0.8 <= x <= 1.25 counts papers where full-text n is up to +25% larger than abstract n (e.g. 124 vs 100, ratio 1.24) as "within ±20%", whereas ±20% is 0.8 <= x <= 1.20. Because the docstring notes that the numbers quoted in screening/README.md come from this script, the published agreement percentage is overstated relative to its label.

**Fix:** Change the check to 0.8 <= x <= 1.20 to match "within ±20%", or relabel the output as "within a factor of 1.25 (0.8-1.25)".

### import_abstracts crashes with KeyError on a rid: tag not present in pool

`scripts/screening/zotero_import.py:186` · bug · confidence 1.00

```
r = {"record_id": rid, "tier": "|".join(pool[rid].get("retrieved_by", [])),
```

match_row() accepts any rid: tag without checking membership in pool. Unlike main() at line 238 (which checks if not rid or rid not in pool), import_abstracts() only checks if not rid at line 179. If a Zotero export contains any item tagged with a record_id absent from the loaded pool (for example, a record from another tier when --pool T1_pool.jsonl is used, or a record dropped after re-filtering), line 184 returns None via pool.get(rid, {}) and line 186 raises KeyError before manual_abstracts.csv is written.

**Fix:** Check if not rid or rid not in pool: continue at line 179, and ideally pass pool into match_row() so an unrecognized rid: tag falls back to DOI, arXiv, and title matching instead of masking a valid match.

### coefficient_rows treats rows before blank/subheader rows as coefficient rows via vacuous all() and misclassifies SE rows before bracketed p-value/CI rows

`scripts/extraction/pass_checks.py:237` · bug · confidence 0.99

```
for i, r in enumerate(rows):
        nxt = rows[i + 1] if i + 1 < len(rows) else None
        if nxt and (norm(nxt[0]).endswith("(se)") or (len(nxt) > 1 and all(re.fullmatch(r"\s*[\(\[][^\)\]]*[\)\]]\s*", str(c)) for c in nxt[1:] if str(c).strip()))):
```

Two bugs occur on line 220: (1) If nxt is a subheader or spacer row whose cells after column 0 are empty (e.g., ["Panel B: Quality", "", ""] or ["", "", ""]), the generator over nxt[1:] is empty, so all() is vacuously True. That marks the preceding row r (such as "Observations", "R-squared", or even an empty [] row that later raises IndexError on rows[ri][0] at line 250) as a coefficient row and sets has_se = True, causing an early return at line 223 that skips the fallback loop and drops all true coefficient rows in tables without SE rows. (2) In tables with both an (SE) row and a [p-value] or [95% CI] row beneath each coefficient, the (SE) row itself is followed by an all-bracketed row and is also added to out, causing false exhibit_row_unreferenced warnings and deflating the coverage ratio.

**Fix:** Require any(str(c).strip() for c in nxt[1:]) before all(...), and skip candidate row r if it is empty, matches STAT_ROW, ends with "(se)", or has all non-empty cells in r[1:] parenthesized/bracketed.

### SPREAD_LABEL, PAREN_SE, and PAREN_SD cannot match dotted S.E. and S.D. abbreviations

`scripts/extraction/pass_checks.py:371` · bug · confidence 0.99

```
PAREN_SE = re.compile(r"\b(standard errors?|s\.?\s?e\.?s?|SEs?)\b[^.;]{0,50}\b(in|within)\s+(parentheses|brackets|parenthesis)|\b(parentheses|brackets)\b[^.;]{0,50}\b(standard errors?|SEs?)\b", re.I)
PAREN_SD = re.compile(r"\b(standard deviations?|s\.?\s?d\.?s?|SDs?)\b[^.;]{0,50}\b(in|within)\s+(parentheses|brackets|parenthesis)|\b(parentheses|brackets)\b[^.;]{0,50}\b(standard deviations?|SDs?)\b"
```

In SPREAD_LABEL, s\.\s?d\. and s\.\s?e\. end with a mandatory period immediately before \b. Because '.' is a non-word character, \b never matches before whitespace, ')', punctuation, or end-of-string; thus SPREAD_LABEL.search("Mean (S.D.)"), SPREAD_LABEL.search("0.5 ± 0.1 (S.E.)"), and SPREAD_LABEL.search("S.E. = 0.04") all return None. In PAREN_SE and PAREN_SD, "S.E. in parentheses" and "S.D. in parentheses" likewise fail: \b cannot match after the trailing '.', and backtracking before the '.' leaves '.' for [^.;]{0,50}, which rejects '.'. In addition, the reverse-order branch of PAREN_SE/PAREN_SD omits dotted s.e./s.d. forms.

**Fix:** Replace the trailing \b on period-ending abbreviations with (?!\w), consume optional trailing periods before [^.;]{0,50} in PAREN_SE/PAREN_SD, and include s\.?\s?e\.?s? / s\.?\s?d\.?s? in the second branch of PAREN_SE/PAREN_SD.

### Hardcoded personal local path exposes username and seeder exit code is ignored

`scripts/extraction/seed_refresh.py:23` · privacy · confidence 0.99

```
SEEDER = Path("/Users/einsie0004/Documents/research/42_labelling_software/stages-layout/scripts/seed_accounts.py")
```

A personal local filesystem path containing a user ID ('einsie0004') is hardcoded in the repository. It exposes a personal detail and breaks for any other user or machine running without --no-seed. Furthermore, line 93 invokes subprocess.run([sys.executable, str(SEEDER), ...]) without checking r.returncode, so if SEEDER is missing or fails, the script silently continues into the account refresh loop.

**Fix:** Remove the hardcoded personal path in favour of a CLI argument or environment variable (e.g. --seeder / METALENS_SEEDER), and check r.returncode != 0 on line 93 to abort on seeder failure.

### Falsy-zero expression in nmax() drops papers with n_max == 0 from draw_excluded() bands

`scripts/screening/n_sample.py:257` · bug · confidence 0.99

```
nmax = lambda rid: max((num(runs[rid][k]["n_max"]) or -1) for k in runs.get(rid, {}))
```

For a run with n_max == 0, num('0') returns 0, which is falsy in Python, so (num(...) or -1) evaluates to -1. On line 258, the '<50' band checks 0 <= nmax(x) < 50, so any auto-excluded paper with n_max == 0 is silently omitted from all three sampling bands.

**Fix:** Check explicitly for None instead of using 'or -1', e.g., max((-1 if (v := num(runs[rid][k]['n_max'])) is None else v) for k in runs.get(rid, {})) with default=-1.

### Title normalization preserves multiple spaces around punctuation, breaking exact matches

`scripts/search/autoanalysis_compare.py:16` · bug · confidence 0.99

```
return re.sub(r"[^a-z0-9 ]+", " ", t).strip()
```

Because space is excluded from the negated character class [^a-z0-9 ]+, punctuation adjacent to spaces is replaced by additional spaces rather than collapsed (e.g. 'AI: Study' becomes 'ai  study' with two spaces, 'AI - Study' becomes 'ai   study' with three spaces, and 'AI-Study' becomes 'ai study' with one space). Titles differing only in punctuation fail exact dictionary lookups in by_title (line 58) and their_titles (line 86, which has no fuzzy fallback).

**Fix:** Collapse all non-alphanumeric runs including whitespace via re.sub(r"[^a-z0-9]+", " ", t).strip().

### colourScale lets 'other' take a pastel slot, duplicating 'other' in the legend and leaving folded categories unrepresented

`dashboard/js/charts/shared.js:17` · bug · confidence 0.98

```
return { of: (v) => map.get(v) || OTHER, keys: order.length > SLOTS.length ? [...named, "other"] : named, folded: order.slice(SLOTS.length) };
```

main.js line 24 passes d.taskLabel || "other" into colourScale(). Whenever "other" is among the 9 most frequent task labels and there are more than 9 distinct labels, "other" consumes one of the pastel SLOTS colours instead of OTHER (var(--grey-deep)), and keys appends a second "other" entry. The legend in percent.js line 93 then renders "other" twice in the pastel slot colour, while folded 10th+ categories are plotted in var(--grey-deep) with no legend entry at all. In addition, percent.js line 56 and forest.js line 79 call colour.of(d.taskLabel) without || "other", so rows with missing taskLabel paint in var(--grey-deep) rather than the pastel colour assigned to "other".

**Fix:** Exclude "other" (and falsy values) from order before slicing SLOTS.length so "other" and folded categories always fall through to OTHER, and append "other" to keys once when folded.length > 0 || count.has("other").

### CLI summary crashes with KeyError or TypeError when pet_peese is omitted or egger_p is None

`scripts/analysis/meta.py:516` · bug · confidence 0.98

```
f" | PET-PEESE ({v['pet_peese']['used']}) {v['pet_peese']['corrected_pct']:+.1f}%, Egger p {v['pet_peese']['egger_p']:.2f}"
```

In analyse(), entry['overall'] is computed whenever len(studies) >= min_studies (including studies whose variance was recovered from t, z, or p), whereas entry['pet_peese'] (line 397) is only computed when at least min_studies have directly reported variances (rep). In main(), line 515 unconditionally indexes v['pet_peese'] whenever o = v.get('overall') is truthy, crashing with KeyError: 'pet_peese' for any pooled outcome with >= 5 studies overall but < 5 with directly reported variances. Likewise, if egger_p is None (possible from line 231), formatting it with :.2f raises TypeError.

**Fix:** Guard the PET-PEESE segment just as line 516 guards one_per_study (if v.get('pet_peese') else ''), and format egger_p conditionally when it is not None (e.g. f"{p:.2f}" if p is not None else "n/a").

### cut() raises IndexError when the abstract ends at the last line of the PDF text

`scripts/extraction/claims.py:222` · bug · confidence 0.98

```
intro = {"lines": [start, end], "pages": [pages[start], pages[end]], "how": how, "chars": sum(len(lines[k]) + 1 for k in range(start, end + 1))}
```

If the abstract reaches the final line of lines (e.g. a short or abstract-only PDF where abstract_end() returns len(lines) - 1, or an anchored abstract ending on the last line), intro_block(lines, heads, j) sets start = j + 1 == len(lines) and returns (len(lines), len(lines) - 1, 'end of text'). Evaluating pages[start] on line 222 then raises IndexError: list index out of range.

**Fix:** When start >= len(lines) (or start > end), avoid indexing pages[start] and construct an empty intro dict (e.g. pages=[pages[-1], pages[-1]] if pages else [0, 0], chars=0).

### summary() suppresses flag warnings on partial and none claims

`scripts/extraction/claims.py:581` · bug · confidence 0.98

```
elif s.get("flag"):
```

Lines 579-582 print partial/none claims in the if branch and flags in an elif branch. Because line 481 sets s['flag'] = 'every stated number printed, but not called exact' whenever coverage != 'exact' (which includes 'partial' and 'none'), any flag on a partial or none claim is silently skipped by --summary, hiding the highest-value discrepancies between the model's coverage label and the code check.

**Fix:** Append the flag text inside the partial/none print line when s.get('flag') is truthy, or change elif to if.

### NUM_RE, PAREN_NUM, and STAT_RE fail on leading-dot decimals such as -.28* or (.04), turning -.28* into 28.0

`scripts/extraction/pass_checks.py:37` · bug · confidence 0.98

```
NUM_RE = re.compile(r"-?\d+(?:[.,]\d+)*(?:\.\d+)?")
```

NUM_RE requires at least one digit before any decimal point. On APA/Stata-formatted table cells without leading zeros such as "-.28**" or ".28*", NUM_RE skips "-." (or ".") and matches "28", so first_number("-.28**") returns 28.0 instead of -0.28. The same omission occurs in PAREN_NUM (line 355, missing parenthesized SEs like "(.04)") and STAT_RE (line 359, missing statistics like "t = -.32"), whereas parse_p (line 396) and _CUT (line 348) do support leading-dot decimals.

**Fix:** Allow leading-dot decimals in NUM_RE (e.g., r"-?(?:\d+(?:[.,]\d+)*|\.\d+)"), PAREN_NUM (r"[\(\[]\s*([-−]?(?:\d[\d.,]*|\.\d+))\s*[\)\]]"), and STAT_RE (r"([-−]?(?:\d+(?:\.\d+)?|\.\d+))").

### SPEC_COL lacks word boundaries on se, obs, std, df, and 95, skipping real outcome columns in exhibit_coverage

`scripts/extraction/pass_checks.py:39` · bug · confidence 0.98

```
SPEC_COL = re.compile(r"^\s*(se|s\.?e\.?|std\.?|standard error|p[-\s]?value|p\b|t[-\s]?stat|t\b|z\b|ci\b|95|n\b|obs|df|\(se\))", re.I)
```

Because SPEC_COL omits word boundaries on se, s\.?e\.?, std\.?, obs, df, and 95, any outcome or subgroup column whose header starts with those letters—such as "Seconds", "Sentiment", "Session 1", "Self-efficacy", "Senior", or "Observed quality"—is classified as a statistics/specification column and excluded from spec_cols at line 253, preventing exhibit_coverage() from warning when those columns are never extracted.

**Fix:** Require a non-word boundary (?!\w) after the short abbreviations (e.g., r"^\s*(?:s\.?e\.?|std\.?|standard error|p[-\s]?value|p|t[-\s]?stat|t|z|ci|95%?\s*ci|n|obs\.?|df|\(se\))(?!\w)").

### star_convention regexes mis-assign thresholds for space-separated p<cut * or **** notes and miss common phrasings

`scripts/extraction/pass_checks.py:368` · bug · confidence 0.98

```
STAR_LIST = re.compile(r"(\*{1,3})\s*,\s*(\*{1,3})\s*(?:,|and|&)\s*(\*{1,3})[^.;]*?" + _CUT + r"\s*,\s*" + _CUT + r"\s*,?\s*(?:and|&)?\s*" + _CUT, re.I)
STAR_CONV = re.compile(r"(\*{1,3})\s*[:=]?\s*(?:denotes?|indicates?|significan\w*|p)?\s*(?:<|≤|at|below|the)?\s*(?:the\s+)?" + _CUT, re.I)
STAR_CONV2 = re.compile(r"p\s*(?:<|≤)\s*" + _CUT + r"\s*[:=]?\s*\(?\s*(\*{1,3})", re.I)
```

Multiple regex defects cause wrong or missed star conventions: (1) On space-separated notes like "p < 0.10 * p < 0.05 ** p < 0.01 ***", STAR_CONV runs before STAR_CONV2 and matches "* p < 0.05" and "** p < 0.01", producing {1: 0.05, 2: 0.01, 3: 0.01} (shifted cutoffs for * and **). (2) Because (\*{1,3}) lacks (?<!\*)(?!\*), a four-star note "**** p < 0.0001, *** p < 0.001, ** p < 0.01, * p < 0.05" matches the trailing three stars of **** as conv[3] = 0.0001 and ignores the real *** cutoff via setdefault. (3) Common notes fail to parse and return None: Oxford-comma star lists ("*, **, and *** denote significance at the 10%, 5%, and 1% levels"), two-word prefixes in STAR_CONV ("*** denotes p < 0.01", "*** denotes significance at the 1% level"), and ASCII "<=" ("*** p <= 0.01").

**Fix:** Bound star runs with (?<!\*)(\*{1,3})(?!\*), allow an optional comma before and/& in STAR_LIST, support <= and stacked optional words (e.g., (?:denotes?|indicates?)?\s*(?:significan\w*)?\s*(?:p\b)?) in STAR_CONV/STAR_CONV2, and do not let STAR_CONV override matches when STAR_CONV2 matches more pairs or starts earlier.

### Ratio estimates are tested against null 0 instead of null 1 in p-value, star, and t-stat checks

`scripts/extraction/pass_checks.py:577` · methods · confidence 0.98

```
implied = p_range(e, ev, se, n_obs) if se and se > 0 and ev is not None else None
```

For ratio estimates (odds ratios, relative risks, hazard ratios, response ratios), the null value is 1 (as scale_checks notes at line 623) and SEs are typically on the log scale (as line 554 already assumes for log_ratio). However, lines 558–567 pass ev directly to p_range and z_bounds, computing |ev|/se (testing H0: ev = 0). For a valid null ratio like effect_type='ratio', effect_value=1.05, se=0.10, p_value=0.63, p_reported='n.s.', statistic='z = 0.49', the code computes z=10.5 and p≈0, falsely firing p_se_inconsistent, stars_se_inconsistent, and t_se_inconsistent. In addition, line 554 and sign_issue (lines 531, 537) only check effect_type == 'ratio', missing ratios encoded via effect_scale == 'ratio' or effect_type_proposed that scale_checks recognizes at line 618.

**Fix:** Use a shared ratio-detection helper across sign_issue, stats_consistency, and scale_checks. For positive ratio estimates, compute z bounds against null 1 on the log scale (|log(ev)|/se with rounding propagated through log(ev ± h_ev)) and ratio scale (|ev - 1|/se), flagging inconsistency only when neither is compatible.

### also_reported_in match is non-deterministic, matches empty titles, and matches surnames inside words

`scripts/extraction/same_study_check.py:95` · bug · confidence 0.98

```
if x["also"] and (norm_title(y["title"])[:40] in norm_title(x["also"]) or any(s in x["also"] for s in list(y["authors"])[:2])):
```

Line 95 has three defects: (1) if `y["title"]` is empty or strips to `""` under `norm_title`, `"" in norm_title(x["also"])` is always `True`, causing every paper with a non-empty `also_reported_in` to match `y`; (2) `y["authors"]` is a Python `set`, so `list(y["authors"])[:2]` selects two arbitrary hash-order surnames rather than the lead authors, making candidate output non-deterministic across runs and missing actual lead authors on 3+ author papers; (3) `s in x["also"]` performs an unbounded substring search on 3+ letter surnames (e.g., `art`, `per`, `for`, `may`), falsely matching common prose words such as `article`, `paper`, `forthcoming`, or `may`.

**Fix:** Guard the title check with a minimum normalized length (e.g., `len(ty) >= 10`), preserve author order as a list (or match against all surnames rather than slicing a set), and test surname mentions with word boundaries (`re.search(rf"\b{re.escape(s)}\b", x["also"])`).

### Top-up draws can split one paper across coders and reset double-coding cadence

`scripts/extraction/sampling_frame.py:112` · bug · confidence 0.98

```
pri = CODERS[(k0 + i) % 3]; sec = CODERS[(k0 + i + 1) % 3] if (i % max(1, round(1 / DOUBLE_SHARE))) == 0 else ""
```

Two bugs occur on top-up batches when `existing` is non-empty: (1) `draw()` ignores existing coder assignments in `existing`, so if a newly added unit belongs to a paper that already had sampled units in an earlier batch, it can be assigned a different `primary`/`second` coder, violating the docstring rule that all sampled units of a paper go to the same coder; (2) double-coding tests `i % max(1, round(1 / DOUBLE_SHARE)) == 0` using the batch-local index `i` (resetting to 0 every batch) instead of `(k0 + i)`, so every top-up batch double-codes its first paper and inflates the double-coding rate above `DOUBLE_SHARE` (0.25).

**Fix:** Build a lookup `{r["record_id"]: (r["primary"], r["second"])}` from sampled `U` rows in `existing`, reuse that assignment when `rid` is already present, and assign new papers using a running index `idx = k0 + new_i` for both `pri` and `(idx % max(1, round(1 / DOUBLE_SHARE))) == 0`.

### row_refs() full-sample preference is a no-op because base was already inserted via setdefault

`scripts/extraction/summarize.py:45` · bug · confidence 0.98

```
out.setdefault(" ".join(k.split()), (i, j))
            if sub == "full sample":
                out.setdefault(" ".join(base.split()), (i, j))
```

Line 43 puts bare base into keys before the loop, so line 45 immediately binds base to the first result row for that (task_id, arm, measure) even when that row is a subgroup (e.g. novices). When the full-sample row appears later in t["results"], line 47 calls setdefault on an already-present key and does nothing, so bare result_refs resolve to the earlier subgroup row instead of the full sample.

**Fix:** Prefer full-sample rows for the bare base key by overwriting out[" ".join(base.split())] = (i, j) for the first full-sample row (tracking which base keys already have a full-sample binding) while keeping non-full-sample rows as fallbacks.

### task_label_components includes 'other' despite forbidding it

`scripts/extraction/taxonomy.py:476` · bug · confidence 0.98

```
options=TASK_LABELS, filled="code"),
```

task_label_components passes options=TASK_LABELS with open_=False, but TASK_LABELS includes {'code': 'other', ...} (line 255). This contradicts both task_label_components's own help text on line 475 ('never other') and the definition of 'other' in TASK_LABELS ('Bundles, general work and entries that are not tasks are never other'). Consequently, options('task_label_components') and help_text('task_label_components') actively offer 'other' (and ask for a 'proposed' term on a non-open field), and validation checks using taxonomy.options('task_label_components') fail to reject 'other'.

**Fix:** Exclude 'other' when defining task_label_components: `options=[o for o in TASK_LABELS if o["code"] != "other"]`.

### READMEs claim src/full_text_screening/retrieval/ holds PDFs and extracted texts

`scripts/final/build.py:407` · inconsistency · confidence 0.98

```
("src/full_text_screening/retrieval/", "the PDFs and texts of the kept records", ""),
```

final/README.md (line 407), final/src/README.md (line 313), final/src/full_text_screening/sample_size/README.md (line 260: 'The texts come from ../retrieval/.'), and the module docstring (line 10) all tell readers that src/full_text_screening/retrieval/ contains the PDFs and extracted texts of the kept records. In fact, lines 219-227 only place fetch_pdfs.py, zotero_import.py, ocr_scanned.py, and kept_records.csv in that folder; the PDFs are written to final/data/pdfs/, and the extracted .txt files (TXT_DIR) are not copied into final/ at all.

**Fix:** Update those four descriptions to state that src/full_text_screening/retrieval/ holds the retrieval scripts and kept_records.csv while PDFs live in data/pdfs/, and either bundle the extracted texts if intended or note that page-marked texts are generated from data/pdfs/ and omitted from final/.

### arxiv_id() regex fails on arxiv.org URLs and ignores the arxiv_id field

`scripts/screening/fetch_pdfs.py:166` · bug · confidence 0.98

```
m = re.search(r"arxiv[./:]+(?:abs/|pdf/)?(\d{4}\.\d{4,5}(?:v\d+)?)", s, re.I)
```

In standard arXiv URLs such as https://arxiv.org/abs/2401.12345 or https://arxiv.org/pdf/2401.12345, [./:]+ cannot match '.org/', so the regex always returns None even though (?:abs/|pdf/)? was written to match them. In addition, arxiv_id() only inspects doi, dois, and url and ignores e.get('arxiv_id') (which pool records carry, as used in export_bibtex.py line 43). Any arXiv paper lacking a 10.48550/arXiv.* DOI misses the arxiv route.

**Fix:** First check e.get('arxiv_id') and update the regex to allow the domain, e.g. r"arxiv(?:\.org)?[./:]+(?:abs/|pdf/)?(\d{4}\.\d{4,5}(?:v\d+)?)".

### Empty --ids file silently falls back to packaging all abstract-kept papers

`scripts/screening/fulltext_metalens.py:191` · bug · confidence 0.98

```
want = (want if want else kept) & set(pool)      # ids asked for explicitly are packaged whatever the abstract decision was
```

Line 186 produces an empty set `set()` when --ids points to an empty file. Because an empty set is falsy, `want if want else kept` evaluates to `kept`, silently exporting JSON and PDF import files for every abstract-kept paper instead of zero papers.

**Fix:** Use an explicit None check: `want = (want if want is not None else kept) & set(pool)`.

### Review page JS marks with_c4 papers done before criterion 4 is answered

`scripts/screening/gold_v2.py:221` · bug · confidence 0.98

```
function save(p){const s={};p.querySelectorAll('[name]').forEach(el=>{s[el.name]=el.value});s.ts=new Date().toISOString();st[p.dataset.rid]=s;try{localStorage.setItem(key(),JSON.stringify(st))}catch(e){}p.classList.toggle('done',!!(s.c1&&s.c2));prog()}
```

On later rounds (--ids, where line 280 adds <select name='c4'> for criterion 4), both load() (line 220) and save() (line 221) compute the .done class and progress counter strictly from !!(s.c1&&s.c2). Papers are shown as decided even when criterion 4 is still blank, and papers where only c4 is filled appear undecided.

**Fix:** Compute completion from every <select> in the paper card (e.g. Array.from(p.querySelectorAll('select')).every(el => el.value)), so c4 is required whenever it is rendered.

### --retry-errors is silently ignored in Gemini batch mode

`scripts/screening/llm_screen.py:233` · bug · confidence 0.98

```
todo = [(rec, k) for rec, k in todo if f"{rec['record_id']}__r{k}" not in pending and k not in store.done(rec["record_id"])]
```

When --retry-errors is passed with --batch on Gemini, screen() populates todo using store.done(r['record_id'], retry_errors=True) so previously errored runs (such as no_text or bad_json) are included. However, run_gemini_batch() does not accept retry_errors and filters todo against store.done(rec['record_id']) with the default retry_errors=False, which marks all previously errored runs as done and removes them from todo before submission.

**Fix:** Pass retry_errors into run_gemini_batch() and check store.done(rec['record_id'], retry_errors) at line 233 (excluding custom IDs just collected in lines 222-224 so freshly failed runs are not immediately resubmitted in the same call).

### Hand-search instructions tell searchers to split long Boolean strings at AND instead of OR

`scripts/search/manual_kit.py:118` · methods · confidence 0.98

```
else did. If a database rejects the string as too long, split it at an `AND` into two
```

Splitting a conjunctive query (A) AND (B) AND (C) at an AND into two searches and combining the exports computes the union (A) OR ((B) AND (C)) instead of the intersection. In Scopus or Web of Science this returns orders of magnitude too many hits, exceeding Scopus's 20,000-record export limit (line 124) and silently truncating eligible papers.

**Fix:** Change the instruction to split one of the OR groups into two smaller groups while keeping all AND groups intact — e.g. (A1) AND (B) AND (C) and (A2) AND (B) AND (C) — whose union equals the original query.

### Unclamped localStorage position index crashes initial render when switching to a smaller batch

`scripts/screening/label_ui.py:94` · bug · confidence 0.96

```
let idx=parseInt(LS.get(`pos:${CODER}`)||'0',10)||0, focusIdx=0;
```

The saved cursor key pos:${CODER} is shared across all pages for that coder. After working past record k in a larger batch (e.g. batch 1), opening a smaller batch page (e.g. --batch 2 --tier T3 with fewer than k+1 records) leaves idx >= RECS.length. Line 139 calls render() directly rather than go(idx), so RECS[idx] is undefined and load(r.id) (line 99) throws an uncaught TypeError, leaving the page blank on load (it also crashes if RECS is empty).

**Fix:** Clamp idx to [0, RECS.length - 1] before calling render() (and handle RECS.length === 0 cleanly), or scope the position key by batch/record set.

### Reverse comparison omits alternate DOIs, fuzzy title matching, and SAME_STUDY links

`scripts/search/autoanalysis_compare.py:86` · inconsistency · confidence 0.96

```
if ndoi(p.get("doi")) in their_dois or norm(p["title"]) in their_titles: continue
```

The forward pass matches AutoAnalysis papers against all alternate DOIs in p.get('dois') (line 23) and falls back to fuzzy title matching at SequenceMatcher ratio >= 0.92 (lines 60-66). The reverse pass (lines 81-87) checks only the single primary p.get('doi') and exact normalized title equality, and ignores matches already found in rows or linked via SAME_STUDY. An included study matched in the forward pass via an alternate DOI, fuzzy title, or sibling report is simultaneously counted as matched/included and reported as 'not among theirs'.

**Fix:** Include all DOIs from [p.get('doi')] + list(p.get('dois') or []) in the reverse check, and treat any included record_id already matched in the forward pass (or targeted by a matched SAME_STUDY record) as present in AutoAnalysis.

### Manual import DOI normalization only strips https://doi.org/

`scripts/search/import_manual.py:157` · bug · confidence 0.96

```
doi = (r.get("doi") or "").lower().replace("https://doi.org/", "").strip() or None
```

Manual exports from Scopus, Web of Science, Zotero, and CSV files frequently carry DOIs prefixed with http://dx.doi.org/, https://dx.doi.org/, http://doi.org/, or doi:. Leaving those prefixes intact prevents deduplication against plain DOIs within load_source, changes the SHA-1 record id (line 161), and breaks DOI matching against pool_keys (line 225) and downstream pool merging.

**Fix:** Normalize DOIs with a regex stripping all common URL and URN prefixes: re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", (r.get("doi") or "").strip(), flags=re.I).lower() or None.

### Coverage table claims Google ATLAS publishes top 3 languages for all 217 non-US countries, contradicting country profile suppression

`dashboard/js/adoption.js:94` · inconsistency · confidence 0.95

```
demo: ["Top 3 languages (shares)", "Publishes the top 3 languages and their percentage shares for each of the 217 non-US countries/territories; no user age or gender."],
```

COVERAGE_PLATFORMS lines 88 and 94 tell readers that Google ATLAS v1 publishes top 3 languages and top 3 occupations for each of the 217 non-US countries/territories, whereas renderCountryProfile explicitly states that languages are suppressed below the top two volume quintiles (line 2504) and minor occupation groups are suppressed in the lowest volume quintile (line 2506).

**Fix:** Update lines 88 and 94 in COVERAGE_PLATFORMS to state that top-3 languages are published only for the top two volume quintiles and top-3 occupations are suppressed in the lowest volume quintile.

### Unguarded lastV.toFixed(1) in Anthropic trend tooltip and empty-array crash in anthropic_collab tab

`dashboard/js/adoption.js:654` · bug · confidence 0.95

```
<div class="ml-note">Share: ${v.toFixed(1)}%${firstV != null ? ` (R1 → R6 May: ${firstV.toFixed(1)}% → ${lastV.toFixed(1)}%, ${(lastV - firstV) >= 0 ? "+" : ""}${(lastV - firstV).toFixed(1)} pp)` : ""}</div>
```

In the 'anth' tab, line 659 guards lastV != null before placing an end label, yet line 654 only checks firstV != null before calling lastV.toFixed(1), throwing a TypeError on hover if any top-8 occupation is present in R1 and null in the latest snapshot. Likewise, in 'anth_collab' (line 665), 'trends.anthropic_collab || []' falls back to an empty array, after which pts[0][1] (line 695) and snaps[snaps.length - 1].m (line 713) throw TypeError if it is empty.

**Fix:** Require 'firstV != null && lastV != null' on line 654, and return early in 'anth_collab' when '!snaps.length'.

### Regional gender shift column unconditionally prepends '+', rendering '+-X.X' for negative shifts

`dashboard/js/adoption.js:1055` · bug · confidence 0.95

```
<td class="n">${r.fem != null && r.fem_start != null ? `+${(r.fem - r.fem_start).toFixed(1)}` : "—"}</td>
```

Unlike drawTimeTrends (lines 654, 706, 774), the regional gender table hardcodes a leading '+' before (r.fem - r.fem_start).toFixed(1). If any region has a negative shift (r.fem < r.fem_start) in a future update, the table will display a malformed string such as '+-1.4'.

**Fix:** Format the difference conditionally as `${(r.fem - r.fem_start) >= 0 ? "+" : ""}${(r.fem - r.fem_start).toFixed(1)}`.

### GDP scatter filter, clamped log axis, trend-line bins, and continuous y-cap silently exclude or clip countries

`dashboard/js/adoption.js:1806` · methods · confidence 0.95

```
const x = d3.scaleLog().domain([1500, 260000]).range([padL, W - padR]).clamp(true);
```

Line 1804 filters gdp_points to d.gdp_pc >= 1200, yet the log x-scale clamps [1500, 260000] and the binned-median trend line (lines 1959-1962, edges [1500, ..., 260000] with < edges[i + 1]) excludes any plotted country with 1200 <= gdp_pc < 1500 or gdp_pc >= 260000 while still piling its dot onto the axis edge and counting it in pts.length. In addition, countries with gdp_pc < 1200 are omitted without disclosure in the footer (line 1984), and Anthropic continuous mode (lines 1884, 1904) silently clamps countries with anth_aui > 8 onto the 8x line without an overflow indicator.

**Fix:** Align the data floor, x-scale domain, and trend-line bin edges (making the upper bin inclusive/open-ended), disclose any GDP cutoff in the count note, and in continuous mode either let maxY cover the true maximum or mark clamped points and label the top tick >=8x.

### GDP percentile scatter plot shifts Q1-Q5 axis labels up by 10 percentile points

`dashboard/js/adoption.js:1926` · methods · confidence 0.95

```
for (const [val, lbl] of [[0, "0"], [20, "Q1"], [40, "Q2"], [60, "Q3"], [80, "Q4"], [100, "Q5 (100)"]]) {
```

On a 0-100 percentile y-axis, quintiles occupy [0,20], (20,40], (40,60], (60,80], and (80,100] with midpoints at 10, 30, 50, 70, and 90 (as line 1783 states for Google ATLAS). Labeling the upper-boundary gridlines at 20, 40, 60, 80, and 100 as Q1, Q2, Q3, Q4, and Q5 (100) shifts every quintile label up by half a quintile: Q1 ATLAS dots sit below the Q1 line, Q5 dots sit well below Q5 (100), and Anthropic/OpenAI countries at e.g. the 81st percentile (Q5) sit directly on the line labeled Q4.

**Fix:** Label the gridlines at 0, 20, 40, 60, 80, and 100 with percentile numbers (0, 20, 40, 60, 80, 100), and optionally place Q1-Q5 band labels centered at the quintile midpoints 10, 30, 50, 70, and 90.

### mergeTasks drops rids when merging task rows

`dashboard/js/calc/corpus.js:61` · bug · confidence 0.95

```
for (const f of ["tasks", "taskNames", "papers", "terms"]) for (const v of c[f]) a[f].add(v);
```

blank() initializes rids as a Set (line 22) and taskRoleCells populates c.rids (line 34), but mergeTasks omits 'rids' from the list of Set fields merged into the aggregated cell a, leaving a.rids empty for every merged task row.

**Fix:** Add "rids" to the merged Set fields list: `for (const f of ["tasks", "taskNames", "papers", "rids", "terms"]) for (const v of c[f]) a[f].add(v);`.

### Dashed median line uses all tasks while the findings half-split uses only plotted units

`dashboard/js/charts/complexity.js:129` · inconsistency · confidence 0.95

```
svg.append("line").attr("class", "cx-median").attr("x1", x(d3.median(tasks, xv))).attr("x2", x(d3.median(tasks, xv))).attr("y1", m.t).attr("y2", H - m.b);
```

The vertical dashed median line is placed at d3.median(tasks, xv) (all tasks in the complexity dataset), whereas line 174 splits the plotted subset units into "the more complex half" and "the less complex half" at med = d3.median(units, xv). When the subset of tasks reporting a particular outcome and scale (such as Hedges' g or percent change for output quality) has a different median complexity than the full set of tasks, dots visually on one side of the dashed line are counted in the opposite half in the summary text directly below the plot.

**Fix:** Draw the dashed split line at d3.median(units, xv) and update line 191 to describe it as the median of the tasks shown (or keep the all-tasks median line and explicitly note in the findings sentence that the halves split the plotted subset at its own median rather than at the dashed line).

### Single-month filtered selection produces a zero-width time axis

`dashboard/js/charts/over-time.js:52` · bug · confidence 0.95

```
const t0 = d3.utcMonth.floor(d3.min(allPts, (p) => p.w.t)), t1 = d3.utcMonth.ceil(d3.max(allPts, (p) => p.w.t));
```

d3.utcMonth.ceil returns its input unchanged whenever the date already sits at the 1st of a month 00:00:00 UTC (as month- and year-level dates do). If a user picks a task type from the dropdown whose studies all share the same month (including any single-study task type listed in line 37), t0 and t1 are equal. The UTC scale [t0, t1] then has zero domain span, collapsing the step lines and dots to a single x-position, leaving months with length 1 so the density area cannot draw, and omitting x-axis ticks.

**Fix:** Guard against an empty time span, e.g., const t1Raw = d3.utcMonth.ceil(d3.max(allPts, (p) => p.w.t)); const t1 = +t1Raw <= +t0 ? d3.utcMonth.offset(t0, 1) : t1Raw;.

### Pooled table bypasses nameOf() for task-type labels, disagreeing with the figure

`dashboard/js/charts/pooled.js:80` · inconsistency · confidence 0.95

```
for (const t of v.by_task || []) html += sub(`${esc(ctx.labelOf(ctx.tables.entries, "task_label", t.task_label))} <span class="muted">(three-level)</span>`, `<td class="n">${t.studies}</td><td class="n">${t.estimates}</td><td class="n">${ci(t)}</td><td></td><td class="n">${t.df.toFixed(1)}</td>`);
```

The figure uses nameOf(t.task_label) (line 52, line 183) to display synthetic or special task-type keys as "other task types" (for the <3-study pooled bucket "other"), "bundle of tasks", and "general work", with a fallback to the raw key. Line 80 instead calls ctx.labelOf(ctx.tables.entries, "task_label", t.task_label) directly, so those labels render inconsistently in the table.

**Fix:** Replace ctx.labelOf(ctx.tables.entries, "task_label", t.task_label) with nameOf(t.task_label) on line 80.

### Unguarded inf.cooks_d.toFixed(2) crashes render() when Cook's D is null

`dashboard/js/charts/pooled.js:89` · bug · confidence 0.95

```
if (inf) html += sub(`without the most influential study, ${esc(inf.study)} (Cook's D ${inf.cooks_d.toFixed(2)})`, `<td class="n">${o.studies - 1}</td><td class="n">${o.estimates - inf.estimates}</td><td class="n">${ci(inf)}</td><td></td><td></td>`);
```

influenceTable() explicitly allows s.cooks_d to be null (line 238: s.cooks_d == null ? "—" : s.cooks_d.toFixed(2)), but line 89 calls inf.cooks_d.toFixed(2) unconditionally. If the first study in v.influence.studies has a null Cook's D, render() throws a TypeError and leaves the entire pooled-estimates card unrendered.

**Fix:** Guard with inf.cooks_d == null ? "—" : inf.cooks_d.toFixed(2), matching line 238.

### Task-type percentage labels clip outside the SVG right edge in pooledFigure

`dashboard/js/charts/pooled.js:220` · bug · confidence 0.95

```
if (r.task) row.append("text").attr("x", x(o.pct_high != null ? o.pct_high : o.pct) + 8).attr("y", cy + 4).attr("font-size", 11).attr("fill", "var(--ink)").text(pct(o.pct));
```

pooledFigure sets right = 18 (line 194) and maps the maximum pct_high across rows (or any interval clamped at 400%) to W - 18. Because task-type subgroups have fewer studies and wider confidence intervals than the overall pooled estimate, a task-type row's pct_high is commonly at or near the right end of the x scale. Placing left-aligned text at x(o.pct_high) + 8 leaves only 10 px inside the SVG for a ~40 px label such as "+24.3%", clipping the estimate off the right edge.

**Fix:** Reserve sufficient right margin when by === "task" (for example right = by === "task" ? 64 : 18) or position task labels above the point or clamped within W.

### Unguarded inf.cut.toFixed(2) throws when v.influence is absent

`dashboard/js/charts/pooled.js:236` · bug · confidence 0.95

```
return `<p class="count">The three-level model refitted without each study in turn. Cook's distance measures how far the pooled estimate moves when the study is left out, against its model-based variance; above 4 / ${v.overall.studies} = ${inf.cut.toFixed(2)} the study is marked ●.</p>`
```

Line 235 falls back to { studies: [] } when v.influence is missing, but line 236 immediately calls inf.cut.toFixed(2). If v.influence is absent or inf.cut is null/undefined, drawPooled() throws a TypeError while constructing extra.innerHTML before render() even runs.

**Fix:** Use (inf.cut != null ? inf.cut : 4 / v.overall.studies).toFixed(2) or return a placeholder message when !v.influence.

### Over-time view drops categories with >= MIN papers and mislabels them as having fewer than MIN papers

`dashboard/js/charts/timeline-bars.js:57` · bug · confidence 0.95

```
const big = named.filter((k) => byCategory.get(k).length >= MIN);
```

Because big filters named (which is capped at SLOTS.length on line 46) instead of ranked, and because ranked excludes 'other' (line 38), any category ranked past SLOTS.length with at least MIN (5) papers—as well as the 'other' category created on line 14 for unlabelled tasks when it has >= 5 papers—is excluded from the small-multiples panels (contradicting the rule on lines 6 and 56). Those categories are folded into f.groups.get('other') (labelled 'Smaller categories' on line 59) and placed in small (line 61), causing line 67 to print self-contradictory statements such as 'with fewer than 5 papers each, such as Foo (8)' or 'Not shown as panels: 12 papers in 1 smaller category with fewer than 5 papers each.'

**Fix:** Either derive big from ranked (extending colourOf to cycle SLOTS or fall back to OTHER beyond SLOTS.length) and handle 'other' explicitly, or if panels are intentionally capped at SLOTS.length, separate categories omitted due to the cap or 'other' from categories with fewer than MIN papers in both the tooltip label and the note text.

### Over-time note counts 'other' in small.length and rest while omitting it from shown

`dashboard/js/charts/timeline-bars.js:65` · bug · confidence 0.95

```
const rest = small.length - list.length;
```

On line 61, small includes 'other' whenever byCategory contains 'other' (such as in the task dimension, line 14). Line 63 filters 'other' out of shown, so 'other' is never included in list, yet line 65 computes rest from small.length rather than shown.length. When 'other' coexists with 1 to 4 small named categories (for example, 2 named categories plus 'other'), list has 2 items while small.length is 3, producing rest = 1 and rendering 'such as CatA (3), CatB (2) and 1 more' even though fewer than 4 categories were listed. When 'other' is the only entry in small, list is empty and the note omits its name altogether.

**Fix:** Exclude 'other' from small (handling and naming it separately in the note when present), or compute rest as shown.length - list.length and append 'Other' explicitly when present.

### toNum truncates comma-formatted decimals and multi-comma numbers in release diffs

`dashboard/js/synthesis.js:59` · bug · confidence 0.95

```
const toNum = (x) => { const m = /[-−]?\d+(?:[.,]\d+)?/.exec(String(x)); return m ? parseFloat(m[0].replace("−", "-").replace(",", "")) : null; };
```

Because the regex allows only a single [.,]\d+ group, numbers with both a thousands separator and a decimal (e.g. "1,234.5" vs "1,234.8") or multiple commas ("1,200,000" vs "1,200") are truncated to "1,234" or "1,200". was() then marks changed numbers as unchanged (grey) or assigns the wrong direction colour.

**Fix:** Strip thousands commas before matching decimals: const m = /[-−]?\d+(?:\.\d+)?/.exec(String(x).replace(/,/g, "")); return m ? parseFloat(m[0].replace("−", "-")) : null;.

### Release-diff annotation uses raw substring indexOf and can split earlier numbers

`dashboard/js/synthesis.js:69` · bug · confidence 0.95

```
const j = text.indexOf(cur, at);
```

annotate() locates each entry of c.current_numbers with text.indexOf(cur, at) without enforcing numeric token boundaries. Whenever an untracked number such as a year ("2025"), CI level ("95%"), model name ("GPT-4"), or multi-digit count precedes a short tracked number (such as "2", "4", or "5"), indexOf matches the digit inside the earlier token, inserting the previous-release badge mid-number (for example "95[prev]%") and misaligning subsequent annotations.

**Fix:** Search from index at using a regular expression over the escaped string String(cur) with non-digit lookaround boundaries (such as (?<![0-9.,]) and (?![0-9])) so short numbers cannot match inside larger numbers.

### Leaf label truncation deletes the trailing study/row count

`dashboard/js/taxonomy.js:44` · bug · confidence 0.95

```
.each(function (d) { if (d.depth === 2) { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > 330 && s.length > 8) { s = s.slice(0, -4); t.text(s + "…"); } } });
```

For the outcomes and subgroups taxonomies, line 43 appends the count suffix ` · ${d.data.studies}` to the leaf name, and the lead copy (lines 7 and 9) tells readers that this number shows how many studies or result rows carry the term. When a leaf label exceeds 330px, line 44 slices characters off the end of the combined string, erasing the ` · N` count.

**Fix:** Keep the suffix separate during truncation: truncate only d.data.name and re-append the suffix (e.g. t.text(`${s}…${suffix}`)) inside the loop so the count is always preserved.

### Search source count says nine but lists ten or eleven sources

`dashboard/methods.html:31` · inconsistency · confidence 0.95

```
Nine sources are searched for records from 1 January 2022 on: arXiv, Semantic Scholar, OpenAlex, the NBER, IMF, Brookings, ILO and CEPR working-paper series, SSRN through OpenAlex, and Scopus and Web of Science by hand.
```

The sentence states that nine sources are searched (repeated as 'the nine sources' on line 48), but immediately enumerates eleven named sources (arXiv, Semantic Scholar, OpenAlex, NBER, IMF, Brookings, ILO, CEPR, SSRN through OpenAlex, Scopus, and Web of Science) — or ten even if SSRN through OpenAlex is folded into OpenAlex. This misleads readers and can disagree with the dynamically loaded #search-sources table in the same section.

**Fix:** Update the stated count on lines 31 and 48 to match the actual number of distinct sources listed and shown in #search-sources (or populate the count dynamically from data/screening.json).

### category() docstring states measure_kind is used for performance outcomes, but code ignores it

`labeling/headline_plan/trial_plan.py:72` · inconsistency · confidence 0.95

```
"""The second-level taxonomy category of an outcome: its finding type (the measure kind under it for performance)."""
```

Line 72 states that performance outcomes are categorized by their measure_kind, and line 33 loads KIND_LABEL for measure_kind, yet line 73 unconditionally returns o.get("finding_type") or "other". If taxonomy.py groups distinct performance dimensions (such as time/speed and quality/accuracy) under a single finding_type="performance" with measure_kind underneath, this merges them into one unit so only one receives a headline estimate. Inspecting scripts/extraction/taxonomy.py would settle whether measure_kind should be returned for performance or whether the docstring is stale.

**Fix:** Either return o.get("measure_kind") or "performance" when o.get("finding_type") == "performance" (and look up labels in FT_LABEL | KIND_LABEL), or update the docstring on line 72 if collapsing all performance measure kinds into one unit is intentional.

### ATOMIC_PROMPT and module docstring contradict unit_key() on whether arm pairs are part of a unit

`labeling/headline_plan/trial_plan.py:258` · inconsistency · confidence 0.95

```
(outcome category x task x arm against reference arm, with the measures under each), and the
```

Line 256 of ATOMIC_PROMPT (and line 7 of the module docstring) defines a unit as "outcome category x task x arm against reference arm", directly contradicting line 260 of the very same prompt ("A unit is an outcome category of one task; which arms are compared is not part of it") and unit_key() on line 78, which groups only by (task_id, category). Giving contradictory definitions in the system prompt can cause the LLM to misassign or split atomic claims across units.

**Fix:** Update line 256 (and line 7) to describe a unit consistently as "outcome category x task" (with the arm pairs compared listed under each unit).

### Lower-bound check raises TypeError when claimed number has no digits (v is None)

`labeling/headline_plan/trial_plan.py:453` · bug · confidence 0.95

```
if not ch["verified"] and bound and any(v <= x_ <= v * 1.1 for x_ in cand):
```

ATOMIC_PROMPT allows non-digit numbers such as "two times" (line 264), for which claimed_value() returns v = None. Lines 448-449 check v is not None, but line 451 does not: if q["statement"] matches a lower-bound phrase (e.g., "more than two times"), bound is truthy and v <= x_ <= v * 1.1 raises TypeError (and an empty ch["number"] raises IndexError on .split()[0] at line 450). The except handler on line 453 catches this, clears ch["computed"] to None, and records a spurious error.

**Fix:** Guard the lower-bound check with v is not None and ch["number"].split() before evaluating the regex and comparison.

### Published LaTeX captions and appendix text contain hardcoded counts, a stale path, and a duplicate table label

`screening/abstract/T1/compare.py:253` · inconsistency · confidence 0.95

```
"over the cells the reader assessed. The one exclusion the reader kept from the abstract was read in "
```

Several hardcoded strings written into published LaTeX outputs can mislead readers or break builds on data updates: (1) line 253 hardcodes "The one exclusion the reader kept from the abstract was read in full and does not meet the criteria." regardless of len(kept) and len(kept_after); (2) line 372 hardcodes "150 random exclusions" instead of {an}; (3) line 419 points readers to results/abstract_screening_T1 instead of screening/abstract/T1; and (4) summary_table (line 343) and gold_table (line 409) both emit \label{tab:t1_summary}, causing a duplicate-label conflict if both tables are included.

**Fix:** Interpolate len(kept), len(kept_after), and {an} dynamically in captions, update the appendix directory path to screening/abstract/T1, and give summary_table a unique label such as tab:t1_followup_summary.

### Title normalization leaves multiple spaces where punctuation meets spaces, breaking joins

`scripts/analysis/cx_expertise.py:14` · bug · confidence 0.95

```
norm = lambda t: re.sub(r"[^a-z0-9 ]+", " ", unicodedata.normalize("NFKD", str(t or "")).encode("ascii", "ignore").decode().lower()).strip()
```

Because space is included inside the negated class [^a-z0-9 ]+, punctuation adjacent to whitespace is replaced without collapsing spaces (for example, 'AI: A Study' becomes 'ai  a study' with two spaces, whereas 'AI A Study' becomes 'ai a study'). Any title whose punctuation formatting differs slightly between expertise_units.json and pool.jsonl fails the lookup and is dropped.

**Fix:** Change the regex to r"[^a-z0-9]+" so runs of punctuation and whitespace collapse to a single space.

### Missing task complexity silently falls back to an arbitrary other task of the same paper

`scripts/analysis/cx_expertise.py:26` · methods · confidence 0.95

```
c = next((v for (r, t), v in cx.items() if r == rid), None) if rid else None
```

When an expertise unit's task is not in complexity.json (for example, excluded as not a task), this fallback attaches the complexity scores (mean, rank, K, G, I, R, complex) of whichever other task from the same paper appears first in cx. In multi-task papers this assigns the wrong task's complexity to the expertise comparison. Line 27 records u['task_note'], but line 34 writes cx_expertise_units.csv with extrasaction='ignore' and omits 'task_note' from fieldnames, so the substitution is silently lost.

**Fix:** Drop units whose specific task is not in complexity.json (or fall back only when the paper has exactly one task and include 'task_note' in fieldnames and console output).

### Duplicate 'other' label in by_task creates an all-zero column in Xm and crashes with LinAlgError

`scripts/analysis/meta.py:385` · bug · confidence 0.95

```
Xm[j, keys.index(r["task_label"] if r["task_label"] in labels else "other")] = 1.0
```

If 'other' is itself a task_label with >= 3 studies (so 'other' is included in labels on line 380) and at least one other rare task_label has < 3 studies, line 382 appends a second 'other' to keys (keys = labels + ['other']). On line 385, keys.index('other') always returns the first occurrence, leaving the last column of Xm identically zero. Xm.T @ Si @ Xm is then singular, causing reml_fit to fail every step and gls_at (line 133) to raise np.linalg.LinAlgError: Singular matrix.

**Fix:** Exclude 'other' from labels on line 380 (e.g., [k for k, v in lab_st.items() if k != 'other' and len(v) >= 3]), or only append 'other' to keys when 'other' is not already in labels.

### Retry cache key omits attempt-1 failure feedback, returning stale responses after check() changes

`scripts/analysis/section_summary.py:407` · data-safety · confidence 0.95

```
key = f"{section}:{dumped['release']}:{ihash}:{attempt}"
```

ihash is the hash of the base text only, not of user. On attempt 2, user appends the list of failures returned by check() (line 419), which is not included in prompt_hash() or key. If check() is updated and attempt 1 hits the cache and fails for new reasons, attempt 2 hits the old cached response generated for the previous failure list instead of regenerating with the new feedback.

**Fix:** Hash user into the cache key (e.g. uhash = hashlib.sha256(user.encode()).hexdigest()[:12] and key = f"{section}:{dumped['release']}:{uhash}:{attempt}").

### Single-run benchmark flag checks raw cell n instead of resolved n, and J(2, 1) returns 0

`scripts/analysis/team_vs_solo.py:61` · bug · confidence 0.95

```
self.cells[c["arm_id"]] = {"n": n, "mean": c.get("mean"), "sd": sd, "single": c.get("n") == 1}
```

Line 57 resolves n = c.get('n') or n_arm.get(c['arm_id']), but line 61 sets 'single' from c.get('n') == 1. When a single-run AI arm records n_arm = 1 in record.json and omits n on the outcome cell, n becomes 1 while 'single' is False. In Outcome.g (line 93), Hedges' J(ca['n'], cb['n']) is then applied instead of 1.0 (treating the fixed benchmark as a sample of size 1, and if the human arm has n = 2, J(2, 1) on line 40 evaluates 1 - 3 / (4 * 3 - 9) = 0.0, zeroing out g), and the provenance label omits the single-run note.

**Fix:** Set 'single': n == 1 on line 61, and guard J(n1, n2) on line 40 with n1 + n2 > 3 (df >= 2) so the approximation never evaluates to 0 or a negative number.

### Truthiness check c['sd'] drops zero-SD human arms from pooled SD

`scripts/analysis/team_vs_solo.py:69` · bug · confidence 0.95

```
hs = [c for k, c in self.cells.items() if self.kinds[k] in ("H", "T") and c["sd"] and c["n"] and c["n"] > 1]
```

Testing truthiness of c['sd'] excludes any human or team arm with sd == 0.0 (for example a ceiling or floor effect where all participants in one arm obtain the same score). If one arm has sd = 0 (n = 50) and the other has sd = 10 (n = 50), dropping the zero-SD arm gives sp = 10.0 instead of the true pooled SD 7.07, understating Hedges' g by 29%.

**Fix:** Filter with c['sd'] is not None and c['sd'] >= 0, compute sp, and return it only when sp > 0 so an all-zero pooled SD still falls through safely.

### Contrast-derived g omits Hedges' small-sample correction factor J

`scripts/analysis/team_vs_solo.py:107` · inconsistency · confidence 0.95

```
return self.sign * s * c["effect"] / self.sp, f"a {'difference' if c['effect_type'] == 'mean_difference' else 'coefficient'} ÷ {self.sp_how}"
```

The docstring (lines 10-11) states that g is the difference over the scale with Hedges' small-sample factor where sizes are known, and line 93-95 applies J(ca['n'], cb['n']) when computing from cell means. When computing from a mean_difference or regression_coefficient contrast divided by self.sp on line 107, J is omitted even when arm sizes are available in cells or n_arm, slightly overstating small-sample estimates and mixing J-corrected and uncorrected coordinates on the same point.

**Fix:** Look up n1 and n2 for arms a and b from self.cells or n_arm and multiply by J(n1, n2) when neither arm is a single-run benchmark (n1 != 1 and n2 != 1).

### th_pairs and a_of_h are mutated inside the outcomes loop, making inclusion order-dependent

`scripts/analysis/team_vs_solo.py:158` · bug · confidence 0.95

```
if {kinds[x], kinds[y]} == {"T", "H"}: th_pairs.add((x, y) if kinds[x] == "T" else (y, x))
```

th_pairs (which filters (tm, h) pairs on line 164) and a_of_h are updated during the 'for o in st["outcomes"]:' loop after the continue statements for neutral and unscaled outcomes (lines 149-154). If Outcome 1 reports only cell means (and record.json results did not list (T, H)) while Outcome 2 includes a (T, H) contrast, Outcome 1 is skipped while Outcome 2 is kept; reversing the order of outcomes changes which points are emitted. Likewise, contrasts on neutral or unscaled outcomes never register pairs, whereas contrasts on excluded time outcomes do.

**Fix:** Pre-scan all outcomes in st['outcomes'] (per task_id) to collect contrasted arm pairs before the loop that filters outcomes and emits points.

### Consistency check ignores missing or invalid labels when yes_count < 3 and invalid dimension scores

`scripts/audit.py:62` · bug · confidence 0.95

```
if (c.get("label") == "Complex") != (y >= 3):
```

When y < 3, both sides of the comparison evaluate to False for any label other than 'Complex' - including None, '', 'simple', or 'Unclear' - so check_consistency() reports no problem. Yet aggregate.py (line 59) and build_page.py (line 59) count Simple tasks strictly with == 'Simple', causing tasks with malformed labels to be silently dropped from published Simple counts while audit.py reports 'all OK'. Likewise, line 59 only checks score == 'Yes' without verifying that every dimension score is 'Yes' or 'No', silently treating values like 'yes' or None as 'No'.

**Fix:** Compare c.get('label') against ('Complex' if y >= 3 else 'Simple') directly, and flag any dimension whose score is not in {'Yes', 'No'}.

### Quote checker crashes on non-integer page numbers and silently skips page 0

`scripts/audit.py:95` · bug · confidence 0.95

```
window = "".join(pmap.get(p, "") for p in (page - 1, page, page + 1))
```

The module docstring promises that malformed records are reported as skips/problems and never crash the audit. However, if an extraction.json entry stores page as a string (such as '5' or '12-13'), page - 1 raises TypeError and aborts the run. In addition, line 92 ('if not quote or not page:') silently skips page == 0 instead of flagging an invalid 0-indexed page citation.

**Fix:** Check 'if quote is None or page is None or quote == "": continue', validate that isinstance(page, int) and not isinstance(page, bool) and page >= 1, and record non-integer or non-positive pages in fails rather than crashing or skipping.

### complexity.json hardcodes model name and judgment date regardless of --run

`scripts/dashboard/complexity_data.py:52` · inconsistency · confidence 0.95

```
obj = {"note": f"task complexity from pairwise judgments (labeling/complexity/pairwise/{run}/); outside the release",
           "run": run, "model": "gemini-4-neon", "judged_at": "2026-11-27",
```

build(run) accepts --run to generate complexity.json from any pairwise run directory, but 'model' and 'judged_at' are hardcoded to 'gemini-4-neon' and '2026-11-27'. Running complexity_data.py --run <other_run> publishes inaccurate provenance metadata to the dashboard.

**Fix:** Read the model identifier and judgment date from the run's saved metadata (e.g., scores.json or judgments output) or pass them as CLI arguments.

### hover() truncates already-rendered HTML at 2000 characters, leaving unclosed tags

`scripts/dashboard/paper_pages.py:228` · bug · confidence 0.95

```
+ "".join(f"<div class='mut'>{E(r['id'])} p. {r['page']}: “{E(r['text'][:220])}”</div>" for r in (a.get("intro") or []) + (a.get("conclusion") or []))[:2000] + "</li>")
```

Applying `[:2000]` to the joined HTML string cuts through the middle of a `<div class='mut'>...</div>` element or HTML entity whenever a claim has enough intro/conclusion restatements to exceed 2000 characters (roughly 8 or more restatements), producing malformed markup and unclosed `<div>` tags that corrupt the hover popup's DOM.

**Fix:** Cap the number of restatements before rendering (for example `((a.get("intro") or []) + (a.get("conclusion") or []))[:6]`) or accumulate whole `<div>...</div>` strings while total length remains under 2000 characters instead of slicing raw HTML.

### Numeric p_value of 0 or 0.0 is treated as falsy and dropped

`scripts/dashboard/paper_pages.py:260` · bug · confidence 0.95

```
f"<td>{E(str(p) if p else '—')}</td><td><code>{E(eid)}</code></td></tr>")
```

Lines 255 and 388 carefully guard `p_value` with `not in (None, "", "None")` to preserve numeric zero (e.g., regression tables reporting `p = 0.000` parsed as `0.0`), assigning `p = 0.0` when `p_reported` is absent. However, line 260 tests `if p else '—'` and est_words() on line 390 tests `if p else ""`. Since `bool(0.0)` is False, an exact zero p-value is rendered as missing ('—') in the Main estimates table and omitted completely in Section 3.

**Fix:** Check `if p != ""` (or `if p not in (None, "")`) instead of `if p` on both line 260 and line 390.

### Latest search-result file is chosen by filesystem mtime instead of run timestamp

`scripts/dashboard/screening_flow.py:49` · data-safety · confidence 0.95

```
files = [max(fs, key=os.path.getmtime) for fs in (glob.glob(str(RESULTS / f"{k}_{variant}_*.json")) for k in keys) if fs]
```

Using os.path.getmtime to pick the most recent search run per source is non-deterministic across git clones, checkouts, and file copies, where mtime reflects checkout order rather than search execution time. When multiple run files exist for a source in this living review, an older run can be selected, silently publishing stale source hit counts and search dates to dashboard/data/screening.json.

**Fix:** Select the newest file deterministically using the run_at field inside each JSON file (already read on line 54) or lexicographical order on ISO-dated filenames.

### Hardcoded password-gate hash prefix breaks snapshotter after password changes

`scripts/dashboard/snapshot.py:22` · inconsistency · confidence 0.95

```
GATE = "try { sessionStorage.setItem('gate:ack:937b7aab297a', 'ok'); } catch (e) {}"
```

scripts/dashboard/gate.py updates const HASH in dashboard/js/gate.js, and the gate keys sessionStorage by the first 12 hex digits of that hash. Because snapshot.py hardcodes '937b7aab297a', changing the password via gate.py (or comparing against an older commit served on --url with a different hash) leaves the password curtain active in Playwright, causing analysis.html to time out or non-analysis pages to snapshot the password prompt.

**Fix:** Read const HASH from f'{url}/js/gate.js' (or dashboard/js/gate.js) at runtime to build the gate:ack:<hash[:12]> key, or abort requests to js/gate.js in pg.route.

### Distinct outcome-name count actually counts (name, category, measure kind) triples

`scripts/dashboard/taxonomy_page.py:92` · inconsistency · confidence 0.95

```
f"{len(a)} distinct outcome names across {len(outs)} outcome rows, each with the outcome category (finding type) and the measure kind the extraction assigned. Grouped by category.",
```

On line 85, dictionary a is keyed by the 3-tuple (outcome_name.lower(), outcome_finding, outcome_type). When the same outcome name (such as accuracy or completion time) appears under more than one outcome category or measure kind, it creates multiple keys in a, so len(a) overstates the number of distinct outcome names reported to readers in the section lead and stdout summary (line 212).

**Fix:** Either report len({k[0] for k in a}) as the number of distinct outcome names or reword the lead text to state that len(a) is the number of distinct outcome name, category, and measure-kind combinations.

### Premature 40-row cap on subgroup references drops other studies before deduplication

`scripts/dashboard/taxonomy_page.py:136` · bug · confidence 0.95

```
if len(crefs[s]) < 40:
```

crefs[s] is later passed to merge_refs() (line 161), which deduplicates by study and retains up to 12 distinct studies. Because line 136 caps crefs[s] at 40 raw result rows before deduplicating by study, any study (or first few studies in results.json) with 40 or more result rows sharing subgroup string s across tasks, outcomes, arms, or horizons fills crefs[s] completely, causing merge_refs() to omit quotes and links for all later studies.

**Fix:** Deduplicate by study before enforcing any limit (for example, append to crefs[s] only when r["_study"] is not already in cstud[s] and len(crefs[s]) < 12).

### Quote-miss classifier uses exact-page check instead of audit.py's +/-1 window

`scripts/diagnose_misses.py:31` · inconsistency · confidence 0.95

```
if n in pmap.get(page, ""):
```

Although line 8 notes the comparator 'must match audit.py's comparator exactly' and the docstring says it classifies each quote-verification miss, line 31 checks only pmap.get(page, '') while audit.py line 95 checks the 3-page window (page - 1, page, page + 1). Quotes on page - 1 or page + 1 that audit.py counts as verified are reported as misses by diagnose_misses.py, so its counts and diagnostics do not correspond to audit.py's failures. It also reimplements page_map inline without errors='replace' and crashes if paper.txt is absent or if verbatim_instructions or results is null in JSON.

**Fix:** Import page_map from textnorm, apply the same (page - 1, page, page + 1) window check and null/missing-file guards as audit.py, or explicitly document that diagnose_misses.py audits exact-page matches rather than audit.py misses.

### Cache key omits the extraction scaffold and paper text

`scripts/extraction/arm_stats.py:115` · data-safety · confidence 0.95

```
ans = cached_call(cache, client, f"arm_stats:{rid}", PROMPT, user, SCHEMA, model=model, max_tokens=max_tokens)
```

Calls are cached under labeling/llm/arm_stats_<phash>_<model>/calls.jsonl with key f"arm_stats:{rid}", which hashes only PROMPT, SCHEMA, and the model name. However, user = raw + "\n\n" + scaffold(rec) depends on labeling/split/<rid>/record.json (arm_ids, task_ids, outcomes, and arm classifications from ai_alone_arm and noai_reference) and on the extracted PDF text raw. If record.json is re-extracted or fixed, taxonomy mappings change an arm's classification, or OCR updates the PDF text, cached_call silently returns stale answers whose arm_ids and task_ids no longer align with the extraction record.

**Fix:** Include a short digest of user (or of scaffold(rec) and raw) in the cache key, e.g. f"arm_stats:{rid}:{hashlib.sha256(user.encode()).hexdigest()[:10]}".

### collect rejects legitimately empty object arrays while accepting missing or non-list keys

`scripts/extraction/batch.py:161` · bug · confidence 0.95

```
if bad or (isinstance(ans, dict) and any(isinstance(v, list) and not v for k, v in ans.items() if r.get("items_are_objects", {}).get(k))):
```

In collect(), any top-level array-of-objects property that comes back as [] is unconditionally flagged as "malformed: empty list" and discarded instead of cached. For any schema where an array of objects can legitimately be empty (such as arm_stats.py's outcomes: [] when a paper reports no outcomes on an AI-alone arm, or schemas with optional lists), valid model responses are dropped as errors. Conversely, lines 147-148 only inspect keys present in ans whose value is a list; if a required array-of-objects key is missing from ans, null, or a non-list type, both checks pass and the broken answer is written to the cache.

**Fix:** Validate every key in r.get("items_are_objects", {}) by checking that it is present in ans, is a list, and contains only dicts; only treat an empty list as an error when the schema specifies a non-empty requirement (e.g. minItems >= 1 recorded in the manifest).

### collect undercounts tokens on bad-JSON/cached items and wipes manifest usage on re-run

`scripts/extraction/batch.py:166` · data-safety · confidence 0.95

```
m["collected_at"] = now(); m["state"] = state; m["errors"] = errors; m["usage"] = usage
```

In collect(), usage_of(resp.response) is called on line 144 only after both cache.get(r["key"]) (line 134) and json.loads(text) (line 141) succeed, and line 152 unconditionally overwrites m["usage"]. Consequently, tokens spent on truncated/bad-JSON responses (often the highest output-token consumers) or already-cached keys are omitted from reported cost, and running --collect NAME a second time skips every cached entry and overwrites m["usage"] in the manifest JSON with zeros.

**Fix:** Accumulate usage_of(resp.response) whenever resp.response is not None before the cache.get() and json.loads() checks, so m["usage"] and the printed dollar cost reflect the full billed job usage and remain intact if --collect is re-run.

### DIFF_TYPES omits standardized_difference, skipping p_ci_inconsistent checks on SMDs

`scripts/extraction/checks.py:382` · bug · confidence 0.95

```
DIFF_TYPES = {"mean_difference", "regression_coefficient", "difference_in_differences", "interaction", "percent_change", "elasticity"}
```

standardized_difference (checked on line 428) has null value 0 like the other difference types, but is absent from DIFF_TYPES. As a result, line 431 never checks p-value vs. 95% CI consistency on standardized_difference rows (e.g., p=0.001 with CI [-0.2, 0.8] or p=0.45 with CI [0.2, 0.8]).

**Fix:** Add "standardized_difference" to DIFF_TYPES.

### mean_difference rounding tolerance uses max instead of min precision and skips m_c == 0

`scripts/extraction/checks.py:493` · methods · confidence 0.95

```
d = max(_decimals(m_t, value_of(r.get("stats_quote")) or ""), _decimals(m_c, value_of(b.get("stats_quote")) or ""))
```

The rounding error of m_t - m_c is governed by the less precise of the two printed means (up to 0.5*10^-d_t + 0.5*10^-d_c), not the more precise one. Taking max(d_t, d_c) makes 1.5*10^-d too tight when the two arms are printed to different decimal places (e.g., m_t=10.1 at 1 decimal, m_c=10.05 at 2 decimals, ev=0.09 gives diff=0.05 and tolerance 0.015 < 0.04, causing a spurious effect_vs_means warning). In addition, the outer guard on line 456 (m_c not in (None, 0)) unnecessarily skips this mean_difference check whenever the control mean is 0 (e.g., 0 baseline errors).

**Fix:** Compute d_t and d_c separately and bound rounding error by 0.5 * 10**-d_t + 0.5 * 10**-d_c + 0.5 * 10**-d_ev (or use min(d_t, d_c) in 1.5 * 10**-d). Move the m_c != 0 guard inside the percent_change branch so mean_difference is still checked when m_c == 0.

### number_checks breaks on the first rounded match across estimates and uses banker's rounding

`scripts/extraction/claims.py:400` · bug · confidence 0.95

```
rounded = exact or next((k for x, k in vals.items() if abs(round(x, d) - v) < 1e-9), None)
```

Three issues affect the rounded check: (1) Because the loop over ests breaks as soon as exact or rounded is truthy (line 403), if an earlier mapped estimate has a coincidental rounded match (e.g. 14.3 or se=0.87) while a later mapped estimate has an exact match (14), number_checks reports 'rounded' in the wrong estimate and never checks the rest of ests for an exact match. (2) When d == 0 (integer claims like 0, 1, or 2), round(x, 0) matches any small non-effect number like p_value=0.001 to 0, se=0.52 to 1, or statistic=2.4 to 2. (3) Python's round() uses round-half-to-even, so papers that round half-up (e.g. 12.5% -> 13% or 0.25 -> 0.3) fail abs(round(x, d) - v) < 1e-9.

**Fix:** Check all mapped estimates for an exact match before falling back to a rounded match, restrict rounding comparisons to effect/level fields rather than p-values/SEs/t-statistics, and accept standard round-half-up (e.g. using decimal.Decimal with ROUND_HALF_UP or accepting either half-up or half-even).

### Coverage marked exact with zero stated numbers goes unflagged

`scripts/extraction/claims.py:480` · bug · confidence 0.95

```
s["flag"] = ("exact, but no stated number is printed in the mapped estimates" if s["coverage"] == "exact" and s["number_checks"] and not found
```

If the step-2 model labels a claim coverage='exact' even though the claim states no numbers in either the abstract or its introduction sentences (s['number_checks'] is empty), the condition s['number_checks'] and not found evaluates to False and s['flag'] is None. This silently allows a direct violation of the 'exact' definition ('a number the claim states is printed in one of the supporting estimates').

**Fix:** Flag any exact claim with no matched numbers regardless of whether s['number_checks'] is non-empty (e.g. if s['coverage'] == 'exact' and not found, distinguishing 'no number stated' from 'no stated number printed').

### Prompt option check is neutralized by bare substring matching across the whole file

`scripts/extraction/codebook.py:240` · bug · confidence 0.95

```
missing = [o["code"] for o in v["options"] if f"`{o['code']}`" not in txt and o["code"] not in txt]
```

In check(), o["code"] not in txt already implies f"`{o['code']}`" not in txt, so the backtick check is a no-op. Searching for bare o["code"] anywhere in extract.md lets missing option codes pass whenever the character sequence appears anywhere in prose, inside another word (e.g. "ai" inside "main"), or under a different variable (e.g. "other", "none", "low", "high", "field").

**Fix:** Drop the bare substring fallback and check for the backtick-delimited code (f"`{o['code']}`" not in txt), ideally scoped to each variable's section of the prompt.

### labels_checks does not validate that model_only_keep names an existing task, arm, or outcome

`scripts/extraction/coder_checks.py:159` · bug · confidence 0.95

```
if not (ct and co):
```

Unlike mt == "matched" (lines 152-156), the mt == "model_only_keep" branch (lines 158-162) only checks truthiness of ct and co and never checks that ct is in arms_of, co is in outs_of.get(ct, set()), or ca (when given) is in arms_of[ct]. A typo such as coder_outcome="O9" passes with zero fails (allowing --mark-done), records the nonexistent (ct, co) in pointed, and leaves the actual added outcome flagged as coder_unit_unmatched.

**Fix:** Validate ct in arms_of, co in outs_of.get(ct, set()), and (if ca is required or given) ca in arms_of[ct], emitting match_unit_mismatch on failure and skipping pointed.add((ct, co)).

### accepted set is never checked against by_est, allowing rejected model estimates to remain in results

`scripts/extraction/coder_checks.py:187` · bug · confidence 0.95

```
accepted = set()
```

values_checks initializes accepted on line 187 and populates it on line 198 (accepted.add(eid)), but never reads it. If a coder copies a model estimate into results (carrying estimate = eid) and then sets its verdict to wrong, duplicate, or not_an_estimate without deleting the copied row, no failure or warning is raised and the rejected estimate remains in the record and can be marked done.

**Fix:** After the verdicts loop, check every (eid_key, locs) in by_est.items() where eid_key not in accepted and emit a fail issue (e.g., rejected_estimate_in_results) pointing to those result rows.

### Page-number regex in values_checks is case-sensitive, misparses non-page tokens, and runs number_on_page when page is None

`scripts/extraction/coder_checks.py:227` · bug · confidence 0.95

```
m = re.search(r"\bp(?:age|\.)?\s*(\d+)", src)
```

Three defects occur on lines 227-232 when checking coder-added rows: (1) the regex is case-sensitive, so sources like "Table 2, Page 7" or "P. 7" fail to match and set page = None; (2) making (?:age|\.) optional causes \bp\s*(\d+) to match tokens like "p. 0.05" or "p 0.05" (yielding page = 0) and "p1" (yielding page = 1); (3) when page is None (including valid sources citing only a table/column per line 223), lines 229-232 still call C.number_on_page(x, None, pages) and warn "not found on the cited page" (or fail if number_on_page does not accept None).

**Fix:** Use a case-insensitive regex that requires an explicit page indicator and rejects decimals, e.g. re.search(r"\b(?:pages?|pp?\.)\s*(\d+)(?!\.\d)", src, re.I), and skip the C.number_on_page loop when page is None.

### judgment_checks counts dropped arms and outcomes in screening checks and skips val() unwrapping

`scripts/extraction/coder_checks.py:281` · bug · confidence 0.95

```
if arms and study.get("screen_ai_treatment") == "true" and not any(VP.arm_side(r.get("category")) == ("ref", c) for r in arms for c in NO_AI):
```

Lines 280-285 check screening criteria 1 and 2 against all rows in j_arms and j_outcomes without excluding rows the coder dropped (verdict not in (None, "", "ok"), as defined on line 258). If a coder drops the model's only no-AI reference arm or only performance outcome while leaving its category filled and marking the screening cell true, the tension is silently suppressed; conversely, if all rows are dropped, arms/outs is still truthy and triggers a spurious warning. In addition, lines 281 and 284 compare study.get(...) directly to "true" without val(...), unlike line 253 (via empty()) and labels_checks line 126, so wrapped study cell dicts would silently disable both checks.

**Fix:** Filter arms and outs to kept rows (r.get("verdict") in (None, "", "ok")) before the checks, and unwrap study values with val(study.get("screen_ai_treatment")) and val(study.get("screen_work_outcome")).

### run() appends to done.csv and coder_checks.csv without deduplication on repeated runs

`scripts/extraction/coder_checks.py:375` · data-safety · confidence 0.95

```
with DONE.open("a", newline="", encoding="utf-8") as fh:
```

Running the documented batch command (--all --mark-done) more than once unconditionally appends duplicate (record_id, coder, workflow) rows to labeling/metalens/done.csv and re-appends every issue (including kind="data" evaluation observations) to labeling/metalens/coder_checks.csv (lines 366-371). Furthermore, if a previously clean paper is later edited and acquires a fail, its old row remains in done.csv.

**Fix:** For done.csv, read existing rows and skip appending if (rid, coder, wf) is already present (or remove it when n_fail > 0). For coder_checks.csv, either replace existing rows for (rid, coder, wf) or ensure downstream readers explicitly take only the latest checked_at snapshot.

### CLI file glob matches unintended coders sharing a prefix and globs None when flags are omitted

`scripts/extraction/coder_checks.py:441` · bug · confidence 0.95

```
files = sorted(CORRECTIONS.glob("*.json")) if a.all else sorted(CORRECTIONS.glob(f"{a.rid}.{a.coder}*.json"))
```

When --rid R1 --coder coder1 is passed and labeling/corrections/ contains both R1.coder1.labels.json and R1.coder10.labels.json, the pattern f"{a.rid}.{a.coder}*.json" matches coder10's files as well, checking and (with --mark-done) marking another coder's paper done. If --all is not set and either --rid or --coder is omitted, the glob silently searches for "None" in the filename.

**Fix:** Require either --all or --rid (and --coder, or wildcard coder when omitted), and match exact stem segments (e.g. f.stem.split(".")[:2] == [a.rid, a.coder]) rather than an unseparated prefix glob.

### Even run counts above 2 break ties toward "yes", contradicting the conservative tie-breaking rule

`scripts/extraction/complexity.py:75` · bug · confidence 0.95

```
final = {f: ("yes" if yes[f] * 2 >= len(runs_out) + (len(runs_out) % 2) else "no") for f, _ in T.SCORE}
```

For any even len(runs_out) = N, N % 2 is 0, so the condition reduces to yes[f] * 2 >= N, which evaluates to True on a 50/50 split (e.g. 2 yes, 2 no with --runs 4). Lines 77-78 only override len(runs_out) == 2 to break ties conservatively to "no", leaving --runs 4, 6, ... resolving split dimensions to "yes" and inflating complex classifications.

**Fix:** Replace lines 75-78 with strict majority yes[f] * 2 > len(runs_out), which breaks ties conservatively to "no" for all even run counts including 2 and preserves majority voting for odd counts.

### Missing, invalid or capitalized scores silently become "no" and are reported as agree=True

`scripts/extraction/complexity.py:80` · bug · confidence 0.95

```
"agree": {f: (yes[f] in (0, len(runs_out))) for f, _ in T.SCORE},
```

Line 74 counts yes via exact match r[f]["score"] == "yes", treating None (from a missing field or failed/empty call), capitalized "Yes", or any unexpected string as "no". Line 80 then defines agreement purely as yes[f] in (0, len(runs_out)), so a run returning None paired with "no", two None responses, or "Yes" paired with "no" all produce yes[f] == 0, final[f] = "no", and agree[f] = True.

**Fix:** Normalize each score with str(s or "").strip().lower(), check membership in ("yes", "no"), exclude invalid/missing runs from "no" counts, and mark agree[f] True only when all runs return the same valid "yes" or "no" value.

### run_agreement equates absent cells of missed rows with present None cells, inflating agreement scores

`scripts/extraction/extract.py:217` · methods · confidence 0.95

```
agree = sum(1 for p in paths for j in range(len(runs)) if j != i and _same(cells[i].get(p), cells[j].get(p)))
```

cells[i].get(p) returns None both when a run extracted a row with field p set to None (which is true for most numeric fields on any given row, such as mean/sd on a contrast row or effect_value/se/ci/p on an arm-stats row) and when a run missed that task, arm, or row entirely. Thus _same(cells[i].get(p), cells[j].get(p)) counts every None cell of a missed row as agreement (_same(None, None) is True). In 2-run extraction this artificially inflates min(scores) and can prevent the 3rd tie-breaker run from triggering when one run missed entire rows; in line 220 it also inflates per_cell.

**Fix:** Use a distinct sentinel _MISSING = object() in cells[i].get(p, _MISSING) so a missing cell never matches a present None cell.

### pool_runs drops empty rows after building per_cell and alternatives, leaving orphan cell warnings and skewed counts

`scripts/extraction/extract.py:389` · bug · confidence 0.95

```
t["results"] = [r for r in t.get("results") or []
```

per_cell and alternatives are populated at lines 365-387 before rows with no numeric values or cited items are dropped at lines 388-390, and neither dict is pruned against the recomputed cells_p at line 391. extract_from_passages then emits runs_disagree warnings for deleted rows and includes their cells in cells_disagree and cells_total.

**Fix:** After recomputing units_p, cells_p = _refs(pooled) at line 391, filter per_cell and alternatives to keys present in cells_p.

### extract_from_passages skips title_match verification and hardcodes title_match to 1.0

`scripts/extraction/extract.py:448` · inconsistency · confidence 0.95

```
"title_match": 1.0, "usage": usage, "runs": len(runs), "run_scores": [round(x, 3) for x in scores],
```

extract_paper checks title_match(title, raw) < TITLE_MATCH (lines 111-114) and appends a severity='fail' title_mismatch issue that triggers human_review when the PDF does not match the record's title. extract_from_passages discards raw at line 407, never runs title_match, never appends a title_mismatch issue, and writes a fabricated title_match of 1.0 to labeling/model/<rid>.json and extractions.csv, allowing wrong-PDF extractions to bypass human review.

**Fix:** Retain raw from load_text(rid) (returning status='no_text' if raw is None), compute tm = title_match(title, raw), append the title_mismatch fail issue when tm < TITLE_MATCH, and store round(tm, 2).

### fixes.status checks raw JSON text for marker(f), misreporting status on escaped characters or shared markers

`scripts/extraction/fixes.py:111` · bug · confidence 0.95

```
applied = p.exists() and marker(f) in p.read_text(encoding="utf-8")
```

status() looks for the raw string marker(f) inside the serialized JSON file text rather than in the target row's parsed result_notes. If f['why'] contains characters escaped by json.dumps (such as double quotes or backslashes), status() reports an already-applied fix as pending. Conversely, if two row fixes for the same rid share the same 'at' and 'why' (e.g., two rows corrected from the same table on the same date), applying one makes status() report the other as applied even if it is still pending or unmatched; and if two such fixes target the same row, apply_row at line 61 skips the second as 'already'.

**Fix:** Parse record.json in status() and check the matching row's result_notes directly, and include a distinguishing identifier (such as estimate_id and a short hash of f.get('set')) in marker(f).

### APPENDIX regex applies re.I to single-letter codes, misclassifying main-text sources as appendix

`scripts/extraction/headlines.py:39` · bug · confidence 0.95

```
APPENDIX = re.compile(r"appendix|\b[A-Z]\d{1,2}\b|supplement|online", re.I)
```

Because re.I is applied to the entire pattern, \b[A-Z]\d{1,2}\b matches any single upper- or lowercase letter followed by 1-2 digits anywhere in the source string. Main-text sources containing tokens such as p12 (page), T1 (task/treatment 1), H1 (hypothesis 1), M1 (model 1), Q1 (quarter/question 1), E1 (experiment 1), F1 (F1 score), or o1/o3 (model names) are penalized as appendix exhibits during headline tie-breaking (line 139), which can choose the wrong headline estimate.

**Fix:** Scope case-insensitivity to the words only and require an exhibit prefix before the letter-number code, e.g. re.compile(r"(?i:appendix|supplement|online)|\b(?:Table|Tab\.?|Figure|Fig\.?|Panel|Exhibit)\s+[A-Z]\d{1,2}\b").

### composites() marks all outcomes as composite when no non-composite outcome exists

`scripts/extraction/headlines.py:208` · bug · confidence 0.95

```
return out
```

The docstrings of `composites()` and the module specify that the composite tier applies when a unit has a composite measure beside other (non-composite) measures. Because `composites()` only checks `len(oids) < 2` and never checks `len(out) == len(oids)`, a unit where every outcome matches `COMPOSITE` (for example two outcomes both containing 'overall' or whose `how_measured` both say 'average of two raters') gets `comp == oids`. The composite tier filters nothing, yet `unit["tier"]["composite"]` is set to True, `unit["composite"]` becomes a list of all outcomes, and `unit["rule"]` is reported as "composite" instead of "order".

**Fix:** Change line 83 to `return out if len(out) < len(oids) else set()`.

### cached_call retry loop resets short flag, double-applies on_truncated, and doubles API calls

`scripts/extraction/llm.py:110` · bug · confidence 0.95

```
user = on_truncated(user)
```

Inside `for _ in range(tries_bad):`, overwriting `user = on_truncated(user)` after a truncated response interacts badly with the outer loop. If the shortened call fails with bad_json or no_text, the next iteration resets `short = False` (line 92) and retries with the already-shortened `user`, recording `short: False` in the cache if it succeeds. If the shortened call also returns `truncated`, the next iteration makes a third 48k-token call on the already-shortened prompt, calls `on_truncated(user)` a second time, and makes a fourth call, violating the docstring ('retried once with on_truncated(user)') and multiplying token spend.

**Fix:** Track `short = False` outside the loop so it is never reset after `on_truncated` runs, and break immediately if a call returns `truncated` when `short` is already True (or when `on_truncated` is None).

### Chunked matching passes already-paired A estimands to later chunks and drops rejected B classifications

`scripts/extraction/match_runs.py:138` · bug · confidence 0.95

```
users = [user_text(title, P, R, A, Bc) for Bc in chunks]
```

When `len(B) > CHUNK` (60), every chunk of B is sent with the full list A. If chunk 1 pairs `a1` with `b1` and chunk 2 independently pairs the same `a1` with `b2`, chunk 2 omits `b2` from `b_unpaired`. `validate()` then rejects `(a1, b2)` because `a1` is already in `used_a`, finds no entry for `b2` in `reasons`, and assigns `reason: "other", why: "not given"` (lines 117-120). Thus `b2` loses both any chance to match another remaining A estimand and any `not_in_primary` classification needed to route it to coders via `run_only_candidates`.

**Fix:** Process chunks sequentially, removing A estimands already paired in earlier chunks from A before constructing the next chunk's prompt (or re-evaluating rejected B estimands against the remaining unpaired A estimands).

### Cache key in match() omits MODEL and SCHEMA

`scripts/extraction/match_runs.py:150` · data-safety · confidence 0.95

```
key = f"match:{run}:{h8(SYSTEM + user)}"
```

The cache file labeling/llm/match_runs/<rid>.jsonl is shared across models and schema revisions, and `key` only includes `run` and a hash of `SYSTEM + user`. If `MODEL` (which follows `L.MODEL`) or `SCHEMA` changes, `L.cached_call` silently returns the cached response from the old model or schema while `match()` writes the new `MODEL` name into match.json and prices the old token counts at the new model's rate.

**Fix:** Include `MODEL` and a canonical JSON serialization of `SCHEMA` in the cache key hash, e.g. `h8(MODEL + json.dumps(SCHEMA, sort_keys=True) + SYSTEM + user)`.

### Fallback quote list in import_file drops stats_quote and can mismatch quote and page

`scripts/extraction/metalens.py:692` · bug · confidence 0.95

```
parts = r.get("_quote_parts") or [(r.get("effect_quote") or r.get("stats_quote"), r.get("effect_page") or r.get("stats_page"))]
```

In both the primary estimates loop (line 692) and the second-reading candidates loop (line 730), when _quote_parts is absent or empty, 'r.get("effect_quote") or r.get("stats_quote")' drops stats_quote whenever effect_quote is present (inconsistent with split_items() at line 520, which keeps both). Furthermore, if effect_quote is empty/None while effect_page is truthy, stats_quote is paired with effect_page instead of stats_page.

**Fix:** Use [(r.get('effect_quote'), r.get('effect_page')), (r.get('stats_quote'), r.get('stats_page'))] as the fallback in both lines 692 and 730.

### values_tasks prefills the Cartesian product of sampled task_ids and outcome_ids instead of sampled pairs

`scripts/extraction/metalens.py:744` · bug · confidence 0.95

```
tasks, quotes = values_tasks(es, sorted({u[0] for u in only_units}) if only_units else None, {u[1] for u in only_units} if only_units else None)
```

only_units is a set of (task_id, outcome_id) pairs, and both split_items() (line 506) and import_file() (line 657) filter estimands and estimates by exact (task_id, outcome_id) membership. Line 744 instead splits only_units into separate task_ids and outcome_ids sets, and values_tasks() (line 571) includes any outcome whose outcome_id is in outcome_ids for that task. If a paper has sampled units across multiple tasks (e.g. ('T1', 'O1') and ('T2', 'O2')) and T1 also has an estimand for O2, values_tasks() adds the unsampled outcome O2 to T1 with no corresponding model_estimates, misleading coders instructed to add any estimates the model missed for the listed units. In addition, 'if only_units else None' turns an empty set into None (all tasks and outcomes) rather than filtering to empty.

**Fix:** Pass only_units directly as a set of (str(task_id), str(outcome_id)) pairs to values_tasks(es, units=only_units), and when units is not None filter tasks by str(t['task_id']) in {u[0] for u in units} and outcomes by (str(t['task_id']), str(x['outcome_id'])) in units.

### write_imports blindly appends duplicate rows to unstable_cells.csv and import_blocked.csv across workflows and scratch runs

`scripts/extraction/metalens.py:995` · data-safety · confidence 0.95

```
with UNSTABLE_CELLS.open("a", newline="", encoding="utf-8") as f:
```

write_imports() appends to UNSTABLE_CELLS (lines 993-999) and IMPORT_BLOCKED (lines 988-992) on every workflow run, even when --out (scratch) is specified (contradicting the docstring that out_dir does not touch production state) and without deduplicating existing rows. Because UNSTABLE_CELLS has no workflow or timestamp column, running --labels followed by --values or re-running an import duplicates every unstable cell row in the evaluation file. In addition, UNSTABLE_CELLS.parent.mkdir(parents=True, exist_ok=True) is missing (raising FileNotFoundError if the directory does not exist and blocked is empty), and IMPORT_BLOCKED is written without a CSV header.

**Fix:** Skip writing UNSTABLE_CELLS and IMPORT_BLOCKED when scratch (out_dir is not None) is True, create UNSTABLE_CELLS.parent before writing, write a header row for IMPORT_BLOCKED, and upsert/deduplicate rows by (record_id, level, path, field) for UNSTABLE_CELLS and (record_id, workflow) for IMPORT_BLOCKED instead of blindly appending.

### onet.py --all selects folders with estimands.json without checking for record.json, crashing mid-batch

`scripts/extraction/onet.py:133` · bug · confidence 0.95

```
rids = sorted(p.name for p in SPLIT.iterdir() if (p / "estimands.json").exists()) if a.all else (a.rid or [])
```

run() reads both estimands.json (line 81) and record.json (line 82), but --all only checks for estimands.json. If any paper under labeling/split/ completed pass 1 (estimands.json) without finishing record.json, --all crashes with FileNotFoundError and aborts the remaining papers.

**Fix:** Filter on `if (p / 'estimands.json').exists() and (p / 'record.json').exists()` in line 133.

### Batch cache key omits thinking_budget

`scripts/extraction/pairwise.py:173` · data-safety · confidence 0.95

```
key = "pairs:" + hashlib.sha256((system + user).encode()).hexdigest()[:12]
```

judge() keys the cache on system + user (line 173) under pairwise_{a.model}/calls.jsonl (line 166) and passes thinking_budget=a.thinking only to B.submit() (line 195). If a batch run with one --thinking value (e.g. 0) is collected into the cache and another run is submitted with a different --thinking budget for the same model and pairs, cached_call() silently serves the old cached judgments instead of running with the new budget.

**Fix:** Include a.thinking (when set) in the cache key or cache directory name so runs with different thinking budgets cannot collide.

### --cards ignores --neutral, --ids, --skip, and --out

`scripts/extraction/pairwise.py:341` · bug · confidence 0.95

```
cs = cards(); OUT.mkdir(parents=True, exist_ok=True)
```

When --cards is passed (or neither --judge nor --fit is passed), main() unconditionally calls cards() and writes to OUT / 'cards.json' instead of using load_cards(a) and out_dir(a). Running a trial with --cards --neutral --ids ... --out trial_dir ignores the neutral cards and silently overwrites the main labeling/complexity/pairwise/cards.json.

**Fix:** Use cs = load_cards(a) and od = out_dir(a) in the --cards branch and write to od / 'cards.json'.

### best_match returns the first substring hit instead of the longest or token-bounded match

`scripts/extraction/pass_checks.py:62` · bug · confidence 0.95

```
for i, o in enumerate(opts):
        if o and (t in o or o in t) and min(len(o), len(t)) >= 3:
            return i, "substring"
```

When exact matching fails, best_match() returns the first option whose normalized text is a substring of target (or vice versa) with length >= 3. On headers like ["Model", "Model 1", "Model 2"] with target "Model 2 (controls)", index 0 ("model") matches first, resolving col_i to the row-label column instead of "Model 2". Likewise, rows ["Treatment", "Treatment × Novice"] with target "Treatment × Novice (pooled)" resolve to "Treatment", and ["Col 1", ..., "Col 10"] with "Col 10 (FE)" resolve to "Col 1". This triggers false source_cell_mismatch fails and wrong unreferenced-row/column warnings.

**Fix:** Prefer token-bounded substring matches and select the candidate with the longest match (or highest SequenceMatcher ratio) rather than returning on the first hit; in resolve_source(), also prefer header indices > 0 when matching data columns.

### spread_issues compares raw-outcome SDs against SEs on incompatible scales

`scripts/extraction/pass_checks.py:518` · methods · confidence 0.95

```
if max(sd_t, sd_c) < se * (1 - 1e-9):
```

While line 497 restricts se_vs_sd_inconsistent to effect_type == 'mean_difference', both sd_looks_like_se (line 495) and sd_below_se (line 499) compare sd_treat/sd_ref directly to se regardless of effect_type or effect_scale. When an estimate carries raw-outcome arm SDs (e.g. sd_treat=0.49, sd_ref=0.50 for a 0-1 binary outcome) alongside a percent_change SE (e.g. se=4.2 in percent), a percentage_points SE (se=2.5), a standardized_mean_difference SE, or a log_points/ratio SE, se and sd are in different units, causing false sd_below_se warnings.

**Fix:** Guard the se-against-sd comparisons (lines 491–500) so they only run when effect_type is in DIFFERENCES and effect_scale is in (None, 'outcome_units').

### stats_consistency treats any parenthesised cell in the next row as an SE and crashes on empty rows

`scripts/extraction/pass_checks.py:598` · bug · confidence 0.95

```
sib = rows[ri + 1] if ri + 1 < len(rows) and (norm(rows[ri + 1][0]).endswith("(se)") or (len(rows[ri + 1]) > ci and re.fullmatch(r"\s*\([^\)]*\)\s*", str(rows[ri + 1][ci] or "")))) else None
```

Only tables matching PAREN_SD (and not PAREN_SE) are excluded at line 578. In tables reporting t-statistics, z-statistics, or p-values in parentheses, the parenthesised cell in rows[ri + 1][ci] (even a negative t-stat like '(-2.30)' or a row explicitly labelled 'p-value' or 't-stat') is matched as an SE, producing a false fail (se_differs_from_table) or warn (se_missing_from_table). Also, if rows[ri + 1] is an empty list, rows[ri + 1][0] raises IndexError (unlike lines 508 and 588 which guard empty rows).

**Fix:** Guard rows[ri + 1] being non-empty; require rows[ri + 1][0] to be blank or an SE label before using the parenthesised-cell branch; skip when table notes state that parentheses hold t-stats, z-stats, p-values, or CIs (not only SDs); and require tv >= 0.

### scale_checks misclassifies log-ratios as raw ratios and fails negative values

`scripts/extraction/pass_checks.py:637` · bug · confidence 0.95

```
is_ratio = bool(RATIO_TYPE.search(et)) or scale == "ratio"
```

RATIO_TYPE matches \bratio\b|\brelative risk\b anywhere in effect_type or effect_type_proposed, even when the term is 'log odds ratio', 'log risk ratio', or 'log hazard ratio' or when effect_scale == 'log_points'. Such estimates are sent into the is_ratio branch: any negative log-ratio (e.g. ev = -0.35, valid since a log-ratio has null 0) triggers a fail (ratio_not_positive), and a small positive log risk ratio (e.g. ev = 0.05) sets ratio = 0.05 instead of exp(0.05), triggering a false implausible_ratio warning.

**Fix:** Exclude log-scale effects from is_ratio (require scale != 'log_points' and not re.search(r'\blog\b', et, re.I)), and route log-ratios to the math.exp(ev) ratio calculation.

### scale_checks lets 'log'/'logs' in effect_units override explicit effect_scale and skips percent scale on differences

`scripts/extraction/pass_checks.py:651` · bug · confidence 0.95

```
if scale == "log_points" or re.search(r"\blogs?\b", str(e.get("effect_units") or ""), re.I):
```

Two bugs in the DIFFERENCES branch of scale_checks: (1) re.search(r'\blogs?\b', ...) executes even when effect_scale is explicitly set to 'outcome_units', 'sd_units', or 'percentage_points', so an outcome counted in 'logs' (e.g. chat logs, work logs, error logs) is exponentiated via math.exp(ev) (e.g. ev=3 produces ratio=20.1 and a false implausible_ratio warning). (2) Line 626 only checks effect_type == 'percent_change', so a regression_coefficient, mean_difference, or difference_in_differences with effect_scale == 'percent' (a valid scale listed at line 645) never undergoes the change_below_minus_100 or implausible_ratio checks.

**Fix:** Only apply the effect_units regex fallback when scale is None (scale == 'log_points' or (scale is None and re.search(...))), and check scale == 'percent' alongside effect_type == 'percent_change' at line 626.

### LLM cache key ignores paper text and section cuts, risking stale cached passages

`scripts/extraction/passages.py:229` · data-safety · confidence 0.95

```
ans = cached_call(cache, client, "read:1", system_prompt(), user, READER_SCHEMA, model=model, max_tokens=48000)
```

Unlike extract.py (which guards cached calls with text_guard), read_paper keys its cache solely on the constant string 'read:1' inside a directory keyed by prompt_hash() and model. If a paper's PDF is replaced (e.g. after a wrong-document fix) or sections.py changes which pages/sections are kept, re-running passages.py silently returns stale passages extracted from the old text.

**Fix:** Include a hash of user (or text and title) in the cache key (e.g. f'read:1:{sha256(user)[:12]}') or call text_guard before reading from the cache.

### Bootstrap CI resamples overlapping lab/all independently and omits non-U strata

`scripts/extraction/ppi.py:205` · methods · confidence 0.95

```
data = {"lab": np.array(list(zip(u_lab, v_lab, yu_lab, yv_lab))), "all": np.array(list(zip(u_all, v_all)))}
                    def _stat(d):
                        return ppi_ratio(d["all"][:, 0], d["all"][:, 1], d["lab"][:, 0], d["lab"][:, 1], d["lab"][:, 2], d["lab"][:, 3])["theta"]
```

Two bugs affect out['ci_boot']: (1) 'lab' and 'all' are resampled independently even though 'lab' is a subset of 'all' (unlike _selftest_one_stage lines 383-388, which splits 'lab' and 'unl'), breaking their covariance; and (2) line 238 assigns out['ci_boot'] = detail['U']['ci_boot'] directly without combining with strata T/R, so whenever T or R is non-empty, ci_boot is centered on stratum U rather than the stratified out['theta'] and has unscaled width.

**Fix:** Resample the disjoint 'lab' and 'unl' arrays within U, and combine each bootstrap draw with the fixed T/R stratum contributions using the same stratum weights as out['theta'].

### Unit-level sampling with U_i/u_i expansion double-weights large papers by M_i^2

`scripts/extraction/ppi.py:285` · methods · confidence 0.95

```
w = {i: M[i] / len(sampled[i]) for i in lab}
    u_lab = np.array([w[i] * sum(model_units[i][j] for j in sampled[i]) for i in lab]); v_lab = np.array([w[i] * len(sampled[i]) for i in lab])
```

In _sim_two_stage, units are drawn uniformly across all papers (line 280), so a paper with M_i units enters lab with probability proportional to M_i. Multiplying by w[i] = M_i / u_i then scales each sampled paper's totals by another factor of M_i, weighting multi-unit papers by M_i^2 instead of M_i. This makes E[v_lab] = E[M^2]/E[M] > E[v_all], biasing the rectifier whenever the model has additive bias and biasing both classical and PPI estimates whenever effect sizes correlate with paper size. (Checking scripts/extraction/sampling_frame.py would confirm whether production unit_weights in lines 477-487 has the same mismatch against the actual sampling design.)

**Fix:** Match weights to the sampling design: use w_i = U_i / u_i only when stage 1 samples papers with equal probability and stage 2 samples u_i units within each selected paper; if units are sampled directly with equal probability across all papers, use weight 1 per sampled unit (or inverse paper inclusion probability 1/pi_i for paper-level totals).

### Fallback shallow copy of results causes in-place _w mutation to corrupt model_rows

`scripts/extraction/ppi.py:535` · bug · confidence 0.95

```
model_rows = load_rows(DATASET / "results_model.csv") if (DATASET / "results_model.csv").exists() else [r for r in results]
```

When results_model.csv does not exist, [r for r in results] shares the exact same row dicts with results and human_rows. Lines 540-541 then mutate r['_w'] = w.get(r['record_id'], 1.0) on human_rows, silently applying expansion weights U_i/u_i to verified rows inside model_rows while leaving unverified rows of the same paper at weight 1.0, distorting m_agg and model_only (in addition to substituting human-corrected rows for model predictions).

**Fix:** Copy each dict ([dict(r) for r in results]) — or better, fail fast when results_model.csv is missing since PPI requires separate unedited model predictions.

### Docstring and stderr claim --activity supplies study corrections, but read_activity never populates h_study

`scripts/extraction/pull.py:388` · inconsistency · confidence 0.95

```
print(f"   {no_study} papers came from a dataset export, which carries no study-level fields: study "
```

Both the module docstring (lines 25-27) and the stderr warning (lines 388-389) state that study-level fields missing from a dataset export can be obtained from 'the release export or an activity file'. However, read_activity (lines 311-323) only records {actor, at} metadata without field values, and acts is only used on lines 365-368 to annotate already-computed diffs (which omit all study fields when h_study is None). Users supplying --activity as instructed still lose all study-level corrections.

**Fix:** Either reconstruct study-level field values from the activity feed's change records when h_study is None, or update the docstring and stderr warning to state that a release export is required for study-level fields.

### Non-interactive invocation without --yes bypasses confirmation and runs paid LLM calls

`scripts/extraction/relabel.py:174` · data-safety · confidence 0.95

```
if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
```

When relabel.py is run with stdin redirected or from a non-interactive script/scheduler without passing --yes, sys.stdin.isatty() is False, so the guard evaluates to False and the script proceeds to execute LLM API calls across all papers without confirmation (contrary to ref_means.py lines 154-155, which aborts unless --yes is passed).

**Fix:** Require --yes when stdin is not a TTY: if not a.yes and (not sys.stdin.isatty() or input('proceed? [y/N] ').strip().lower() != 'y'): return 1.

### Sentinel -1 for unknown sample_size triggers spurious duplicate signal

`scripts/extraction/same_study_check.py:84` · bug · confidence 0.95

```
if a["n"] and b["n"] and a["n"] == b["n"]:
```

Unlike `n_arm` on line 64 (which requires `n > 0`), `features()` stores `val(st.get("sample_size"))` unfiltered on line 73. In extracted records, `-1` is the sentinel for an unstated sample size (see `route.py` lines 7, 46, and 153). Because `-1` is truthy in Python, any two papers with `sample_size == -1` satisfy line 84 and receive a false `sample -1` signal.

**Fix:** Normalize `n` in `features()` to `int(n)` only when `isinstance(n, (int, float)) and not isinstance(n, bool) and n > 0`, else `None`.

### Vendor-affiliation detector runs on body_lines(), missing affiliations and funding while flagging the Introduction

`scripts/extraction/sentences.py:136` · bug · confidence 0.95

```
if name == "vendor" and not (page == first or VENDOR_CONTEXT.search(s)):
```

checks() reads only body_lines(raw) (line 114), which strips both the front matter (title, authors, affiliations, abstract before the first recognised heading, or all of page 1) and the references block (which in sections.py line 29 includes acknowledgments, funding, declarations, conflicts of interest, and disclosures). Those stripped sections are where author affiliations and vendor funding statements live. Meanwhile, first = min(pages) becomes the first body page (typically page 2, Introduction), so page == first flags ordinary background mentions of OpenAI, Microsoft, Google, or GitHub in the Introduction with the false note 'names an AI provider in a funding or affiliation line', while missing true vendor affiliations and funding disclosures.

**Fix:** Run the vendor detector over the full raw pages (or specifically page 1 front matter plus funding/acknowledgments/disclosures sections) rather than body_lines(), and compare page == 1 for title-page affiliations.

### without_abstract fails to drop abstract lines prefixed with 'Abstract' or shorter than 12 chars

`scripts/extraction/split.py:82` · bug · confidence 0.95

```
own = lambda l: len(norm(l)) >= 12 and norm(l) in an
```

When the PDF's first abstract line starts with a label on the same line (e.g., "Abstract: We study the effect of..."), head matches that line i, but norm(l) starts with "abstract" which is not in an = norm(abstract), so own(l) is False and line i is kept. Likewise, a short trailing line of the abstract (under 12 alphanumeric characters, e.g., "workplace."), a final line carrying trailing text like "Keywords:", or any line whose wording differs slightly from the pool's abstract metadata fails own(l) and leaks into the text sent to all four passes while without_abstract reports True.

**Fix:** Strip a leading "Abstract" label before testing norm(l) in an on line i (or drop the substring from head onward), drop matched boundary lines i and j even when short or carrying a prefix/suffix, and relax the length threshold on interior lines adjacent to matched abstract lines.

### Broken None guard in sign_vs_text filter: (re.match(...) or [None]) is always truthy

`scripts/extraction/split.py:1216` · bug · confidence 0.95

```
issues = [i for i in issues if not (i["code"] == "sign_vs_text" and (re.match(r"estimates\[([^\]]+)\]", i["path"]) or [None])
```

In Python, [None] is a non-empty list and therefore always truthy. If any issue with code == "sign_vs_text" has a path that does not match r"estimates\[([^\]]+)\]", the expression (re.match(...) or [None]) still evaluates as True and Python proceeds to evaluate re.match(...).group(1) on None on line 1175, crashing finish() with AttributeError.

**Fix:** Remove or [None] and bind the match object safely, e.g., not (i["code"] == "sign_vs_text" and (m := re.match(r"estimates\[([^\]]+)\]", i["path"])) and m.group(1) in corrected).

### unsettled() and main() unconditionally prepend "r2" even when a paper has no r2 run, raising FileNotFoundError

`scripts/extraction/stability.py:566` · bug · confidence 0.95

```
runs = ["r2"] + [r for r in runs_of(rid) if r != "r2"]
```

unsettled() loops over every paper with record.json and unconditionally prepends "r2" to runs_of(rid). If any paper has an extra run other than r2 (e.g., runs_of(rid) == ["r3"] or ["r3", "r4"]), runs becomes ["r2", "r3", ...], passes `len(runs) < 2`, and crashes in load(rid, "r2") with FileNotFoundError. The same unconditional `[a.run] + ...` pattern appears in main() on line 623 when called with --rid.

**Fix:** Only place "r2" (or a.run) first if it is actually in runs_of(rid): `have = runs_of(rid); runs = (["r2"] if "r2" in have else []) + [r for r in have if r != "r2"]`.

### Unsorted 60-item chunking invalidates cache on any shift and splits embedded newlines

`scripts/extraction/subgroups.py:103` · data-safety · confidence 0.95

```
key = "map:" + hashlib.sha256((SYSTEM + user).encode()).hexdigest()[:12]
```

Contrary to the docstring ('keyed by the string'), todo is kept in results.json row order and batched into 60-string chunks joined with newlines, with the cache keyed by the chunk hash. Adding or removing one subgroup string shifts every subsequent chunk boundary and misses the cache for all later chunks, causing unnecessary model calls. In addition, if any subgroup string contains an internal newline, joining with newlines splits it across two lines so the model returns fragments that fail 'it["string"] in counts' (line 106), silently leaving the string unmapped.

**Fix:** Sort todo deterministically, pass each batch as a JSON array (so internal newlines cannot split entries), and store cached results keyed per individual string (plus a hash of SYSTEM) so cache hits do not depend on batch boundaries.

### Removed subgroup strings retain stale non-zero row counts in subgroups.json

`scripts/extraction/subgroups.py:119` · data-safety · confidence 0.95

```
done[s]["rows"] = n
```

done is loaded from the existing labeling/taxonomy/subgroups.json (line 85) and written back in full (line 119), but lines 114-116 only update done[s]['rows'] for strings present in the current release's counts. Any subgroup string from an earlier release that was renamed or removed keeps its old non-zero 'rows' count in subgroups.json, skewing totals for any downstream script or taxonomy view that reads rows without intersecting against the current release.

**Fix:** Set done[s]['rows'] = counts.get(s, 0) for every key s in done before writing subgroups.json.

### Confirmation prompt is bypassed when cache files exist but lack the current rec_hash key

`scripts/extraction/summarize.py:170` · data-safety · confidence 0.95

```
fresh = [rid for rid in todo if not (sdir / f"{rid}.jsonl").exists()] if sdir.exists() else todo
    print(f"{len(todo)} records, {len(fresh)} to call (about 25k input and 2k output tokens each)")
    if fresh and not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
```

fresh checks only whether sdir / f"{rid}.jsonl" exists, not whether that cache file contains the current key summary:1:{rec_hash}. After papers are re-extracted (changing rec_hash while leaving the old .jsonl files in place), fresh is empty, the script prints "0 to call", skips the confirmation prompt, and makes unconfirmed API calls for every updated paper.

**Fix:** Check whether the current cache key for each record is present in Cache(sdir / f"{rid}.jsonl") when computing fresh, or always ask for confirmation when todo is non-empty.

### Running with a subset --groups deletes synthesis markdown files for all other dimensions

`scripts/extraction/synthesize.py:178` · data-safety · confidence 0.95

```
for p in OUT.glob("*.md"):                      # drafts of groups that no longer exist
        if p.name != "index.md" and p.name not in written:
            p.unlink()
```

When --groups is passed a subset of dimensions (e.g. --groups task_label), written contains only files for that subset. This loop deletes every .md file belonging to all other dimensions in labeling/synthesis/ and overwrites index.md without them.

**Fix:** Only unlink files whose dimension prefix (p.name.split("__", 1)[0]) is in the requested a.groups set, and rebuild index.md from all markdown files remaining in OUT.

### _effective_options() ignores mirror_of when applying taxonomy amendments

`scripts/extraction/taxonomy.py:952` · bug · confidence 0.95

```
adds = [a for a in amendments if a.get("action") == "add" and a.get("field") == v["field"]]
```

Outcome-level fields created by _mirror() (such as outcome_finding mirroring finding_type and outcome_measure_kind mirroring measure_kind) are meant to have the same options and definitions as their result-level counterparts, and line 968 already resolves `v.get('mirror_of') or v['field']` when applying NICE wording. Because line 952 matches amendments only on `v['field']` (and _redefine() on line 1087 similarly checks only `REDEFINED.get(w['field'])`), any category added to finding_type or measure_kind in labeling/taxonomy/amendments.jsonl is missing from outcome_finding (which coders actively use in the define stage) and outcome_measure_kind.

**Fix:** Match amendments against `v.get("mirror_of") or v["field"]` on line 952, and look up `REDEFINED.get(w.get("mirror_of") or w["field"])` on line 1087.

### manuscript_rows() emits internal evidence_items table as 'free text'

`scripts/extraction/taxonomy.py:1229` · bug · confidence 0.95

```
if v["filled"] in ("human", "summary") and v["level"] != "outcome" or v["field"] in ("exclusion_reason", "study_notes", "task_notes",
```

manuscript_rows() skips internal code-filled tables (model_estimands, model_estimates, estimate) when generating the manuscript's variables table, but omits evidence_items (line 451, type='table', filled='code', commented 'never a cell'). As a result, evidence_items falls through to the final else branch and is emitted as ('study', 'Evidence items', 'free text') in the published variables table.

**Fix:** Add "evidence_items" to the excluded field tuple in manuscript_rows() (and remove the non-existent "exclusion_reason").

### propose() accepts 'other' as a mapping or candidate code, permanently hiding those terms from future batches

`scripts/extraction/taxonomy_update.py:191` · bug · confidence 0.95

```
ans["mappings"] = [m for m in ans.get("mappings") or [] if m["field"] in fields and m["code"] in T.options(m["field"])]
```

T.options(field) includes 'other' (explicitly skipped in user_text() on line 145). Neither line 191 (mappings) nor line 190 (candidates) rejects code == 'other'. If the model returns a mapping or candidate with code='other', accept() treats 'other' as an existing category, appends a mapping from term to 'other' in mapping.csv, and logs a merge amendment; line 176 then permanently excludes that term from all future batches as already mapped.

**Fix:** Require m['code'] != 'other' on line 191 and c['code'] != 'other' on line 190, and reject code == 'other' in accept().

### accept() writes duplicate within-batch mappings and duplicates merge amendments on re-run

`scripts/extraction/taxonomy_update.py:232` · data-safety · confidence 0.95

```
new = [m for m in mappings if (m["field"], norm_s(m["term"])) not in existing]
```

accept() filters new mappings only against pre-existing rows in mapping.csv, not against earlier items in the same batch, so two proposals normalizing to the same (field, norm_s(term)) (e.g., differing only in case/whitespace or appearing in both a candidate and a mapping) are both written as duplicate rows to mapping.csv. Additionally, accept() neither checks d.get('accepted_at') nor checks existing before appending 'merge' entries to amendments.jsonl (lines 225-231), so re-running --accept on an accepted proposals file appends duplicate merge amendments to amendments.jsonl.

**Fix:** Refuse to re-accept when d.get('accepted_at') is already set; maintain a seen = set(existing) set while filtering mappings so duplicate normalized (field, term) pairs within a batch are skipped; and skip appending 'merge' amendments for terms already present in existing or seen.

### ev() raises ValueError on non-integer page values guarded elsewhere by _int()

`scripts/extraction/validation_imports.py:127` · bug · confidence 0.95

```
evidence.append({"snippet": " ".join(str(snippet).split()), "page": actual_page(snippet, int(page or 0), pages), "source": source, "field": path})
```

The module defines _int(x) (lines 523-527) to tolerate non-integer page values such as '3-4' or 'A1', and uses _int() on lines 619, 636, and 665. Immediately afterward (for example lines 621 and 667), the same raw page value is passed to ev(), which executes bare int(page or 0) and crashes with ValueError whenever page is a non-integer string.

**Fix:** Move _int() above ev() and replace int(page or 0) with _int(page) or 0 inside ev().

### cited_exhibits merges same-id exhibits so check_file attaches the wrong exhibit transcription

`scripts/extraction/validation_imports.py:330` · bug · confidence 0.95

```
groups.setdefault(r["table"]["id"], (r["kind"], r["table"], []))[2].append((e, r))
```

Unlike cited_by_table, cited_exhibits groups estimates by r['table']['id']. When a paper has two exhibits sharing an id (such as main-text Table 1 and appendix Table 1), estimates from both are merged under the first exhibit. check_file then renders cells from both exhibits in x_cells while attaching only the first exhibit's transcription in evidence_items and header in x_exhibit, and undercounts n_cited_exhibits.

**Fix:** Key cited_exhibits by id(r['table']) (or reuse cited_by_table) with a stable disambiguated key for pick_exhibit and log_check.

### collect_flags reports the wrong extracted value for reference-row or non-contrast-field issues

`scripts/extraction/validation_imports.py:463` · bug · confidence 0.95

```
fld = m_.group(1) if m_ and m_.group(1) in r else (field if field in r else "effect_value")
```

When an issue message names a field and value such as 'sd = 1.6 does not appear...' (for example from the reference row of an estimate), r is the contrast row from contrast_rows(rec). If the named field is absent from r, fld falls back to 'effect_value' and extracted takes the contrast's non-None effect_value instead of m_.group(2). If the named field is present on r (such as treatment-arm sd = 2.4), r.get(fld) returns the treatment arm's value rather than the flagged value 1.6 from the message, so the fallback on lines 465-466 is never reached.

**Fix:** When m_ matches a 'field = value' prefix in msg, use m_.group(2) directly as extracted (or only fall back to r.get(fld) when m_ is None).

### task_type omitted from coder-coder category agreement

`scripts/extraction/validation_report.py:204` · inconsistency · confidence 0.95

```
for name, idc, col in (("j_tasks", "task", "category"), ("j_arms", "arm", "category"), ("j_outcomes", "outcome", "category")):
```

Validation preset v5 added the task_type column to j_tasks (validation_presets.py lines 34, 152), and lines 124-125 of validation_report.py added coder-model agreement for task_type, but the coder-coder loop on line 168 still checks only category and never reports inter-coder agreement on task_type.

**Fix:** Add ("j_tasks", "task", "task_type") to the tuple in the coder-coder loop on line 168.

### Stale search result files and PDFs survive rebuilds in final/data/

`scripts/final/build.py:375` · data-safety · confidence 0.95

```
copy(f, SR / "results" / f.name)
```

Unlike build_src(), which removes final/src before rebuilding (line 139) so stale copies do not survive renames, build_data() never clears final/data/search/results/, final/data/search/manual/, or final/data/pdfs/. When a source gains a newer search run with a different timestamped filename, the old JSON stays in final/data/search/results/ alongside the new one, contradicting data/search/README.md ('One result file per source for the primary T1 search'). Likewise, if a record is dropped from kept_t1() or a manual export is replaced, the removed PDF or export file remains in final/data/.

**Fix:** Delete final/data/search/results and final/data/search/manual before copying the current run's files, and when with_pdfs is True, remove any *.pdf in final/data/pdfs whose record_id is not in the current kept_t1() set.

### Unclassified papers are reported as '0 Complex' and partial classification hides pending tasks

`scripts/overview.py:172` · bug · confidence 0.95

```
mix = f"{nC} Complex" if not nS else f"{nS} Simple" if not nC else f"{nC}C / {nS}S"
```

Lines 94-104 explicitly support workspaces whose tasks.json is missing or unreadable (setting task label and yes_count to None), but when all tasks of a paper have label=None, both nC and nS are 0, so 'not nS' is True and mix evaluates to '0 Complex' instead of unclassified/pending. If a paper has 1 Complex task and 1 unclassified task, mix prints '1 Complex' while the Tasks column prints 2. Line 188 also renders unclassified tasks as '(None/4) **None**'.

**Fix:** Track nU = len(labels) - nC - nS; display '—' or f'{nU} pending' when nC == 0 and nS == 0, append the pending count when nU > 0, and render None yes_count/label on line 188 as '?' and 'unclassified'.

### t1_n exact-match row is appended to the raw-labels table instead of the primary table when labels_long_raw.csv exists

`scripts/screening/adjudicate.py:196` · bug · confidence 0.95

```
lines.append(f"| t1_n (exact match) | {len(t1)} | {n_same / len(t1):.2f} | - | - |")
```

In agreement_report, lines 176-192 append a second table ('Raw labels, before the stop rule') whenever labels_long_raw.csv exists, and lines 193-196 append the t1_n exact-match row afterwards. As a result, when labels_long_raw.csv is present, t1_n (which is computed from the post-stop-rule sheets ra and rb, not from lab) is omitted from the primary table and inserted into the 'Raw labels, before the stop rule' table.

**Fix:** Move lines 193-196 immediately after the primary criterion loop (after line 174), before checking raw.exists().

### Importing adjudication JSON resurrects prefilled criteria that were explicitly cleared

`scripts/screening/adjudicate_ui.py:207` · data-safety · confidence 0.95

```
$('#imp').addEventListener('change',e=>{const f=e.target.files[0];if(!f)return;f.text().then(t=>{const d=JSON.parse(t);let n=0;for(const row of (d.records||[])){const cur=stored(row.record_id);if(row.last_changed&&(!cur.last_changed||row.last_changed>cur.last_changed)){const st=blank();for(const c of CRIT)if(row[c.name])st.final[c.name]=row[c.name];for(const c of CRIT)if(row['reason_'+c.name])st.r
```

In the UI (line 190), clicking '-' on a prefilled criterion stores cur.final[c] = '' so Object.assign({}, prefill(r), st.final) suppresses the prefill. On JSON export (line 200), cleared criteria are written as ''. When that JSON is imported into another session, 'if(row[c.name])' skips '', leaving st.final[c.name] undefined, so finals(r, st) silently restores the cleared prefilled label.

**Fix:** Look up the record object rec for row.record_id during import and, for each criterion c in crits(rec), if row[c.name] is empty and prefill(rec)[c.name] is non-empty, set st.final[c.name] = '' so the override survives round-tripping.

### Rule-1 overrides are misrecorded as 'accept (silence)' and unrecognized choices silently fall back

`scripts/screening/batch_reference.py:143` · bug · confidence 0.95

```
r["decision"], r["decision_cells"], r["decision_note"] = choice or "accept (silence)", cells, note
```

When a record on the review page has no decision (choice == '') and rule 1 overrides a suggested exclusion with merged (lines 120-122), line 143 writes r['decision'] = 'accept (silence)' into the review CSV even though the suggestion was rejected, not accepted. In addition, if choice in the decisions CSV is an unrecognized value (such as a typo like 'Accept' or a coder name missing from have), lines 110-118 do not match and execution falls silently into elif r: (line 119), using the suggestion or rule-1 merge while writing the invalid choice string into r['decision'].

**Fix:** Record a distinct decision label (such as 'rule 1 (silence)') when lines 120-122 trigger, and guard line 119 with 'elif r and not choice:', adding an explicit branch that reports unrecognized choice values in incomplete rather than silently falling back.

### backfill() and backfill_titles() permanently cache transient HTTP/network errors as missing abstracts

`scripts/screening/build_pool.py:300` · data-safety · confidence 0.95

```
cache[d] = entry
```

When Crossref, a publisher landing page, or Semantic Scholar title search fails with a transient error (e.g. HTTP 429 after retries, HTTP 503, TimeoutError, URLError), backfill() (lines 297-300) and backfill_titles() (lines 227-229) still write entry with abstract=None into cache. Because both functions skip any key already in cache, transient network or rate-limit errors are never retried on later --backfill runs (unlike backfill_s2_batch(), which leaves cache untouched on error), potentially causing recoverable papers to be permanently dropped under --drop-no-abstract.

**Fix:** Only cache entries when all lookup steps completed without transient exceptions (429/5xx/network errors), or allow todo to retry cached entries whose status records a transient error.

### POOL_FILES omits pool_no_abstract.jsonl files, allowing record_id drift after --drop-no-abstract

`scripts/screening/build_pool.py:313` · data-safety · confidence 0.95

```
POOL_FILES = ("pool.jsonl", "pool_dropped.jsonl", "pool_excluded.jsonl",
```

With --drop-no-abstract, records without abstracts are moved out of pool.jsonl and <tier>_pool.jsonl into pool_no_abstract.jsonl and <tier>_pool_no_abstract.jsonl (lines 581, 589) and exported to manual_abstracts.csv by record_id (line 591). Because POOL_FILES omits those four *_no_abstract.jsonl files, prior_ids() does not read them on the next rebuild. If a paper's keys change (e.g. a new source adds a DOI or earlier-sorting DOI/arXiv ID), record_id() assigns a brand new ID, breaking its link to any hand-entered abstract in manual_abstracts.csv.

**Fix:** Add "pool_no_abstract.jsonl", "T1_pool_no_abstract.jsonl", "T2_pool_no_abstract.jsonl", and "T3_pool_no_abstract.jsonl" to POOL_FILES.

### Abstract backfill and cache lookup only try the lexicographically first DOI in a multi-DOI cluster

`scripts/screening/build_pool.py:497` · bug · confidence 0.95

```
elif e["doi"] and (cache.get(e["doi"]) or {}).get("abstract"):
```

A deduplicated paper cluster stores all its DOIs in e["dois"] (sorted) and sets e["doi"] = dois[0] (lines 455, 463). Both backfill() / backfill_s2_batch() (line 488) and apply() (lines 497-499) only query and check e["doi"]. When a paper has an SSRN DOI (10.2139/ssrn.*) alongside a published journal DOI that sorts later (e.g. 10.3386/* or 10.5*/*), only the SSRN DOI is tried; the publisher DOI is never queried and any cached abstract for it is ignored, causing avoidable abstract misses or drops under --drop-no-abstract.

**Fix:** Collect all DOIs in [d for e in need for d in e["dois"]] for backfill and backfill_s2_batch, and in apply() iterate through e["dois"] to take the first cached abstract.

### Single-tier --variant mode overwrites shared cross-tier files and drops unfilled rows from other tiers

`scripts/screening/build_pool.py:591` · data-safety · confidence 0.95

```
write_manual_sheet(missing or unretrievable, cache)
```

The --variant flag is documented as writing per-tier files only (line 415), yet when merged is False, main() still unconditionally calls write_manual_sheet() (overwriting shared manual_abstracts.csv and dropping all unfilled rows belonging to other tiers), write_review() (line 553, overwriting shared identity_borderline.csv), and (ABSTRACT / "rescreen.csv").write_text(...) (line 558, overwriting shared rescreen.csv).

**Fix:** Guard write_manual_sheet(), write_review(), and rescreen.csv writes behind if merged:, or merge single-tier updates into the existing cross-tier files without deleting other tiers' rows.

### Unhandled KeyError when an export includes any paper not in calibration_T1.csv's sample rows

`scripts/screening/calibration_adjudication.py:378` · bug · confidence 0.95

```
rec, levels, reasons = build_record(rid, sample[rid], coders_of[rid], got, flags_by.get(rid, []), checks, decisions, base)
```

Line 357 defines ids as the union of sample and all record IDs in got (read_exports does not filter to role == 'sample', unlike calibration_collect.main), and lines 358 and 362 defensively use sample.get(rid, {}). However, line 378 indexes sample[rid] directly (and build_record line 197 indexes s['primary'] and s['second']). If a coder's export contains any non-sample or pilot paper whose .json and .pdf exist in IMPORT, the script crashes with KeyError.

**Fix:** Either restrict ids on line 357 to sorted(sample) if adjudication only covers calibration sample papers, or pass sample.get(rid, {}) on line 378 and use s.get('primary') / s.get('second') on line 197.

### Raw exports read without applying coder review responses or author decisions

`scripts/screening/calibration_flags.py:81` · inconsistency · confidence 0.95

```
got = read_exports(EXPORTS)
```

calibration_flags.py reads raw Metalens exports via read_exports(EXPORTS) and never calls calibration_collect.apply_decisions(got) or calibration_collect.apply_responses(got, ...). Because calibration_review.answers_for (called at line 134) reads the review-page answers attached by apply_responses, ans(x) is always empty and recorded answers never appear in section (2a). In addition, labs (line 99), n_lab (line 100), and the within-coder inconsistency splits (lines 115-136) are computed from raw pre-response/pre-decision values rather than the updated labels used when calibration_review.csv and calibration_review.html were generated, so already-resolved inconsistencies stay flagged.

**Fix:** Call apply_decisions(got) and apply_responses(got, ...) from calibration_collect (matching calibration_review.py) right after read_exports(EXPORTS) before building by_coder.

### Unverified adjudication records are marked adjudicated=1 and copy unverified notes

`scripts/screening/calibration_gold.py:104` · inconsistency · confidence 0.95

```
g = {"record_id": rid, "title": b["title"], "coders": b["coders"], "adjudicated": int(rid in export),
```

Line 208 states that unverified adjudication records are not taken as decisions, and lines 110 and 125 ignore their cell values by checking verified = e.get("status") == "verified". Yet line 104 sets adjudicated = int(rid in export) (1 even when unverified) and line 105 copies the unverified record's review_notes into calibration_gold.csv, misleading readers or downstream code filtering on adjudicated == 1.

**Fix:** Compute verified before constructing g, set "adjudicated": int(verified), and only populate "note" from e.get("notes", "") when verified is True.

### Coders are scored against gold cells derived solely from their own unreviewed labels

`scripts/screening/calibration_gold.py:121` · methods · confidence 0.95

```
g[f"{crit}_source"] = "consensus" if b[f"{crit}_level"] == "high" else "one coder"
```

For single-coded papers that were neither decided nor adjudicated, gold_rows sets the gold value to that single coder's own label (source = "one coder"). score() (lines 133-152) then evaluates each coder on all papers in calibration_labels.csv without excluding "one coder" cells, so every coder is trivially scored against their own label on unreviewed single-coded papers (100% agreement by construction), inflating both agreement and Cohen's kappa in calibration_gold.md. The caveat on lines 209-211 only notes coder1's decided cells and does not warn about or separate this self-scoring bias.

**Fix:** Exclude cells where gold[rid][f"{crit}_source"] == "one coder" when scoring the coder who produced them (or report agreement/kappa separately on double-coded and independently adjudicated cells), and document the restriction in calibration_gold.md.

### Appending to a non-existent calibration_decisions.csv omits the CSV header

`scripts/screening/calibration_gold.py:169` · bug · confidence 0.95

```
with DECISIONS.open("a", newline="", encoding="utf-8") as f:
```

load_decisions() (line 61) explicitly supports running when calibration_decisions.csv does not yet exist, but main() opens DECISIONS in append mode and calls w.writerows(new) without writing a header when the file is new or empty. The first run produces a headerless CSV, so any subsequent run's csv.DictReader treats the first decision row as column names and crashes with KeyError: 'record_id'.

**Fix:** Check need_header = not DECISIONS.exists() or DECISIONS.stat().st_size == 0 before opening, and call w.writeheader() when need_header is True.

### apply_decisions mishandles open, blank, and unnormalized t1_n decisions

`scripts/screening/calibration_review.py:223` · bug · confidence 0.95

```
if d and str(g["values"].get("t1_n")) != str(d["value"]):
```

For (rid, "t1_n") entries in calibration_decisions.csv, apply_decisions does not check d["value"] != "open", so an open t1_n decision erroneously emits n_decided_otherwise ("n: decided open ...") while line 227 suppresses any threshold_* flag. It also does not check whether the coder actually included the paper or filled in t1_n, so excluded or unlabelled papers with t1_n of None or "" are falsely flagged as n_decided_otherwise, and raw str(...) comparison fails on whitespace or numeric formatting differences such as 200.0 vs "200".

**Fix:** Ignore d["value"] == "open" in the n_decided_otherwise loop (converting t1_n rule flags to open_question instead), only flag n_decided_otherwise when the paper is included or t1_n is entered, and compare normalized integer values (for example with common.parse_n).

### cache_key omits model passages, pool text, and prompt contents

`scripts/screening/calibration_review.py:307` · data-safety · confidence 0.95

```
return hashlib.sha256(json.dumps([PROMPT_VERSION, coder, rid, labels_of(v), v.get("t1_n"), v.get("review_notes")], sort_keys=True).encode()).hexdigest()[:16]
```

rule_check passes the paper's title and abstract from pool, the quoted passages from fulltext_scores.jsonl, criteria_text() from fulltext_judge.py, TAGS, RULES, and RULE_SCHEMA to the LLM, but cache_key hashes none of them. If a paper is reviewed before fulltext_judge.py produces passages (sending "(no passage)") or before its abstract is populated in pool, or if criteria_text() changes without bumping PROMPT_VERSION, subsequent runs silently reuse the stale cached judgment.

**Fix:** Build system and user first and hash (system, user, RULE_SCHEMA) (along with model name) into cache_key so any change to passages, abstract, criteria, rules, or schema invalidates the cache automatically.

### coder_line in calibration_review.html ignores flags and shows unfiltered model output

`scripts/screening/calibration_review.py:421` · bug · confidence 0.95

```
nos = [(c, r[c]) for c in CRITS if r[c]["consistent"] == "no"]
```

In build_page section (a), flags are grouped into decided by the authors, open question, threshold_team, threshold_firm, threshold_unknown, etc., and rendered via paper_card -> coder_line. Because coder_line never receives flags and only prints r[c]["consistent"] == "no" and note_contradicts_label, cards for decided_otherwise, n_decided_otherwise, open_question, and threshold_* flags show none of the decision notes, threshold reasons, or coder review-page answers (and show no flag explanation at all under --no-model). Conversely, model flags resolved by apply_decisions or parked as R7 still appear as warnings inside coder_line.

**Fix:** Pass the filtered flags for (coder, rid) into paper_card and coder_line and render those flag details rather than unfiltered r[c]["consistent"] == "no" entries.

### coder_page looks up t1_n in lab, exporting empty my_label for sample-size flags

`scripts/screening/calibration_review.py:609` · bug · confidence 0.95

```
cur = lab.get(crit, "") if crit else ""
```

lab = labels_of(g["values"]) only includes the four boolean criteria in CRITS and excludes t1_n. For any t1_n flag (threshold_team, threshold_firm, threshold_unknown, n_decided_otherwise), lab.get("t1_n", "") returns "", so the response box renders with data-lab="", omits the coder's current t1_n on the keep button, and exports an empty my_label in JSON and CSV.

**Fix:** Set cur = str(g["values"].get("t1_n") or "") if crit == "t1_n" else (lab.get(crit, "") if crit else ""), and pass the decided sample size as other for n_decided_otherwise flags.

### PARKED filter scans full detail text after apply_decisions and with_answers

`scripts/screening/calibration_review.py:750` · bug · confidence 0.95

```
flags = [(c, rid, ("parked" if k == "rule" and any(re.search(rf"\b{r}\b", d) for r in PARKED) else k), f, cr, d) for c, rid, k, f, cr, d in flags]
```

Line 750 runs after apply_decisions (line 748) and with_answers (line 749) and matches PARKED ("R7") against the entire detail string d, which by then includes author decision notes and coders' review-page answers. Any author-decided flag (decided_otherwise, n_decided_otherwise, open_question) whose note mentions R7, or any active rule flag where a coder mentions R7 in their review-page note, is silently reclassified as parked, dropped from active rule counts, and hidden from coder_page.

**Fix:** Check PARKED only against the model's r[c]["rule"] field when constructing model rule flags (before apply_decisions and with_answers), and never park author-decided flags.

### report() raises KeyError on tier-restricted metrics and main() fails to pass prompt tiers to metrics()

`scripts/screening/evaluate.py:230` · bug · confidence 0.95

```
v = m["tiers"][t]
```

metrics() accepts a tiers parameter specifically to restrict m["tiers"] to a subset such as ["T1"] (lines 123-124), but report() loops over all TIERS (line 227) and indexes m["tiers"][t], crashing with KeyError whenever tiers is a proper subset of TIERS. Meanwhile, main() (line 370) calls metrics(decisions, reference, sample) without forwarding tiers=prompt.get("tiers"), so single-tier prompts emit empty NaN tier sections.

**Fix:** Iterate for t in m["tiers"]: in report() (line 227), and pass tiers=prompt.get("tiers") to metrics() in main() (line 370).

### --pool silently overwrites filled-in exclusion audit CSVs by default

`scripts/screening/evaluate.py:432` · data-safety · confidence 0.95

```
write_csv(queues_dir / "audit_excludes.csv", sheet(audit), cols)
```

--audit defaults to 150 and --audit-title-only defaults to 50 (lines 337-340). Running evaluate.py --prompt ... --pool to regenerate decisions.jsonl without explicitly passing both --audit 0 and --audit-title-only 0 (note the comment on line 429 only mentions --audit 0) unconditionally overwrites queues/audit_excludes.csv and queues/audit_title_only.csv with blank label columns, destroying completed human audit labels and hand-retrieved abstracts.

**Fix:** Check whether audit_excludes.csv or audit_title_only.csv already exists (or contains non-empty labels/abstracts) and refuse to overwrite them unless an explicit --overwrite-audit flag is supplied.

### abstracts() strips <[^>]+> after html.unescape(), deleting text between mathematical inequalities

`scripts/screening/excl_audit.py:77` · bug · confidence 0.95

```
ab = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(d.get("abstract") or ""))).strip()   # some records carry markup
```

Calling html.unescape() before re.sub(r"<[^>]+>", ...) converts escaped inequality entities (&lt; and &gt;) into literal < and >, and the pattern <[^>]+> then strips everything from any < to the next >. In empirical abstracts containing inequalities (for example "p < 0.05 ... N > 200" or "&lt; 10% ... &gt; 50%"), the intervening sentences shown to the audit coder are silently deleted.

**Fix:** Strip only HTML/XML tags using a tag-shaped regex such as r"</?[A-Za-z][^>]*>" before calling html.unescape().

### Trial cache directory and keys omit prompt hash, model name, and text hash

`scripts/screening/fulltext_adversarial_trial.py:37` · data-safety · confidence 0.95

```
TRIAL = STORE / "adversarial_trial"
```

Unlike the main store (STORE / f'{prompt_hash}_{MODEL}'), TRIAL includes neither the prompt hash nor MODEL, and the cache keys 'extract:adv:' (line 68) and 'judge:{r}:{evh}' (line 92) omit any hash of adversarial_system(), judge_system(), MODEL, or the full-text input raw. Editing ADVERSARIAL, criteria_text(), judge_system(), MODEL, or replacing a PDF silently returns stale cached model responses.

**Fix:** Include a hash of adversarial_system() + judge_system() and MODEL in the TRIAL directory name (or cache keys), and include a hash of raw in the extract cache key.

### Broken decisions.jsonl path crashes main() with FileNotFoundError

`scripts/screening/fulltext_adversarial_trial.py:117` · bug · confidence 0.95

```
for line in (FULLTEXT.parent / "screening" / "decisions.jsonl").open():
```

FULLTEXT is screening/fulltext/T1 (matching OUT = FULLTEXT / 'adversarial_trial.csv' and the docstring), so FULLTEXT.parent / 'screening' / 'decisions.jsonl' resolves to screening/fulltext/screening/decisions.jsonl. However, decisions.jsonl lives at screening/abstract/decisions.jsonl (SCREEN / 'decisions.jsonl', as in fetch_pdfs.py line 233). Running the script immediately fails with FileNotFoundError.

**Fix:** Import SCREEN from .common and read SCREEN / 'decisions.jsonl' instead of FULLTEXT.parent / 'screening' / 'decisions.jsonl'.

### Metalens preset instructions and description contradict the blind import files

`scripts/screening/fulltext_metalens.py:61` · inconsistency · confidence 0.95

```
"help": help_ + ". Not prefilled: decide from the paper and the quotes; the model's probability and reasoning appear once you have chosen. "
```

import_file() writes None for every criterion (line 166), omits quote sides (line 146), and sets confidence notes to empty unless a quote failed verification (lines 149-155), so neither the judge's probability nor the extractor's reasoning ever reaches Metalens. Yet the reviewer-facing field help (line 61) promises that the model's probability and reasoning will appear after choosing, and meta.tagline and meta.description (lines 84-89) state that the model's calls are prefilled with quoted passages for and against and ask reviewers to record why they overturned a call. Similarly, t1_n help (line 67) tells reviewers to enter -1 when unstated while line 167 exports None for unstated t1_n, and the module docstring (lines 8, 23-30) still describes the old directory path and prefilled/probability notes behavior.

**Fix:** Align build_spec() help texts, meta.tagline, meta.description, and the module docstring with the actual blind import payload (unfilled criteria, unlabelled quotes, no model probability or reasoning in Metalens, and consistent empty/-1 handling for t1_n).

### Cache key omits tiers and max_pages

`scripts/screening/fulltext_screen.py:182` · data-safety · confidence 0.95

```
store.dir = (FULL / "llm") / f"{store.phash}_{'mock' if mock else model}_{effort}"
```

The cache directory and 1 in store.done(rid) check (line 186) depend only on prompt text, INSTRUCTION, SCHEMA, model, and effort, omitting both tiers and max_pages. Because OUTPUT_BLOCK instructs the model to mark unnamed tiers 'unclear' with 'high' uncertainty and empty quotes, a paper cached for ['T1'] is silently reused if later requested for ['T1', 'T2'], leaving T2 unassessed. Likewise, a paper truncated at --max-pages 60 is silently reused if re-run with a higher --max-pages.

**Fix:** Include max_pages in request_hash (or store.dir), and either include sorted(tiers) in the cache key or re-run when a cached entry's _tiers does not cover the requested tiers.

### Batch collection omits _input and _tiers metadata written by sync and mock modes

`scripts/screening/fulltext_screen.py:238` · inconsistency · confidence 0.95

```
_collect(client, store, e)
```

Mock mode (lines 201-202) and synchronous mode (lines 273-274) inject '_input': info and '_tiers': tiers into every stored answer dict before store.add(). Batch mode (lines 238 and 262) delegates directly to llm_screen._collect(client, store, e), where the batch entry e only stores id, n, status, and custom_ids (lines 249-250) and SCHEMA forbids additional properties, so batch-screened records lack _input (truncation info) and _tiers (which tiers were assessed vs forced to unclear/high uncertainty). Checking fulltext_review.py (not in this bundle) would settle whether downstream review code fails or falls back when _tiers is absent.

**Fix:** Persist per-record tiers and input info in the batch metadata (or reconstruct them from ids_tiers/paper_text) and wrap batch collection locally to attach _input and _tiers before calling store.add().

### Review page marks papers done and counts them decided without checking c4 in --ids rounds

`scripts/screening/gold_v2.py:221` · bug · confidence 0.95

```
function save(p){const s={};p.querySelectorAll('[name]').forEach(el=>{s[el.name]=el.value});s.ts=new Date().toISOString();st[p.dataset.rid]=s;try{localStorage.setItem(key(),JSON.stringify(st))}catch(e){}p.classList.toggle('done',!!(s.c1&&s.c2));prog()}
```

When --page --ids FILE is used, with_c4 is True and the form includes a third dropdown for criterion 4 (c4, line 280). Both load() (line 220) and save() (line 221) hardcode !!(s.c1&&s.c2) to mark a paper .done and update the progress counter. A coder can leave c4 blank on papers, see all papers reported as decided, and export JSON that causes build() to silently retain the old v1 t1_design value.

**Fix:** Compute done from all select elements in the paper card (e.g. [...p.querySelectorAll('select')].every(el=>el.value)) in both load() and save().

### Typing coder name after labelling wipes in-memory answers and exports empty JSON

`scripts/screening/gold_v2.py:226` · data-safety · confidence 0.95

```
document.querySelector('#coder').addEventListener('change',load); load();
```

Before #coder is filled in, labels are saved under localStorage key 'gold_v2:<name>:anon' (line 218). If a coder finishes labelling and then enters their name into #coder right before clicking Export JSON, blurring #coder fires 'change', which calls load(), reads the empty key for that name, resets st = {}, clears all form inputs on the page, and causes exportJson() to download an empty labels object.

**Fix:** When #coder changes from empty ('anon') to a name whose localStorage slot is empty while st has entries, preserve and save st under the new coder key instead of replacing it with {}.

### Audit pool clean does not match 'unflagged includes' and omits unflagged c1-true c2-false papers

`scripts/screening/gold_v2.py:243` · inconsistency · confidence 0.95

```
elif g[rid]["t1_work_outcome"] == "true":
```

Line 13 and the summary output on line 303 describe clean as 'unflagged includes', but line 243 checks only t1_work_outcome == 'true' (inside candidates where t1_ai_treatment == 'true') without checking g[rid]['verdict'] == 'include'. Unflagged papers excluded or open on t1_per_person_team or t1_design therefore enter the audit pool and inflate the reported 'unflagged includes' denominator; conversely, if the audit aims to check F1/F2 across all unflagged candidates, papers with c1='true' and c2!='true' have zero audit probability.

**Fix:** Use elif g[rid]['verdict'] == 'include': if auditing unflagged includes, or include all unflagged candidates and update the docstring and summary label to match.

### Missing text files cause silent skip in default --page and FileNotFoundError crash in --ids mode

`scripts/screening/gold_v2.py:261` · bug · confidence 0.95

```
f = cached_facts(rid, a.model) or {}; pages = page_norm(rid)
```

In default --page mode, lines 238-239 silently skip any candidate with cached_facts(...) is None (e.g. a paper missing TXT_DIR/<rid>.txt where facts() returns None, or a failed API call), leaving its gold-v1 cells unreviewed instead of flagging it for PDF review. Even in --ids mode, line 261 calls page_norm(rid) unconditionally before checking if f is empty (lines 264-265), crashing with FileNotFoundError when TXT_DIR/<rid>.txt does not exist.

**Fix:** In default --page mode, route candidates with f is None into flagged (e.g. flag 'no_facts') rather than continuing; in page_norm(rid) (or line 261), return {} when (TXT_DIR / f'{rid}.txt') does not exist.

### labelled_at is never cleared when a coder unselects a criterion and makes a record incomplete

`scripts/screening/label_mobile.py:221` · bug · confidence 0.95

```
if (complete(l) && !l.labelled_at) l.labelled_at = l.last_changed;
```

Clicking an already-selected criterion button toggles it off (line 288: cur === v ? "" : v). If a coder accidentally taps False on a criterion (making complete(l) true and setting l.labelled_at) and immediately taps False again to undo it, complete(l) becomes false yet l.labelled_at remains set. The incomplete or unlabelled record is saved to the store and exported with a non-null labelled_at timestamp, and if finished later it retains the earlier accidental tap timestamp.

**Fix:** Reset l.labelled_at = null whenever the record is no longer complete: if (complete(l)) { if (!l.labelled_at) l.labelled_at = l.last_changed } else { l.labelled_at = null }.

### localStorage key omits the batch number, causing cross-batch collisions

`scripts/screening/label_mobile.py:429` · data-safety · confidence 0.95

```
.replace("__KEY__", f"labels_{coder}_batch_{tier}_v1").replace("__CODER__", coder).replace("__TIER__", tier))
```

build_page() does not accept batch and interpolates the literal substring 'batch_' without a batch number (labels_{coder}_batch_{tier}_v1). If a coder opens pages for two batches of the same tier (e.g., batch 1 and batch 2 of T3) under the same browser origin, both pages share the same localStorage keys for labels, pending, and pos. Positions collide across batches, and any unsent pending record IDs from one batch are pushed into the other batch's artifact collection by flushPending() (line 412).

**Fix:** Pass batch into build_page() and include it in the storage key: f"labels_{coder}_batch{batch}_{tier}_v1".

### --tier is ignored in localStorage key, page heading, and CSV export filename

`scripts/screening/label_review_page.py:103` · data-safety · confidence 0.95

```
const ROWS={data}; const K='label_review_t3';
```

The CLI accepts --tier (line 34) and selects CRITERIA[a.tier] (line 44), but the page hardcodes the localStorage key K='label_review_t3' (line 103), the download filename 't3_label_review_decisions.csv' (line 120), and the title/header 'Labour market effects' (lines 81, 97). Generating a review page for another tier such as T1 mislabels the UI as T3, exports under the T3 filename, and shares the T3 localStorage namespace so any record_id present in both reviews inherits or overwrites the other tier's decisions.

**Fix:** Parameterise K, the download filename, and the title/header from a.tier (e.g., f"label_review_{a.tier.lower()}" and f"{a.tier.lower()}_label_review_decisions.csv").

### Hardcoded localStorage key, export filename, and heading ignore --tier and --review

`scripts/screening/label_review_page.py:103` · data-safety · confidence 0.95

```
const ROWS={data}; const K='label_review_t3';
```

Although the CLI accepts --review, --tier, and --out (lines 33-35), the generated page hardcodes localStorage key K='label_review_t3', CSV download filename 't3_label_review_decisions.csv' (line 120), and the heading/title 'Labour market effects' (lines 81 and 97). If the script is run for another tier (such as --tier T1) or a second review CSV in the same browser, both pages read and write the same localStorage object: any record_id appearing in both lists silently pre-fills and exports the earlier review's decision and note, while new decisions overwrite the earlier ones.

**Fix:** Derive K and the download filename from a.tier and Path(a.review).stem (for example label_review_<tier>_<stem> and <stem>_decisions.csv), and render the title and heading from a.tier.

### Typing a required note for 'other' while 'Hide decided' is active hides the card after one character

`scripts/screening/label_review_page.py:108` · bug · confidence 0.95

```
c.classList.toggle('done',!!ok);c.classList.toggle('todo',!ok);if(ok)n++;c.style.display=(hide&&ok)?'none':'';}}
```

Line 113 attaches an input listener to .txt that calls save() -> paint() on every keystroke. When 'Hide decided' (hide = true) is enabled, selecting the 'other' radio leaves the card visible because a note is required (line 107). As soon as the reviewer types the first non-whitespace character of their note, ok becomes truthy and line 108 sets display: none, hiding the card and input mid-typing and leaving a one-character note stored and exported unless the reviewer clicks 'Show all' and locates the card again.

**Fix:** Do not hide a card that currently contains document.activeElement (or only re-apply the hide filter when toggling the 'Hide decided' button or on blur of .txt).

### Un-toggling a label back to incomplete leaves stale labelled_at timestamp

`scripts/screening/label_ui.py:93` · bug · confidence 0.95

```
function save(r,st){st.last_changed=new Date().toISOString();if(complete(st,r)&&!st.labelled_at)st.labelled_at=st.last_changed;LS.set(key(r.id),JSON.stringify(st));status('saved '+st.last_changed.slice(11,19));progress()}
```

Clicking an already-selected toggle button clears that criterion (line 113). If a coder sets a criterion to false (completing the record and populating st.labelled_at) and then clicks it again to clear it, complete(st, r) becomes false, but save() never resets st.labelled_at. Exported JSON/CSV files then carry a non-null labelled_at timestamp for an incomplete or completely unlabelled record.

**Fix:** Clear st.labelled_at when incomplete: `if(complete(st,r)){if(!st.labelled_at)st.labelled_at=st.last_changed}else{st.labelled_at=null}`.

### render() crashes on st.labelled_at.slice() when complete() is true but labelled_at is null

`scripts/screening/label_ui.py:111` · bug · confidence 0.95

```
h+=`<div class=status>${complete(st,r)?'<span class=done>complete</span> — labelled '+st.labelled_at.slice(0,16).replace('T',' '):'incomplete: '+shown.filter(c=>!st.labels[c.name]).length+' criteria left (a false ends its tier)'}</div>`;
```

If complete(st, r) returns true while st.labelled_at is null, st.labelled_at.slice(0,16) throws a TypeError and aborts render() before the form HTML and event handlers are attached. This occurs for any record with zero shown criteria (because [].every(...) in complete() on line 92 is vacuously true while blank().labelled_at is null) and when a record imported from a multi-tier export (with labelled_at: null because another tier was unfinished) is viewed on a single-tier page where the shown tier is already complete.

**Fix:** Guard st.labelled_at before slicing (e.g., `st.labelled_at ? ' — labelled ' + st.labelled_at.slice(0,16).replace('T',' ') : ''`) and require `cs.length > 0` in complete(st, r).

### Explicit --out directory is silently ignored when --batch >= 2 and --tier T3

`scripts/screening/label_ui.py:187` · data-safety · confidence 0.95

```
out = (ABSTRACT_T3 / "labelling" if a.tier == "T3" and a.batch >= 2 else out) / f"batch{a.batch}"
```

When a user runs the script with --batch 2 --tier T3 and an explicit --out /tmp/test to test changes without touching production files, line 187 discards a.out and overwrites ABSTRACT_T3 / 'labelling' / 'batch2' instead, while line 178 still creates /tmp/test/exports and never creates ABSTRACT_T3 / 'labelling' / 'exports'.

**Fix:** Set --out default to None, resolve the default directory (ABSTRACT_T3 / 'labelling' vs SCREEN / 'labelling') only when a.out is None, and create exports/ under the resolved base directory.

### Gemini backend bypasses the $5 --yes spend guard

`scripts/screening/llm_screen.py:565` · data-safety · confidence 0.95

```
client = gemini_client()
```

In screen(), the Gemini branch calls estimate() at line 561, discards its return value, and proceeds directly to gemini_client() without checking if cost > 5 and not yes (unlike the Anthropic branch at lines 578-579). Because gemini-3.1-pro-preview is the default MODEL and --yes is documented as 'required to spend more than $5' (line 610), invoking llm_screen.py on the full pool without --yes will immediately incur uncapped API charges. Additionally, models absent from the hardcoded gp dict at line 511 return 0.0, which would also bypass a cost > 5 check.

**Fix:** Capture cost = estimate(...) in the Gemini branch and enforce if cost > 5 and not yes: raise SystemExit(...) (and require --yes when a model has no price entry and len(todo) is non-trivial).

### to_metalens omits quote and page from t1_n despite docstring specification

`scripts/screening/metalens_export.py:50` · inconsistency · confidence 0.95

```
"evidence": evidence, "t1_n": {"value": decision.get("t1_n")},
```

The module docstring (line 14) documents the exported native shape as t1_n {value, quote, page}, enabling reviewers to verify the sample size against the PDF. However, to_metalens() only writes {'value': decision.get('t1_n')} and omits both quote and page.

**Fix:** Populate quote and page in the t1_n dict from decision or quote_checks (e.g. checks.get('t1_n', {})), or update the docstring if sample-size quotes are not available in fulltext_decisions.jsonl.

### Preset description lists nonexistent "who did the task" field and outdated n >= 100 rule

`scripts/screening/metalens_preset.py:153` · inconsistency · confidence 0.95

```
"size, who did the task, the exposure measure and the labour-market design "
```

meta.description (shown to reviewers in Metalens) states that "who did the task" is recorded, but build_spec() (lines 103-130) defines no such field. Line 156 also states "the n >= 100 rule is applied there too", which conflicts with the 200-participant sample-size cutoff used in n_first.py, n_check.py, and n_gate_check.py.

**Fix:** Remove "who did the task" from meta.description and update the stated sample-size threshold to match the active protocol (n > 200).

### Prompt instructs leaving t3_design null while the preset schema specifies enum option not_assessed

`scripts/screening/metalens_preset.py:217` · inconsistency · confidence 0.95

```
and the data source. Leave these null when the tier's criteria are false.
```

PROMPT_TAIL (lines 216-217) instructs the model to leave both T3 fields (design and data source) null when T3 criteria are false, whereas build_spec() (lines 117-121) defines t3_design as an enum with options ["rct", "quasi_experiment", "panel_fixed_effects", "cross_section", "descriptive", "other", "not_assessed"] and help text "not_assessed when the paper is not a T3 paper". Contradictory instructions can cause models to emit null for an enum expecting "not_assessed" or vice versa.

**Fix:** Update PROMPT_TAIL to instruct "not_assessed" for t3_design (and null for t2_measure_name, t2_how_built, and t3_data_source) when the tier's criteria are false.

### Unchecked tesseract exit code silently writes blank pages and can still mark text_ok=1

`scripts/screening/ocr_scanned.py:27` · bug · confidence 0.95

```
txt = subprocess.run(["tesseract", png, "-", "-l", "eng"], capture_output=True, text=True).stdout
```

Unlike pdftoppm on line 23 (which passes check=True), tesseract is run without check=True or checking returncode. If tesseract fails on a page (for example, due to missing 'eng' language data, a corrupt PNG, or a crash), stdout is empty, an empty '=== PAGE i ===' block is silently written into data/pdfs/txt/{rid}.txt, and if the remaining pages keep chars/pages >= 200, status.csv marks text_ok=1 so downstream screening reads a silently truncated paper.

**Fix:** Pass check=True to subprocess.run(['tesseract', png, '-', '-l', 'eng'], capture_output=True, text=True, check=True).

### Non-random --ids or custom --split batches can enter samp_n and bias all stratum weights

`scripts/screening/topup_sample.py:97` · methods · confidence 0.95

```
samp_n = Counter(r["stratum"] for r in rows if r["stratum"] in strata)
```

The --ids help text states that the stratum gets weight 0, and --split allows adding a holdout-only batch. However, weight assignment (lines 97-101) depends solely on r["stratum"] in strata. If a caller passes --ids or --split holdout together with a reported stratum name such as --stratum T1 or --stratum T3, those records receive positive weights instead of 0 and are added to samp_n, altering the inverse-probability weights of all existing T1 and T3 rows in labels_sample.csv (including the test split).

**Fix:** Reject reported strata when --ids or --split is supplied (e.g., if (a.ids or a.split) and a.stratum in strata: ap.error("use a stratum label outside --strata for --ids/--split batches so they get weight 0")).

### --scan --force fails to re-extract PDFs that already have status pdf_found=1 and a .txt file

`scripts/screening/zotero_import.py:266` · bug · confidence 0.95

```
if rid in pool and (rid not in status or not status[rid].get("pdf_found")
```

The --force option is documented as 're-copy and re-extract', and line 268 passes a.force to extract(). However, the guard on lines 266-267 does not include a.force, so running zotero_import.py --scan --force skips every PDF that already has pdf_found=1 and an existing .txt file and never re-extracts it.

**Fix:** Include or (a.force and not a.csv) in the condition on lines 266-267, and preserve existing zotero_key and match values from status.get(rid) when updating an existing record.

### Multiple PDF attachments per item are emitted as separate rows, bypassing largest-PDF selection

`scripts/screening/zotero_library.py:74` · bug · confidence 0.95

```
out.append({"Key": key, "Title": title or "", "DOI": doi or "", "Url": url or "",
```

QUERY returns one row per PDF attachment in itemAttachments, and library_rows() emits one CSV row per attachment in arbitrary SQLite order instead of grouping attachments per parent item or record_id. When zotero_import.py processes the CSV, attachments(row) (which sorts a record's PDFs by largest file size first so the manuscript beats cover sheets or small supplements) only sees one file per row, and place() permanently keeps whichever attachment happened to appear first.

**Fix:** Group matched rows by record_id before writing zotero_library.csv and join all PDF paths for that record with "; " in File Attachments, so zotero_import.py selects the largest non-rejected PDF.

### Containment-only cache check breaks narrower windows and creates double-counted overlapping slices

`scripts/search/arxiv_search.py:224` · bug · confidence 0.95

```
if k.split("_")[0] >= str(d0) and k.split("_")[1] <= str(d1)}
```

Both cache lookup (lines 221-222) and record loading/aggregation (lines 265-268) only recognize slices fully contained in [d0, d1]. If a wider slice (e.g. 2022-11-01_2026-10-31) is cached and a narrower window is then run (such as the docstring's --date-from 2026-08-01 example), --refine-only aborts claiming the term is uncached, while an online run downloads a second overlapping slice (2026-08-01_2026-10-31) without removing the wider one. On any subsequent full-window run, both slices satisfy the filter, double-counting expected, retrieved, expected_total_before_union, and retrieved_total_before_union—and if the narrow run used --refresh, stale records from the wider slice remain in manifest.json.

**Fix:** Match overlapping cached slices (k0 <= str(d1) and k1 >= str(d0)), filter loaded records to [d0, d1] when reading a wider slice, and never allow overlapping slices to coexist in manifest.json or be summed together in completeness totals.

### BibTeX field regex matches suffixes of hyphenated field names and overwrites core fields

`scripts/search/import_manual.py:91` · bug · confidence 0.95

```
for fm in re.finditer(r"(\w+)\s*=\s*", body):
```

Because \w does not include hyphens and there is no preceding boundary, hyphenated BibTeX field names common in Web of Science, Zotero, and BibDesk exports (such as short-title, journal-title, series-title, article-doi, or pdf-url) match only their suffix after the hyphen (title, doi, url) and overwrite the real paper metadata in fields.

**Fix:** Match full field names with a preceding non-identifier boundary, e.g. r"(?<![\w-])([\w-]+)\s*=\s*", so hyphenated fields are stored under their full name and cannot clobber title, abstract, doi, year, or url.

### download_econpapers corrupts cache on --refresh and overwrites manifest on --refine-only

`scripts/search/institutional_search.py:286` · data-safety · confidence 0.95

```
if pages.exists() and not refresh:
```

Three cache-handling defects in download_econpapers: (1) when refresh=True, pages.jsonl is not loaded into seen, yet line 296 opens pages.jsonl in append mode ('a') without truncating it, duplicating every record and causing an interrupted refresh resumed without --refresh to reload stale entries for all unrefreshed paper numbers; (2) when offline=True (--refine-only) and either refresh=True or pages.jsonl is missing, it silently returns 0 records instead of raising SystemExit like download() (lines 329-333); (3) even on a normal --refine-only run, line 316 overwrites manifest.json with a new harvested_at timestamp.

**Fix:** When offline is True, raise SystemExit if pages.jsonl is absent, read pages.jsonl regardless of refresh, and return the existing manifest without overwriting it. When refresh is True and not offline, write to a fresh file (or truncate pages.jsonl before crawling) rather than appending.

### Unverified title matching skips Unicode-hyphen normalization and ignores --exclude

`scripts/search/institutional_search.py:451` · inconsistency · confidence 0.95

```
and (engine or any(rx.search(r["title"]) for rx in tech))]
```

For non-engine institutional sources without abstracts, run_sources flags records whose title matches row 1 (lines 445-451). Unlike localfilter.refine, it (1) runs rx.search directly on raw r['title'] without normalizing Unicode hyphens (\u2010-\u2015\u2212 -> '-'), so titles containing non-breaking hyphens (\u2011, explicitly noted in _demojibake on line 253) or en-dashes (\u2013) fail to match hyphenated terms like 'GPT-4' or 'AI-assisted' and are silently dropped from unverified; and (2) compiles tech from groups[0] without filtering out --exclude terms, so excluded row-1 terms still pull abstract-less records into unverified.

**Fix:** Filter groups[0] using {e.lower() for e in exclude} when building tech, and normalize r['title'] with re.sub(r'[\u2010-\u2015\u2212]', '-', r['title']) before calling rx.search.

### _norm_text joins title and abstract with whitespace, allowing false cross-boundary phrase matches

`scripts/search/localfilter.py:50` · bug · confidence 0.95

```
t = f"{r.get('title') or ''} \n {r.get('abstract') or ''}"
```

term_pattern joins multi-word phrases with [\s\-]+ (line 41), and \s matches \n. Because _norm_text concatenates title and abstract with ' \n ', a multi-word term can match across the end of the title and the start of the abstract (for example, a title ending in 'AI' followed by an abstract starting with 'Tools ...' falsely matches 'AI tool', or '... Field' + 'Experiments ...' matches 'field experiment').

**Fix:** Join title and abstract with a non-whitespace, non-alphanumeric separator such as '\n|\n' (or match title and abstract separately) so no phrase regex can span the boundary.

### terms_table caption states records must match every row, misstating OR across Technology rows

`scripts/search/paper_tables.py:79` · inconsistency · confidence 0.95

```
caption = "Search terms by role. Within a row the terms are joined by OR; a record must match every row."
```

Both captions in terms_table() (lines 74-75 and line 79) state that 'a record must match every row' (of its tier's search). In ROWS (lines 43-45), however, the Technology group spans two rows for T1 (A1_generic, A2_systems) and three rows for T3 (A1_generic, A2_systems, A3_broad_ai), which render.py combines with OR ('A1_generic|A2_systems') into a single AND-group (and line 66 intentionally omits \midrule between them). Telling readers a record must match every row misstates the Boolean query actually executed.

**Fix:** Change the captions to state that terms within each role (including across the Technology rows A1/A2/A3) are joined by OR, and a record must match every role separated by horizontal rules.

### probe_one silently truncates decomposed sub-queries while reporting the sum as an upper bound

`scripts/search/probe.py:40` · bug · confidence 0.95

```
queries = queries[:max_subqueries]
```

When a decomposed source yields more than max_subqueries (default 12) sub-queries, probe_one truncates queries without recording the original count or a truncated flag (n_queries on line 63 reports only the truncated length). The table formatting (line 160) and printed note (lines 173-174) then present the partial sum ~N as an upper bound on the deduplicated union, which is false once sub-queries have been dropped.

**Fix:** Store total_queries and truncated=True in the result dict when truncating, and display a distinct marker (e.g. '~N (12/K)') in the table so truncated sums are not read as upper bounds.

### probe_one reports partial hit counts as valid when some sub-queries fail with SourceError

`scripts/search/probe.py:64` · bug · confidence 0.95

```
"count": total if (per_query and not quota_hit) else None,
```

If a decomposed source encounters SourceError or RuntimeError on some sub-queries (lines 53-55) while at least one sub-query succeeds, per_query is non-empty and quota_hit is False, so probe_one sets count to the partial sum of the succeeding sub-queries and prints it as a normal ~N cell rather than ERR. This contradicts the script's own rule for quota_hit (lines 48-49) that incomplete counts must not be rendered as hit counts.

**Fix:** Require all sub-queries to succeed before returning a numeric count: 'count': total if (per_query and not errors and not quota_hit) else None.

### candidates() filters by year only (since[:4]) instead of full since date

`scripts/search/snowball.py:172` · bug · confidence 0.95

```
return [w for w in by.values() if (w.get("date") or f"{w.get('year') or ''}") >= since[:4]]
```

candidates(since) compares each work's date against since[:4] (the 4-digit year) instead of since. When --report or --write is run with a mid-year --since cutoff (e.g. 2022-11-30 or an update cutoff 2025-10-01) over cached seeds fetched from an earlier date, every work dated earlier in that year (e.g. 2025-01-15) passes '2025-01-15' >= '2025' and is kept, while report() prints 'candidate works since 2025-10-01' and write() records 'window': [since, today].

**Fix:** Compare full dates when w.get('date') is present and fall back to the 4-digit year only when date is missing: (w['date'] >= since) if w.get('date') else (str(w.get('year') or '') >= since[:4]).

### SemanticScholar.count() silently returns 0 when 'total' is missing from response

`scripts/search/sources/semanticscholar.py:49` · inconsistency · confidence 0.95

```
return d.get("total", 0)
```

Source.count() (base.py line 231) and SourceError (base.py line 51) require adapters to raise SourceError rather than turning a malformed or changed response into a zero hit count. Using d.get("total", 0) silently reports 0 hits if Semantic Scholar returns an error payload or changes its response shape.

**Fix:** Validate isinstance(d, dict) and "total" in d (raising SourceError otherwise, as NBER._get() does) and return int(d["total"]).

### Ligature erasure after whitespace stripping breaks matches across word boundaries

`scripts/textnorm.py:30` · bug · confidence 0.95

```
for lig in ("ffi", "ffl", "ff", "fi", "fl"):
```

This loop runs after line 26 (re.sub(r"[^a-z0-9]", "", s.lower())) has already removed spaces and punctuation, fusing a word-final 'f' (as in 'of', 'if', 'staff', 'off', 'self') with a following word's 'fi'/'fl' or 'i'/'l' into a false 'ffi'/'ffl'. On the exact PDF text-layer defect the comment describes (a dropped ligature), quote verification fails: for 'of findings' where the PDF dropped 'fi' ('of  ndings'), the PDF normalizes to 'ofndings', while the restored quote 'of findings' becomes 'offindings' and loses 'ffi' (including the 'f' of 'of') to become 'ondings' ('ondings' != 'ofndings'). The same mismatch happens for 'of firms'/'of  rms', 'of figures'/'of  gures', 'of flow'/'of  ow', and 'staff in'/'sta  in' ('stan' != 'stain').

**Fix:** After NFKD normalization and lowercasing, first join line-break hyphens (re.sub(r"-\s*\n\s*", "", s)), erase ('ffi', 'ffl', 'ff', 'fi', 'fl') while whitespace still separates words, and only then strip non-[a-z0-9] characters.

### BibTeX parser truncates double-quoted values at internal or escaped quotes

`scripts/search/import_manual.py:104` · bug · confidence 0.94

```
e = body.find('"', k + 1) + 1
```

For double-quoted BibTeX field values, body.find('"', k + 1) stops at the first internal quote—including LaTeX accents like {\"u} or escaped quotes \"—truncating titles, authors, or abstracts and advancing j into the middle of the field so subsequent text containing '=' (e.g. 'n = 250' or 'p = 0.01' inside an abstract) is parsed as BibTeX fields. If a closing quote is missing, find returns -1, setting e = 0 and resetting j = 0.

**Fix:** Scan double-quoted values character by character, tracking brace depth and backslash escapes so quotes inside {...} or preceded by \ do not terminate the value, and fall back to len(body) if no closing quote is found.

### taskTotal double-counts tasks evaluated under multiple AI roles

`dashboard/js/calc/corpus.js:45` · methods · confidence 0.92

```
const taskTotal = (v) => d3.sum(all.filter((c) => c.task === v), (c) => c.nt), roleTotal = (v) => d3.sum(all.filter((c) => c.role === v), (c) => c.nt);
```

When a single task (`${d.rec.id}|${d.task}`) is evaluated under two arms with different AI roles (e.g., an assistant arm and an autonomous arm), that task appears in two cells under the same task type v. Unlike studiesByTask (lines 38-43), taskCount (line 50), and tasksOfRole (line 51), which deduplicate via a Set, taskTotal sums c.nt across roles and double-counts multi-role tasks.

**Fix:** Deduplicate task IDs across roles in taskTotal: `const taskTotal = (v) => new Set(all.filter((c) => c.task === v).flatMap((c) => [...c.tasks])).size;` (matching tasksOfRole).

### Summary text can misreport sensitivity-check survival across outcomes or after a sign flip

`dashboard/js/charts/pooled.js:160` · bug · confidence 0.92

```
const check = (o, failed, passed) => { if (!o) return; run.add(passed); if (!excl(o)) fails.push(failed); };
```

Two issues affect the published paragraph in summarise() (also registered in window.__sections for section_summary.py). First, run (line 157) is a single Set shared across every outcome in sig: if one significant outcome lacks a check (such as pet_peese when fewer than five studies report a variance directly) while another has it and passes, line 168 reports that all significant intervals still exclude zero after that check. Second, excl(o) (line 149) only tests o.pct_low > 0 || o.pct_high < 0 without requiring the same sign as v.estimators[est], so a sensitivity check (especially PET-PEESE) that overcorrects to an interval entirely on the opposite side of zero is reported as still excluding zero in support of the pooled effect.

**Fix:** Check same-direction exclusion against the main estimate (e.g. (e.pct_low > 0 && o.pct_low > 0) || (e.pct_high < 0 && o.pct_high < 0)), and either intersect the checks actually run across all outcomes in sig or list passed checks per outcome when different checks were available.

### SCALE_UNITS labels probit and other index-model coefficients as 'log odds'

`scripts/extraction/split.py:884` · methods · confidence 0.92

```
SCALE_UNITS = {"log_points": "log points", "sd_units": "SDs", "logit_or_probit": "log odds", "percentage_points": "percentage points", "percent": "percent"}
```

Pass c's prompt (lines 583-584) defines effect_scale='logit_or_probit' as 'the coefficient of a logit, probit or other index model, not converted to a probability.' Because line 944 prefers SCALE_UNITS.get(est.get('effect_scale')) over est.get('effect_units'), every probit or other index-model estimate gets effect_units='log odds' even if pass c recorded 'probit'. Probit coefficients are in standard-normal z-units (roughly 1.6-1.8x smaller than logit log-odds), so labeling or transforming them as log odds misleads readers and biases downstream conversions.

**Fix:** Remove 'logit_or_probit': 'log odds' from SCALE_UNITS so est.get('effect_units') is preserved, or only default to 'log odds' when effect_units and specification do not indicate a probit or other index model.

### Empty sentences list from the model is marked status ok

`scripts/extraction/study_summary.py:204` · bug · confidence 0.92

```
o = {"record_id": rid, "status": "check" if fails or unknown else "ok", "model": model, "prompt_hash": prompt_hash(),
```

SCHEMA (lines 85-87) does not set minItems on sentences. If the model returns an empty sentences array (or sentences with blank text), check() returns no unknown IDs and no failed numbers, so line 204 marks the record 'ok' with an empty summary string, allowing a blank summary to pass the gate onto the study page.

**Fix:** Require non-empty summary text for status 'ok' — e.g. mark status 'check' when fails or unknown or not any(s['text'].strip() for s in sentences) — and add minItems: 1 to SCHEMA.

### Summary cache key omits the paper's full text (raw) and title

`scripts/extraction/summarize.py:110` · data-safety · confidence 0.92

```
rec_hash = hashlib.sha256(record_text(m["record"]).encode()).hexdigest()[:10]
    ans = cached_call(cache, client, f"summary:1:{rec_hash}", S.SUMMARY_PROMPT, user, S.SUMMARY_SCHEMA, model=model,
                      max_tokens=16000)
```

The user prompt passed to the model includes title, record_text, and the full PDF text raw, and unlike extract.py (which runs text_guard), summarize_paper does not hash raw into the cache key. If a paper's PDF text layer is replaced (for example after OCR or replacing a corrupted file) without changing record_text, cached_call returns stale quotes from the old text layer that then fail verification or snap incorrectly against the new text.

**Fix:** Hash the full user message (including raw and title) into the cache key instead of only record_text(m["record"]).

### match stage labels coder_outcome with parked field outcome_name

`scripts/extraction/taxonomy.py:809` · bug · confidence 0.92

```
"coder_outcome": {"from": "outcome", "value": "outcome_id", "label": "outcome_name"}}},
```

In STAGES, the match stage (active in LABELS_STAGES) uses 'outcome_name' as the label field for coder_outcome. However, outcome_name is in PARKED (line 849) and omitted from the define stage (line 774 collects only outcome_id and outcome_finding) and every other stage, so coder outcomes have no outcome_name populated when matching model estimands. check_stages() misses this because line 910 checks only that (level, label) exists in VARIABLES rather than in an active stage.

**Fix:** Set coder_outcome's label to "outcome_finding" while outcome_name is parked (or unpark outcome_name and include it in the define stage), and update check_stages() to verify that match value/label fields are in `seen`.

### --summary mutates cache files and writes error rows if a paper's text file changed

`scripts/screening/fulltext_judge.py:477` · data-safety · confidence 0.92

```
(store_dir / f"{rid}.jsonl").rename(store_dir / f"{rid}.jsonl.stale-{side.read_text().strip()[:8]}")
```

Running with --summary (documented as "rebuild the summary from the cache only") sets client = None and still calls screen_paper() for every paper with a non-empty cache. If a paper's .txt file on disk changed since the run, lines 467-469 rename its cached .jsonl to .stale-... and overwrite .text, causing the subsequent cached_call() to miss the cache, crash on client=None, and overwrite the paper's summary entry with status "error: ...".

**Fix:** Pass a read-only flag (or check client is None) into screen_paper() so --summary never renames cache files or overwrites .text, and instead returns a non-destructive status (such as "stale" or "incomplete") when text_id mismatches or a cached call is missing.

### snap_quote rescues failed quotes at 0.8 similarity without human review, contradicting the 0.9 protocol

`scripts/screening/fulltext_judge.py:501` · inconsistency · confidence 0.92

```
rec.update(model_quote=q, quote=hit[0], page=hit[1], check="snapped")
```

The module docstring (lines 17-21) specifies that quotes must match at similarity >= 0.9 and that a quote not found is a failed quote: it is not shown to the judge and the paper goes to a human whatever its score. In screen_paper(), however, any quote failing check_quote() is passed to snap_quote() with a looser threshold SNAP = 0.8, replaced with text from any page of the paper, marked "snapped" (which is in FOUND), fed to the judge, and excluded from failed so human_review is not set. Combined with the _near() bug, this looser 0.8 fallback silently replaces the documented 0.9 check.

**Fix:** Either raise SNAP to NEAR (0.9) and document passage snapping (and decide whether snapped quotes should still trigger human_review), or update the docstring and protocol description to document the 0.8 snapping rule.

### Debounced notes handler drops edits on immediate export and clears visible text on quick toggle clicks

`scripts/screening/label_ui.py:117` · data-safety · confidence 0.92

```
let tmr=null;$('#notes').addEventListener('input',e=>{clearTimeout(tmr);tmr=setTimeout(()=>{const cur=load(r.id);cur.notes=e.target.value;save(r,cur)},400)});
```

Notes are only persisted after a 400ms timeout with no change/blur flush. Clicking export JSON or export CSV within 400ms of typing exports stale data from localStorage without the new note. Clicking a criterion toggle within 400ms calls load(r.id) (reading the old note) and render(), visibly wiping the newly typed text from the textarea before the detached timer fires.

**Fix:** Also flush notes synchronously on change/blur (cancelling tmr), and cancel/flush pending note saves before exporting or re-rendering.

### Anthropic batch errors and expirations are stored as settled runs instead of retried

`scripts/screening/llm_screen.py:425` · inconsistency · confidence 0.92

```
store.add(rid, int(k), None, f"batch:{res.result.type}", {})
```

In _collect(), non-succeeded Anthropic batch outcomes ('errored', 'expired', 'canceled') are written into the append-only store with an error field. Because Store.done() treats any stored error as settled unless --retry-errors is passed, transient server errors or 24-hour batch expirations are silently skipped on re-run rather than retried, leaving records with fewer than 5 runs. This is inconsistent with run_sync() (lines 376-378) and _collect_gemini() (lines 184 and 191-193), both of which omit transient/API errors from the store so the next invocation retries them.

**Fix:** Log expired, canceled, and transient errored batch items to stderr and skip store.add() so subsequent invocations automatically retry them.

### Entering coder name before clicking Export clears form state and downloads an empty export

`scripts/screening/n_sample.py:169` · data-safety · confidence 0.92

```
document.querySelector('#coder').addEventListener('change',load); load();
```

If a coder labels papers before filling in the #coder input, their work is saved under localStorage key 'n_sample:anon'. When they then type their name into #coder and click Export JSON or Export CSV, focus leaves #coder and fires 'change' before the button's 'click' handler runs; load() switches st to the empty 'n_sample:<name>' key, clears the form, and exportJson()/exportCsv() immediately exports an empty label set.

**Fix:** Persist labels under a fixed page key independent of #coder (storing the coder name separately), or in load() migrate non-empty 'anon' labels when switching to an empty named key instead of overwriting st with {}.

### Keyless OpenAlex date-window splitting uses date.today(), breaking cross-day resume

`scripts/search/institutional_search.py:199` · data-safety · confidence 0.92

```
b = date.fromisoformat(m2.group(1)) if m2 else date.today()
```

When a keyless OpenAlex query exceeds 10,000 results without an explicit to_publication_date, _oa_pages sets the upper bound b to date.today() and stores child resume state under state_dir / f'{wa}_{wb}' (line 210). Because keyless quota is 100 pages per day, resuming the command on the next calendar day (as the RateLimitError message instructs) changes b (and every other day shifts mid), changing the child state directory names and query filters so previously saved pages are ignored and re-fetched from scratch.

**Fix:** Pass an explicit to_publication_date:{d1} from the caller (or persist the initial upper bound b in state_dir on the first split and reload it on resume) so split boundaries and child state directory names are stable across days.

### Manual search links hardcode 2022-01-01 / 2022 instead of blocks.json window

`scripts/search/worksheet.py:54` · inconsistency · confidence 0.92

```
("date-filter_by", "date_range"), ("date-from_date", "2022-01-01"),
```

markdown() prints 'Window: from {blocks["date_from"]}.' (line 134), and variants can also have frozen windows in blocks.json. However, arxiv_url() hardcodes 'date-from_date': '2022-01-01' (line 54) and s2_url() defaults date_from='2022' (line 71), and neither markdown() (lines 143, 146) nor main() (lines 197, 198) passes blocks['date_from'] or frozen_window(). Changing blocks['date_from'] or using a frozen window leaves the generated browser URLs querying from 2022-01-01 / 2022- with no end date.

**Fix:** Parameterize arxiv_url() and s2_url() with date_from (and optional date_to) and pass each variant's frozen_window(v, blocks) or (blocks['date_from'], None) from markdown() and main().

### Shared % scale mode overrides Microsoft's scale to hardcoded 0.35, mislabels its header, and silently truncates bars

`dashboard/js/adoption.js:1450` · inconsistency · confidence 0.90

```
else if (state.scaleMode === "shared" && p.key === "ms") maxVals[p.key] = 0.35;
```

Selecting 'Shared % scale (0-30%)' also forces Microsoft's non-percentage applicability column to maxVals.ms = 0.35 and prints 'max 0.350' in its header (line 1474) even though that is not the column's actual maximum. Furthermore, line 1506 (Math.min(1, val / maxVals[p.key]) * barMaxW) silently truncates any % major group above 30% or Microsoft score above 0.35 to 100% bar width with no overflow cue (the same silent truncation occurs in drawRegionOccBars lines 2056/2068-2069 at 28% and line 2088 at 10%).

**Fix:** In shared mode, compute the shared % ceiling as Math.max(30, ...max across the three % platforms) so no bar is clipped and show that ceiling in the header; leave Microsoft on its true data max (or label its scale '0-0.35' only when >= the true max).

### Unguarded a.occ.slice(0, 5) throws TypeError if a country has Anthropic KPIs without occupation rows

`dashboard/js/adoption.js:2471` · bug · confidence 0.90

```
const occList = state.anthShowAllOcc ? a.occ : a.occ.slice(0, 5);
```

Line 2472 checks 'a.occ && a.occ.length > 5', showing a.occ can be missing/null for countries that pass Anthropic's overall sample floor without occupation-level rows, yet line 2471 calls a.occ.slice(0, 5) and line 2488 reads a.occ.length without guarding a.occ. Selecting such a country throws a TypeError and fails to render the country profile.

**Fix:** Normalize 'const occ = a.occ || [];' before slicing and reading length (lines 2471-2472 and 2488-2490).

### Early/late half split cuts arbitrarily through tied dates without a deterministic tie-breaker

`dashboard/js/calc/over-time.js:42` · methods · confidence 0.90

```
const half = Math.floor(pts.length / 2), early = pts.slice(0, half), late = pts.slice(half);
```

Line 41 sorts pts solely by a.w.t - b.w.t with no secondary tie-breaker, and line 42 slices at Math.floor(pts.length / 2). Ties on w.t are common: year-only papers all map to YYYY-07-01, month-only papers to YYYY-MM-15, and in countBy === 'estimates' multiple estimates from the same paper share the exact same timestamp. The boundary split therefore divides tied dates (and single papers' estimates) arbitrarily by input row order, changing the reported early/late shares and allowing early.upTo to equal late[0].w.t.

**Fix:** Add a deterministic secondary sort key (or split at a date boundary so all tied observations at the median date fall on a defined side, and document the boundary convention clearly when early.upTo coincides with tied dates).

### modeRows selects one headline across all outcome kinds and lets g-only rows shadow pct rows

`dashboard/js/calc/percent.js:15` · inconsistency · confidence 0.90

```
return underMode(mode === "main" ? contrasts.filter((d) => d.pct || d.g) : contrasts, mode);
```

For papers without a headline file (d.headline === undefined), calling underMode once across all contrasts groups by `${d.rec.id}|${d.task}` across all outcome kinds—unlike directionRows (which runs underMode per outcome kind), complexity.js's g/direction branches, and headlines.py's one-per-outcome-kind-x-task rule—so a task with both time and quality estimates loses all but one kind. Worse, filtering d.pct || d.g before pickHeadlines allows an estimate with only d.g (no d.pct) to win pickHeadlines and then be dropped by all.filter((d) => d.pct) in percentFigure and complexity.js (as === 'pct'), silently omitting a task that has a valid percent-change estimate.

**Fix:** Run underMode per outcome kind (as in directionRows), and for percent-scale views pick fallback headlines among rows with d.pct (not d.pct || d.g).

### Uncorrected Gaussian kernel density biases recent arrival rates downward by up to 50%

`dashboard/js/charts/over-time.js:80` · methods · confidence 0.90

```
const dens = series.map((s) => ({ ...s, v: months.map((t) => ({ t, v: d3.sum(s.pts, (p) => Math.exp(-0.5 * ((t - p.w.t) / bw) ** 2)) / (bw / (30.4 * 864e5) * Math.sqrt(2 * Math.PI)) })) }));
```

The arrival-density curve (studies or estimates per month) uses an unbounded Gaussian kernel with standard deviation bw = 61 days (~2 months) evaluated up to t1, the latest observed date, without boundary correction. Because no studies can be observed after t1 (or before t0), up to half the kernel mass of recent observations leaks into the unobserved future, pulling the plotted rate down by up to ~50% across the most recent 2 to 4 months and making a steady or rising publication rate appear to decline.

**Fix:** Apply boundary correction over [t0, t1], such as reflecting points across t0 and t1 or dividing the density at each month t by the Gaussian kernel mass falling inside [t0, t1].

### pooledData better_direction_note omits non-time downward outcomes such as errors

`dashboard/js/charts/pooled.js:120` · inconsistency · confidence 0.90

```
estimator: SHORT[est], rho: meta.rho, better_direction_note: "percent in the better direction: a reduction for time taken, an increase otherwise",
```

Line 33 and the reader-facing caption on line 45 treat any outcome with direction === "down" (including errors) as a reduction, whereas better_direction_note in pooledData tells scripts/analysis/section_summary.py that only "time taken" is a reduction. If an error-rate measure is pooled, the note contradicts its per-kind better field ("reduction") and can mislead the generated section overview.

**Fix:** Align better_direction_note with line 45, e.g. "percent in the better direction: a reduction for time and error outcomes (where better is 'reduction'), an increase otherwise".

### Tooltip hides the name of a single overflow category folded into the Other bar

`dashboard/js/charts/timeline-bars.js:98` · bug · confidence 0.90

```
if (k !== "other" || folded.length < 2) return { title: nameOf(k), values };
```

In the 'All papers' view, when a dimension has exactly SLOTS.length + 1 named categories and no raw 'other' category, the sole overflow category is folded into the 'Other' bar and folded has length 1. Because line 98 skips the breakdown whenever folded.length < 2, hovering over the 'Other' bar only shows 'Other' and the paper count, leaving the reader with no way to see which category was folded into it.

**Fix:** Record each folded entry's raw key k and skip the breakdown only when folded consists solely of the raw 'other' category (folded.length === 1 && folded[0].key === 'other'), or show the single folded category's name in the tooltip.

### Over-time headers count undated papers omitted from bars, and interpretation breaks on 0/1 years or 0 panels

`dashboard/js/charts/timeline-bars.js:109` · inconsistency · confidence 0.90

```
const head = document.createElement("div"); head.className = "multiples-head"; head.textContent = `All papers (${papers.length})`; body.appendChild(head);
```

Lines 76, 107, and 134 explicitly filter out papers whose yearOf(p) is empty, yet drawYearTotals displays All papers (${papers.length}) (line 109) and drawMultiples displays ${groups.get(k).length} (line 141). If any paper lacks both year and date, the bar counts will not sum to those heading totals. In the same view, if no papers have a year (byYear.length === 0), line 78 throws TypeError reading first[1] on undefined; if all dated papers share one year (byYear.length === 1), line 78 repeats the same year ('N papers published in YYYY and N in YYYY'); and if no category reaches MIN papers (big.length === 0), line 129 still appends the 'By category' subheading and line 78 still describes panels that were never drawn.

**Fix:** Use the count of dated papers in the over-time headings (or note the number of undated papers), handle byYear.length === 0 and byYear.length === 1 in the interpretation text, and only render the 'By category' heading and panel explanation when big.length > 0.

### document.querySelector(location.hash) throws on record IDs with dots/slashes or invalid fragments

`dashboard/js/papers-page.js:38` · bug · confidence 0.90

```
if (location.hash) { const el = document.querySelector(location.hash); if (el) el.scrollIntoView(); }
```

Anchors are built as p-${p.rid} (line 11). If a record ID contains a dot (such as an arXiv identifier like 2401.12345) or a slash, or if a visitor loads the page with any non-CSS-selector hash fragment, document.querySelector(location.hash) throws a DOMException SyntaxError. Because this runs inside main(), the error jumps to main().catch() on line 41 and overwrites #status with "Could not load the release" even though the page loaded.

**Fix:** Look up the target element by ID instead of CSS selector: const id = decodeURIComponent(location.hash.slice(1)); const el = document.getElementById(id); if (el) el.scrollIntoView(); (guarding decodeURIComponent against malformed percent-encoding).

### d3.tree layout width becomes negative on viewports narrower than 468px

`dashboard/js/taxonomy.js:30` · bug · confidence 0.90

```
const layout = d3.tree().size([H - 30, W - 420]);
```

Line 28 computes W = Math.min(1080, root.clientWidth - 48). On mobile or narrow windows where root.clientWidth < 468, W - 420 is negative, inverting the horizontal d3.tree layout so depth-2 leaves render to the left of their categories and clip off-screen. If root.clientWidth <= 48, the SVG viewBox width itself becomes zero or negative.

**Fix:** Clamp W to a safe minimum (e.g. const W = Math.max(560, Math.min(1080, root.clientWidth - 48));) or clamp the tree width to Math.max(120, W - 420).

### Routing sample-size threshold says 'below 200' instead of '200 or fewer'

`dashboard/methods.html:147` · inconsistency · confidence 0.90

```
A paper is routed only when its record contradicts an inclusion criterion (every extracted size below 200, no no-AI reference arm, no performance outcome, no identification), when a headline estimate scores high on the checks, or when a coder flags it: 15 papers.
```

The inclusion criterion is strictly more than 200 people (N > 200, with 200 or fewer excluded), as stated in dashboard/methods.html lines 42, 64, 66, and 68 and dashboard/suggest.html line 30. Saying 'every extracted size below 200' (N < 200) is off by one at N = 200. Inspecting scripts/extraction/route.py is needed to confirm whether this is only a prose error or also an off-by-one bug (< 200 instead of <= 200) in the routing rule itself.

**Fix:** Change 'every extracted size below 200' to 'every extracted size 200 or under' (or 'at most 200'), and verify that scripts/extraction/route.py checks <= 200 rather than < 200.

### Cohen's kappa returns 1.0 when pe == 1, inflating median kappa

`labeling/compare.py:48` · methods · confidence 0.90

```
return (po - pe) / (1 - pe) if pe < 1 else 1.0
```

When all observations of a categorical field take a single constant value for both model and human, expected chance agreement pe equals 1 and Cohen's kappa (po - pe) / (1 - pe) is mathematically undefined (0/0) because there is no variance to measure beyond-chance agreement. Returning 1.0 inserts 1.0 into kappas on line 96 for constant fields with at least 20 observations and biases statistics.median(kappas) on line 104 upward.

**Fix:** Return float('nan') when pe >= 1 in kappa(), and filter NaN values before taking the median on line 96: kappas = [k for a, b in by_field.values() if len(a) >= 20 and not math.isnan(k := kappa(a, b))].

### Unjudged pairs are recorded as ties and counted in fully_judged triads

`labeling/complexity/pairwise/full_neon/audit.py:81` · bug · confidence 0.90

```
outcome[(i, j)] = 1 if s > 0 else (-1 if s < 0 else 0)
```

Lines 77-78 guard against missing judgments in res, but if both p{k} and p{k}r are absent from res for a pair (i, j), s remains 0 and line 81 still inserts outcome[(i, j)] = 0. Line 87 then adds (i, j) to adj, causing any triad containing that unjudged pair to be counted in fully_judged.

**Fix:** Track whether at least one of p{k} or p{k}r was present in res and skip assigning outcome[(i, j)] when neither judgment exists.

### Unweighted mean of per-paper variances biases within_paper variance ratio

`labeling/complexity/pairwise/full_neon/audit.py:135` · methods · confidence 0.90

```
within = float(np.mean([np.var(v, ddof=1) for v in multi])); total = float(np.var(list(mean.values()), ddof=1))
```

within averages each multi-task paper's sample variance with equal weight, giving a 2-task paper (1 df) the same weight as a paper with 5 tasks (4 df), while total weights every task equally across all papers. When papers have unequal numbers of tasks, this differs from the pooled within-paper variance (ANOVA MS_within) and distorts within / total.

**Fix:** Compute the degrees-of-freedom-weighted pooled within-paper variance: sum((len(v) - 1) * np.var(v, ddof=1) for v in multi) / sum(len(v) - 1 for v in multi).

### Summary banner attributes all atomic claims (including discussion claims) to abstract sentences

`labeling/headline_plan/trial_page.py:210` · inconsistency · confidence 0.90

```
<div class="band"><b>{len(d['units'])} units</b> from {len(d['tasks'])} tasks, {len(d['outcomes'])} measures and {len(d['estimands'])} estimands · <b>{len(d['atomic_claims'])} atomic claims</b> from {sum(1 for s in d['abstract_sentences'] if s['kind'] == 'result')} abstract sentences, {n_num} with a number · <b>{len(d['chains'])} number chains</b>, {n_ver} verified in code · units with a headline 
```

As shown on line 161 (a.get('source') == 'discussion'), d['atomic_claims'] contains both abstract claims and discussion claims. Counting len(d['atomic_claims']) and n_num alongside 'from N abstract sentences' misstates the abstract-claim count whenever the discussion contributes claims for units not covered by the abstract.

**Fix:** Separate abstract and discussion claim counts (for example, filter a.get('source') != 'discussion' for the abstract count and report discussion claims separately) or reword the banner to state that the total includes discussion claims.

### kappa() returns 1.0 when chance agreement pe == 1, conflicting with kap() and Cohen's kappa definition

`screening/abstract/T1/compare.py:79` · methods · confidence 0.90

```
return 1.0 if pe == 1 else (po - pe) / (1 - pe)
```

When both raters assign every record to the same single class (pe == 1, po == 1), Cohen's kappa is undefined (0/0) because there is no rating variance beyond chance. Returning 1.0 prints kappa = 1.00 in LaTeX tables, which is plausible in the decoy panel of t1_followup.tex (30 high-scoring keeps where model and reader may both answer true on all 30 records for a criterion). This also contradicts the duplicate kap() helper in gold_table (line 394), which returns float("nan") when pe == 1.

**Fix:** Return float("nan") in kappa() when pe == 1, remove the duplicate kap() in gold_table in favor of kappa(g, m, classes=(True, False)), and format NaN kappa cells cleanly (e.g. "--") in LaTeX tables.

### Mann-Whitney test treats repeated outcomes from the same study and task as independent

`scripts/analysis/cx_expertise.py:72` · methods · confidence 0.90

```
eq = [r for r in rows if r["verdict"] in ("equalizing", "experts")]
```

expertise_units.json contains one unit per study and kind of outcome (docstring line 2), so a single study/task with multiple measured outcomes contributes multiple rows to eq with identical task-complexity values. Running stats.mannwhitneyu directly on eq treats these clustered observations as independent, inflating effective sample size and producing anti-conservative p-values.

**Fix:** Aggregate to one observation per study-task (or per study) before running the rank test, or use a cluster-aware test/permutation stratified by study.

### previous_record silently ignores missing --previous file and can pick a later same-day release

`scripts/analysis/section_summary.py:253` · bug · confidence 0.90

```
return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
```

If a user explicitly passes --previous R0 and labeling/synthesis/<section>/R0.json does not exist (typo or unwritten release), previous_record() silently returns None, causing --write to run LLM calls and save an overview with previous=None and empty changes/dropped. Additionally, when --previous is omitted, line 255 filters c['date'] <= release_info(rel)['date'] using 10-character dates and selects max by (date, written_at), so re-running an earlier same-day release picks a newer same-day release as its predecessor.

**Fix:** Raise SystemExit when prev is explicitly specified and p does not exist; when auto-selecting, compare full ISO created_at timestamps with strict '<' rather than 10-character dates with '<='.

### Outcomes already in SD units (self.in_sd) fail on cell means and use inconsistent scales

`scripts/analysis/team_vs_solo.py:92` · inconsistency · confidence 0.90

```
if ca and cb and ca["mean"] is not None and cb["mean"] is not None and self.sp:
```

Line 151 treats oc.in_sd as having a valid scale (incrementing scale_set), and line 104 returns contrast effects directly as g when self.in_sd is True. However, Outcome.scale never checks self.in_sd. Consequently: (1) if an outcome with measure_unit in ('sd', 'sds', 'sd units', 'standard deviations') has cell means but no SDs or contrast SEs, self.sp is None and line 92 skips the cell means, dropping the outcome despite counting it as scaled; (2) if the outcome has cell means plus a regression contrast with SE (shrunk by controls so step 2 yields sp < 1), line 92 divides already-standardized means by sp < 1 while any pair falling through to line 104 uses c['effect'] unscaled.

**Fix:** In Outcome.scale, when self.in_sd is True (and no human-arm SDs are provided, or unconditionally to match line 104), return (1.0, "the outcome's own SD units") before step 2.

### Empty normalized quotes vacuously pass verification and long quotes are only checked to 100 chars

`scripts/audit.py:96` · bug · confidence 0.90

```
if norm(quote)[:100] in window:
```

If a non-empty quote consists solely of characters stripped by norm() (for example punctuation or dashes like '...' or '-'), norm(quote)[:100] is '', and '' in window evaluates to True even when window is empty (nonexistent page), falsely counting the quote as verified. Furthermore, truncating to [:100] skips verifying everything after the 100th normalized character, so altered numbers or hallucinated text later in a longer quote pass silently.

**Fix:** Guard against empty normalized quotes (treat not norm(quote) as a failure rather than a match) and, if truncation is retained for robustness, verify a sliding or multi-segment check (or the full normalized quote) so trailing estimates are not ignored.

### Generated standalone HTML omits DOCTYPE and UTF-8 charset declaration

`scripts/build_page.py:119` · bug · confidence 0.90

```
PAGE = """<title>Task Complexity Atlas</title>
```

The HTML output begins directly with <title>, omitting <!DOCTYPE html>, <html>, <head>, <meta charset='utf-8'>, and a viewport meta tag. Because the script writes UTF-8 characters including em-dashes, middle dots, and accented author names (such as Roldan-Mones with accents), opening overview.html locally from disk or from a server without an explicit UTF-8 Content-Type header triggers quirks mode and renders non-ASCII characters as mojibake.

**Fix:** Prepend '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' before <title>, close </head><body> before <div class="wrap">, and close </body></html> at the end of PAGE.

### download() misidentifies the release folder when a flat export zip contains one subdirectory

`scripts/dashboard/build.py:160` · bug · confidence 0.90

```
top = sorted({p.split("/")[0] for p in z.namelist() if "/" in p})
    folder = top[0] if len(top) == 1 else None
    out = DATA / folder if folder else None
```

Filtering z.namelist() with 'if "/" in p' ignores root-level files such as release.json. If a flat release zip contains root files plus a single subdirectory (for example, tables/), len(top) is 1, so download() treats that subdirectory name as the release folder, removes dashboard/data/<subdir>, and writes the release there instead of dashboard/data/<slug>-v<number>.

**Fix:** Only treat top[0] as a wrapper folder when every archive entry is under it: check all('/' in p for p in z.namelist()) before setting folder = top[0].

### download() deletes the entire release folder and wipes external sidecars on release reuse

`scripts/dashboard/build.py:167` · data-safety · confidence 0.90

```
if out.exists():
        shutil.rmtree(out)
```

When cut_release() receives HTTP 409 ('nothing changed since release vN; reusing it') or build.py is run with --no-import, download() runs shutil.rmtree(out) on the existing release directory before unpacking the zip. Because build.py only recreates studies.json and subgroups.json, all other sidecars in dashboard/data/<release>/ (exclusions.json, estimates.json, meta.json, complexity.json, ref_means.json, task_types.json) are silently destroyed, leaving the dashboard incomplete or without exclusions until every sidecar script is re-run.

**Fix:** Overwrite only the files present in the release zip (or skip re-extracting when out already exists and its release.json content_sha matches the reused release) instead of deleting the entire directory.

### studies.json is built from all files in IMPORT_PILOT rather than the papers in the release

`scripts/dashboard/build.py:242` · bug · confidence 0.90

```
every = sorted(p.stem for p in M.IMPORT_PILOT.glob("*.json"))          # the sidecar covers every paper imported, not only this run's
        k = studies_sidecar(M.IMPORT_PILOT, every, out)
```

M.IMPORT_PILOT retains import files from earlier runs and is not pruned when papers are added to SAME_PAPER or filtered by both_arms_ai, or when an ingest fails. Globbing M.IMPORT_PILOT therefore writes excluded or un-ingested papers into dashboard/data/<release>/studies.json, making the sidecar inconsistent with the release tables and feeding stale records to downstream scripts like ref_means.py and exclusions.py.

**Fix:** Build every from the documents actually present in the released Metalens dataset (e.g., from /api/documents for dataset ds or the downloaded release metadata) rather than globbing M.IMPORT_PILOT.

### Full-read exclusion tally crashes on unmapped criteria and can double-count audited exclusions

`scripts/dashboard/screening_flow.py:91` · bug · confidence 0.90

```
for r in aud.values():
        if r["full_text_decision"] == "exclude":
            crit_out[FULL_READ_REASON[r["failing_criterion"]]] += 1
```

FULL_READ_REASON (line 32) only maps 'sample size' and 'work outcome', so indexing FULL_READ_REASON[r['failing_criterion']] raises KeyError if any audited paper in a future update fails full-text review on AI treatment or comparison design. In addition, the loop iterates over all of aud.values() without restricting to records in sc or excluding records already counted by lines 86-89 (min judge score < 0.05 and passed_on != 'yes'), so a judge-excluded paper that also has full_text_decision == 'exclude' in labels_reference.csv is counted twice.

**Fix:** Include all full-text criteria in FULL_READ_REASON with a .get() fallback, and only tally records in sc that were not already counted in the judge-exclusion loop on lines 86-89.

### base_rows only indexes vs_arm=None rows, breaking checks on contrasts against non-baseline arms

`scripts/extraction/checks.py:427` · bug · confidence 0.90

```
if value_of(r.get("vs_arm")) is None:
```

In both structure (lines 305-311, 345) and plausibility (lines 402-405, 450), base_rows only records rows with vs_arm is None. In multi-arm tasks that include a contrast between two non-baseline arms (e.g., ai_vs_ai for T2 vs T1, where T1's own row has vs_arm='C'), base_rows.get((vs, k)) returns None. structure then emits a false no_baseline_row warning and skips sign_disagrees, and plausibility skips percent_as_proportion, percent_vs_means, sign_disagrees, effect_vs_means, and hedges_g.

**Fix:** Index baseline (vs_arm is None) rows first, then fall back to any row for arm == vs with the same (measure, subgroup, horizon) key that carries a non-None mean (or sd/n), since r['mean'], r['sd'], and r['n'] always describe r['arm'].

### BOILERPLATE regex with re.I truncates abstracts when a normal sentence starts with common words

`scripts/extraction/claims.py:66` · bug · confidence 0.90

```
BOILERPLATE = re.compile(r"^(Open Access|Funding:|Supplemental Material|Copyright|History:|Keywords?\b|JEL\b|©|Received\b|Accepted\b|Description\b|Editor.s summary)", re.I)
```

In cut() (lines 196-198), any abstract sentence matching BOILERPLATE triggers break, discarding that sentence and all subsequent sentences of the abstract (typically the results). Because BOILERPLATE uses re.I and matches bare words without colon or metadata context ('Open Access', 'Accepted', 'Received', 'Copyright', 'Description'), genuine abstract sentences beginning with e.g. 'Open access models...', 'Accepted submissions...', 'Received emails...', or 'Copyright rules...' silently truncate the abstract—even when the abstract came from the pool.

**Fix:** Require metadata structure for prose-ambiguous tokens (e.g. 'Received\s*(?::|\d)', 'Accepted\s*(?::|\d|for\s+publication)', 'Description\s*:', 'Copyright\s*(?:©|\(c\)|\d{4})', 'Open Access\b\s*(?:This article|[.:|])') and apply BOILERPLATE only when abstract['source'] == 'pdf'.

### accepted_row_edited ignores numbers deleted or newly filled in by the coder

`scripts/extraction/coder_checks.py:207` · bug · confidence 0.90

```
changed = [f for f in NUMS if f in v and v.get(f) is not None and val(r.get(f)) is not None and not same_number(val(r.get(f)), v.get(f))]
```

Because line 207 requires both v.get(f) is not None and val(r.get(f)) is not None, accepted_row_edited (a kind="data" observation used by the evaluation) is not recorded when a coder clears a spurious model-extracted number (v.get(f) is not None, val(r.get(f)) is None) or fills in a missing number on a column present in v (v.get(f) is None, val(r.get(f)) is not None). This undercounts coder corrections to model-copied estimates.

**Fix:** For each f in NUMS with f in v, treat the cell as changed whenever (v.get(f) is None) != (val(r.get(f)) is None) or (v.get(f) is not None and not same_number(val(r.get(f)), v.get(f))).

### num() permits Infinity/-Infinity, breaking browser JSON.parse

`scripts/extraction/dashboard.py:43` · bug · confidence 0.90

```
return None if math.isnan(v) else v
```

num() filters out NaN but returns float('inf') or float('-inf') unchanged (which can arise in results.csv if an effect size g was computed with zero pooled SD). Python's json.dumps on line 156 defaults to allow_nan=True and emits bare Infinity, which is invalid JSON and causes JSON.parse() on line 134 to throw a SyntaxError, rendering the entire dashboard blank.

**Fix:** Change line 43 to 'return v if math.isfinite(v) else None' and sanitize non-finite floats before serializing with json.dumps(..., allow_nan=False).

### pool_runs puts the losing medoid's quote-group items before the winning run's items

`scripts/extraction/extract.py:384` · bug · confidence 0.90

```
h[f"{qg}_items"] = list(dict.fromkeys((h.get(f"{qg}_items") or []) + (src_h.get(f"{qg}_items") or [])))
```

When non-medoid runs win the majority vote on a result row's numeric fields (src_h is not h), line 384 keeps the losing medoid's f'{qg}_items' first and appends the winning run's items after them. items_to_quotes (lines 262-263) then sets the row's quote and page (r[qk], r[pk]) from ids[0], attaching the losing run's passage and page number even when the non-medoid runs won every field in that quote group.

**Fix:** Collect quote-group items only from runs that won at least one field in that group, or place src_h's items before h's items so the winning run's item is first.

### --from-passages uses full-text single-call estimate() and file-existence cache detection

`scripts/extraction/extract.py:535` · inconsistency · confidence 0.90

```
tin, tout, usd = estimate(fresh, a.model)
```

When --from-passages is passed, main() still calls estimate(fresh, a.model), which estimates a single full-text call (S.system_prompt(), load_text(rid), and 1x 9000 output tokens) instead of 2 to 3 calls using S.passage_system_prompt() and items_text(p), understating output/thinking tokens and cost by roughly 2-3x in --estimate and the confirmation prompt. In addition, line 533 treats a paper as cached whenever {rid}.jsonl exists, even if only judge:1 ran before an interruption or the entries belong to an older p['prompt_hash'], which can skip the confirmation prompt when fresh appears empty.

**Fix:** Update estimate() and the cached-paper check to branch on a.from_passages, using S.passage_system_prompt(), items_text(p), at least 2 runs per paper, and checking for the required judge cache keys inside the JSONL.

### apply_match() can inject stale or nonexistent estimand IDs into alignment

`scripts/extraction/match_runs.py:183` · bug · confidence 0.90

```
if a not in al["estimands"] and b not in taken_b:
```

`apply_match()` only verifies that `a` and `b` are not already in `al["estimands"]`, without checking that `a` is in `al["estimands_only_primary"]` and `b` is in `al["estimands_only_run"]`. If `match.json` is stale after an extraction rerun or edit, nonexistent estimand IDs from `mt["pairs"]` are inserted into `al["estimands"]` and counted in the returned total `n`.

**Fix:** Precompute `only_p = set(al["estimands_only_primary"])` and `only_r = set(al["estimands_only_run"])` before the loop and guard the insertion with `if a in only_p and b in only_r and a not in al["estimands"] and b not in taken_b:`.

### merge.py skips plausibility and measure_kinds checks on final records

`scripts/extraction/merge.py:398` · inconsistency · confidence 0.90

```
issues = C.structure(rec) + C.categories(rec) + relabel_issues
```

merge.py's docstring states that checks are re-run on the final records and that --strict exits 1 when a final record fails a check. Because line 398 runs only C.structure(rec) and C.categories(rec), coder-edited values that fail C.plausibility(rec) (e.g., negative SD/SE, percent change below -100, implausible |SMD|) or C.measure_kinds(rec) are never caught, and negative SDs are silently squared inside hedges_g() on line 275.

**Fix:** Include C.plausibility(rec) and C.measure_kinds(rec) in line 398, and reject negative s1 or s2 in hedges_g().

### exhibit_key truncates dotted exhibit numbers and fails on Roman or dotted labels with unpunctuated panel suffixes

`scripts/extraction/metalens.py:412` · bug · confidence 0.90

```
m = re.match(r"^(fig|table) ([a-z]?\d+[a-z]?)", s)
```

Because the regex does not handle dotted numbers, Roman numerals, multi-letter appendix prefixes, or panel suffixes without a comma, exhibit_key('Table 1.1') and exhibit_key('Table 1.2') both truncate to 'table 1' (colliding distinct exhibits), while exhibit_key('Table A.1 Panel B') or exhibit_key('Table II Panel A') fail to match the regex and return the full string instead of 'table a.1' or 'table ii'. In split_items() (lines 513, 519, 523), a mismatch between an estimate's source string and the exhibit's id drops the exhibit from the coder's evidence pane in the values workflow.

**Fix:** Strip trailing panel/part suffixes (e.g. regex removal of '\bpanel\b.*' and parenthetical notes) and match dotted numbers, multi-letter prefixes, and Roman numerals, e.g. r'^(fig|table) ([a-z]*\d+(?:\.\d+)?[a-z]?|[ivxlcdm]+)\b'.

### triage overwrites runs_found and runs_of across multiple rows for the same estimate_id

`scripts/extraction/pass_checks.py:729` · bug · confidence 0.90

```
found, of = rn.get("found"), rn.get("of")
```

When an estimate_id has multiple result rows in record.json (e.g. a contrast row and a reference-arm row, which line 716 explicitly handles), each non-empty _runs dict overwrites found and of. If an earlier row was missing in some runs (e.g. found=1, of=3) and a later row has found=3, of=3—or has only an 'alt' key without 'found'/'of'—the later row overwrites found and of, silently clearing missing and dropping 2 points from the estimate's triage score.

**Fix:** Only update found and of when rn.get('found') is not None and rn.get('of') is not None, and keep the worst-case (minimum found/of ratio or minimum found) across all rows in rs so any missing run sets missing = True.

### read_exports dict ordering allows an older export to overwrite a newer re-export

`scripts/extraction/pull.py:307` · data-safety · confidence 0.90

```
out[(coder, mode, title)] = (f, d, kind)
```

read_exports iterates JSON files in ascending mtime order and stores entries in a dict keyed by (coder, mode, title). Because updating an existing key in a Python dict preserves its original insertion position, if export A (title1) exists at t=1, export B (title2, same coder and mode, e.g. a release export or a file without title falling back to f.stem) exists at t=2, and a newer export A (title1) is added at t=3, title1 stays before title2 in out. When main() iterates out.items() and writes to the same output path ({rid}.{coder}.{mode}.json or {rid}.{coder}.json), the older export B (t=2) overwrites the newer export A (t=3).

**Fix:** Sort the returned entries by f.stat().st_mtime ascending (or pop and re-insert on update so the newest file is always last), or deduplicate by (coder, mode) if only one export per coder and workflow should win.

### all_records crashes if SPLIT directory is absent and falls back to stale legacy records

`scripts/extraction/records.py:37` · bug · confidence 0.90

```
for d in sorted(SPLIT.iterdir()):
```

First, if labeling/split/ does not exist, SPLIT.iterdir() raises FileNotFoundError (unlike MODEL_DIR.glob('*.json') on line 33 or runs_of on line 49, which tolerate missing directories). Second, if a paper has a legacy MODEL_DIR/<rid>.json with status 'done' and a newer SPLIT/<rid>/record.json with status != 'done' (e.g. 'failed'), line 41 skips updating out, leaving the stale MODEL_DIR record in out even though load_record(rid) returns the SPLIT record; this violates the docstring ('the split record winning') and makes all_records disagree with load_record.

**Fix:** Guard the loop with 'if SPLIT.exists():', and when a SPLIT record exists for rid with a non-matching status, pop rid from out instead of keeping the legacy MODEL_DIR record.

### needs_of mismatches full-sample subgroup synonyms and mishandles empty-string vs_arm

`scripts/extraction/ref_means.py:79` · bug · confidence 0.90

```
base[(V(r.get("arm")), norm_s(str(V(r.get("measure")) or "")), norm_s(str(V(r.get("subgroup")) or "")), norm_s(str(V(r.get("horizon")) or "")))] = r
```

Line 33 defines FULL to treat None, '', 'full sample', 'all', 'overall', 'pooled', and 'total' as full-sample, and line 76 restricts contrasts to FULL(subgroup). Yet lines 74 and 82 key base and k on raw norm_s(str(V(r.get('subgroup')) or '')), so if a reference row has subgroup None/'' while the contrast row has 'full sample' (or 'overall'), k misses base even though the reference mean is already present (unlike pull.ekey, which normalizes empty subgroup to 'full sample'). In addition, lines 73 and 76 check 'V(r.get("vs_arm")) is None' rather than 'not V(r.get("vs_arm"))' (contrast line 80 checking '(None, "")'), so a baseline row with vs_arm == '' is excluded from base and treated as a contrast with ref_arm == ''.

**Fix:** Normalize any subgroup satisfying FULL(s) to '' (or 'full sample') in both base and k, and check 'not V(r.get("vs_arm"))' on lines 73 and 76.

### --ids all reads a frozen complexity run's ids.txt instead of the current release

`scripts/extraction/ref_means.py:149` · data-safety · confidence 0.90

```
ids = [l.split("#")[0].strip() for l in (ROOT / "labeling/complexity/pairwise/full_neon/ids.txt").read_text().splitlines() if l.split("#")[0].strip()]
```

The --ids all mode ('for the analysis set') hardcodes the paper list from a single historical pairwise complexity run (labeling/complexity/pairwise/full_neon/ids.txt) rather than reading the current release or records.all_records(). As new papers are added to this living systematic review and new releases are cut, running ref_means with --ids all silently skips all newly added papers.

**Fix:** Build the ID list for --ids all from scripts.extraction.records.all_records() (or the current release directory specified by dashboard/data/config.json), filtered by exclusions.json.

### Optional quoted fields require non-nullable quote and integer page

`scripts/extraction/schema.py:77` · bug · confidence 0.90

```
props["page"] = {"type": "integer"}
```

In `field_schema()`, when `v["required"]` is `False`, `value` is typed as nullable so the model can output `null` for fields the paper does not report (`HEAD` line 241). However, lines 76-78 still type `quote` as `{"type": "string"}` and `page` as `{"type": "integer"}` and add both to `required` (unlike `extract_schema()` lines 111-112, which allow `null` for `stats_quote`/`stats_page` and `effect_quote`/`effect_page`). Under structured output decoding, the model cannot emit `null` for `quote`/`page` when `value` is `null` and is forced to fabricate an integer page number and string, which can pollute records or fail quote/page checks.

**Fix:** When `nullable` is `True`, type `props["quote"]` as `{"type": ["string", "null"]}` and `props["page"]` as `{"type": ["integer", "null"]}`, and note in `ANSWER` that `quote` and `page` should be `null` when `value` is `null`.

### without_abstract stops at the first blank line on multi-paragraph abstracts when tail wraps

`scripts/extraction/split.py:80` · bug · confidence 0.90

```
j = next((k for k in range(i + 1, min(len(lines), i + 80)) if not lines[k].strip()), min(len(lines) - 1, i + 30))
```

tail is built from the last six words of the abstract and searched within a single PDF line (lines[k]). Whenever those six words straddle a line break, j is None and line 79 falls back to the first blank line after i. On any multi-paragraph or structured abstract (e.g., Background / Methods / Results separated by blank lines), this stops after the first paragraph and leaves the rest of the abstract — typically including the results summary — in the text passed to the model while returning True.

**Fix:** Search for head and tail across adjacent line pairs (norm(lines[k] + " " + lines[k + 1])) so line-wrapped starts and endings are still located accurately; only fall back to a blank-line scan if the two-line search also fails, and keep scanning past blank lines while subsequent lines match an.

### cell_checks emits list-index paths (estimates[{i}]) while finish expects estimate_id paths

`scripts/extraction/split.py:1192` · inconsistency · confidence 0.90

```
out.append({"path": f"estimates[{i}]", "code": "cell_text_mismatch", "severity": "warn",
```

cell_checks formats issue paths using the 0-based list index i (estimates[{i}]), whereas finish() (lines 1173-1179) assumes estimates[...] issue paths from pass_checks.run_all contain estimate_id strings (matching re.match(r"estimates\[([^\]]+)\]", i["path"]).group(1) against r.get("estimate_id")). If pass_checks.py uses estimate_id, then cell_text_mismatch warnings will fail to match estimate rows in estimate_id-keyed consumers such as pass_checks.triage. Conversely, if pass_checks.py uses list indices like cell_checks, then lines 1173-1180 in finish() never match any sign_vs_text issue, failing to suppress corrected-sign warnings and failing to mark unverified signs (leaving contradicted estimates in pooled panels). Checking scripts/extraction/pass_checks.py settles which side disagrees with pass_checks.

**Fix:** Standardize on one identifier: if pass_checks.py uses estimate_id, change line 1150 to use est.get("estimate_id") or i; if pass_checks.py uses list indices, map indices to estimate_id in finish() lines 1173-1179.

### Cross-estimand estimate fallback matches empty row keys and can steal another estimand's cell

`scripts/extraction/stability.py:226` · bug · confidence 0.90

```
free = [c for c in all_run if id(c) not in used and row_key(c) == row_key(e) and same_val(c, e)]  # the same row and number, the column worded differently
```

Two issues affect the cross-estimand fallback in compare_estimates(): (1) Unlike pick() on line 209 (`if m is None and row_key(e)[1]:`), line 226 does not check that row_key(e)[1] is non-empty, so estimates citing an exhibit (such as a figure) with an empty row field match any estimate anywhere in that exhibit with an empty row and the same effect_value regardless of column or panel. (2) Because the cross-estimand fallback runs inside the same loop (lines 214-232) as within-estimand pick(), an earlier primary estimate can claim and mark `used` a run estimate belonging to a later primary estimate's aligned estimand, falsely marking the later estimate missing_in_run.

**Fix:** Match all primary estimates within their aligned estimand in a first pass, run the cross-estimand fallback only on the remaining unmatched estimates in a second pass, and guard line 226 with `and row_key(e)[1]`.

### compare_estimates() compares numeric fields as raw strings, flagging formatting/type differences as numbers_differ

`scripts/extraction/stability.py:233` · bug · confidence 0.90

```
diff = {k: m.get(k) for k in NUMS + ("role",) if str(e.get(k) if e.get(k) is not None else "") != str(m.get(k) if m.get(k) is not None else "")}
```

While same_val() (lines 194-202) compares effect_value as floats with tolerance, line 233 compares every field in NUMS by raw string equality. Equivalent JSON values parsed as int vs float (e.g., 0 vs 0.0, 100 vs 100.0) or differing in trailing zeros or commas ("0.50" vs 0.5) are flagged as numbers_differ, inflating estimates_differ and share_unstable_estimates and adding spurious runs_disagree warnings.

**Fix:** Compare numeric fields in NUMS using numeric equality (as in same_val(), falling back to normalized string equality for non-numeric values), reserving string comparison for "role".

### check() accepts an empty paragraph and fails to split sentences starting with digits or quotes

`scripts/extraction/synthesize.py:98` · bug · confidence 0.90

```
def check(paragraph, ids):
    sents = [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z\[])", paragraph.strip()) if x.strip()]
    problems = []
```

If the model returns an empty or whitespace-only paragraph, sents is empty, check() returns no problems, and line 167 caches the empty draft as ok = True. In addition, the lookahead (?=[A-Z\[]) fails to split sentences that begin with a digit or opening quote (e.g. "Time fell [rid:1]. 3 studies showed no gain."), allowing an uncited sentence to pass by merging with the previous cited sentence.

**Fix:** Return a problem when sents is empty, and widen the sentence-start lookahead to include digits and opening quotes (e.g. (?=[A-Z0-9\["“‘])) while guarding common abbreviations.

### --draw silently overwrites draw_<seed>.csv before the confirmation prompt

`scripts/extraction/task_card.py:188` · data-safety · confidence 0.90

```
p = OUT / f"draw_{seed}.csv"
    with p.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["record_id", "order", "seed", "release", "drawn_at"])
```

main() invokes draw(a.draw, a.seed, a.release) on line 241 before asking "proceed? [y/N]" on line 246, and draw() unconditionally opens draw_<seed>.csv with mode "w". Because --seed defaults to 20261124 and release_ids() reads the latest growing release, re-running --draw with the default seed overwrites the recorded paper set of earlier human rating rounds (draw_20261124.csv), even if the user answers N at the prompt.

**Fix:** Refuse to overwrite an existing draw_<seed>.csv unless an explicit overwrite flag is provided, and move the draw file write after user confirmation (or into a separate command).

### label_paper() treats agreement on missing entry_type or empty single_task label as settled

`scripts/extraction/task_label.py:136` · bug · confidence 0.90

```
top, n = Counter(key_of(a) for a in runs.values()).most_common(1)[0]
```

Line 137 checks only 'if n >= 2:', without verifying that the winning key has a non-empty entry_type (and a non-empty task_label when entry_type == 'single_task'). If two runs return empty dicts/missing entry_type or both return entry_type='single_task' with an empty task_label string, label_paper() marks the task settled_by='two runs' with entry_type=None or adopted=None, and annotate() writes None into record.json without emitting a warning.

**Fix:** Require n >= 2 and top[0] and (top[0] != 'single_task' or top[1]) before marking an entry settled; otherwise set entry = adopted = None and settled = 'unsettled'.

### SCALE regex in mask_numbers leaks result numbers and mangles decimal scale labels

`scripts/extraction/validation_imports.py:65` · bug · confidence 0.90

```
r"|(?:" + _END + r"\s*(?:to|-|–|—|−)\s*" + _END + r"\s*(?:-?\s*point)?\s*(?:scale|Likert|index|rating|rubric|range)\b)",  # 1-7 scale, 0 to 10 scale
```

In SCALE, branch 4 matches '<N>-<M> range' (leaving empirical ranges such as 'in the 10-20 range' unmasked) and has no leading word/decimal boundary, so a decimal scale such as '1.5-5 scale' matches starting at '5' and becomes '#5-5 scale'; similarly branch 1 matches '5-point' inside '3.5-point scale', turning it into '#5-point scale'. Branch 3 (line 63) also matches phrases like 'ratings from 3 to 5' or 'rated from 10 to 20' that report empirical results rather than measurement scales, leaking numbers into blind judgment imports.

**Fix:** Add a negative lookbehind (?<![\d.]) before _END and \d+ in SCALE (or allow decimals in _END), remove generic 'range' from branch 4, and restrict branch 3 so result-like phrases such as 'rated from N to M' are not exempted unless explicitly naming a scale.

### unsure verdicts counted as model failures in judgment(), inconsistent with check()

`scripts/extraction/validation_report.py:191` · inconsistency · confidence 0.90

```
if "→ no unit matched" not in str(r.get("sentence") or "") and r.get("verdict") not in (None, ""):
```

In check() (line 186), "unsure" answers are excluded from the precision denominator (if v in ("yes", "no")). In judgment(), "unsure" is a valid verdict on j_headlines (line 156) and on all five unit tables (line 153, where OK excludes "unsure"), yet "unsure" rows remain in the denominator and are tallied as False (model wrong), downward-biasing headline accuracy and unit precision.

**Fix:** Exclude r.get("verdict") == "unsure" from the denominators on lines 153 and 156 (matching check()), and optionally report the "unsure" rate separately.

### Null outcome value crashes overview generation with TypeError

`scripts/overview.py:76` · bug · confidence 0.90

```
"outcome": r.get("outcome", "—"),
```

Line 70 explicitly guards against r['outcome'] being None via '(r.get("outcome") or "")', but line 76 uses r.get("outcome", "—"), which returns None whenever the 'outcome' key is present with a JSON null value. When main() renders the table on line 176 (k['outcome'][:58]), slicing None raises TypeError and aborts the script. Similarly, on line 77, str(r.get("effect", "—")) formats a JSON null effect as the literal string 'None' instead of '—'.

**Fix:** Replace lines 76-77 with '"outcome": str(r.get("outcome") or "—")' and '"effect": str(r["effect"]) if r.get("effect") is not None else "—"'.

### Relative --dir pointing to SCREEN fails DIR == SCREEN check and blanks stratum, weight, and split in labels_reference.csv

`scripts/screening/adjudicate.py:139` · bug · confidence 0.90

```
sample = load_sample() if DIR == SCREEN else \
```

SCREEN from scripts/paths.py is an absolute path, while --dir assigns DIR = Path(a.dir) without resolving (line 263; the docstring itself passes a relative path to --dir). Passing a relative path to the main screening directory makes DIR == SCREEN False, falls through to checking validation_sample.csv (which does not exist there), sets sample = {}, and writes empty stratum, weight, and split values into labels_reference.csv.

**Fix:** Compare resolved paths: sample = load_sample() if DIR.resolve() == SCREEN.resolve() else ...

### Hardcoded 4-criterion padding and length check break non-4-criterion tiers

`scripts/screening/batch_reference.py:103` · bug · confidence 0.90

```
(ca, A), (cb, B) = (list(have.items()) + [("", "----")])[:2]
```

Although --tier is configurable and crits = CRITERIA[a.tier] is loaded dynamically on line 89, line 103 hardcodes a 4-character placeholder '----' when only one coder labelled a record, and line 116 hardcodes 'if len(cells) != 4:' for choice == 'other'. For any tier with more than 4 criteria and a single coder, zip(a, b) in merge(A, B) silently truncates the coder's cells to 4 criteria; for any tier with len(crits) != 4, line 116 rejects every valid decision_cells string as incomplete. (Line 137 also hardcodes 't1_n': '', dropping t1_n values if run with --tier T1.) Whether other tiers in this project have len(crits) != 4 depends on CRITERIA in scripts/screening/common.py.

**Fix:** Replace '----' on line 103 with '-' * len(crits) and replace 'len(cells) != 4' on line 116 with 'len(cells) != len(crits)'.

### CSV export emits decision='other' even when the UI marks the card undecided due to a blank note

`scripts/screening/batch_review_page.py:146` · inconsistency · confidence 0.90

```
for(const r of ROWS){{const s=st[r.record_id]||{{}};const cells=s.d==='accept'?r.suggested_cells:(r.coders[s.d]||'');
```

In paint() (line 131), a card with s.d === 'other' and a blank note is treated as undecided (ok is false, styled as todo, and excluded from the decided counter). Because clicking the 'other' radio immediately saves {d: 'other'} in st (line 137) and line 147 exports s.d unconditionally, exporting the CSV while such a card has no note writes decision='other' with an empty note. Downstream, batch_reference.py (lines 114-118) then treats it as an 'other' decision missing decision_cells and drops the record as incomplete instead of treating it as undecided.

**Fix:** In the CSV export loop, emit '' for decision when s.d === 'other' && !(s.note || '').trim(), or warn the reviewer on export if any 'other' card is missing its required note.

### Criteria marked 'open' by authors are not added to adjudication reasons, while decided criteria still trigger inconsistency reasons

`scripts/screening/calibration_adjudication.py:224` · bug · confidence 0.90

```
elif d and d["value"] == "open":
```

When authors record value == 'open' for (rid, crit) in calibration_decisions.csv, lines 224-225 leave entry[crit] empty and set level = 'low' ('left open by the authors'), yet lines 216-221 never append a reason for an 'open' decision. If no other trigger occurs on that paper (e.g., a single-coded paper or two agreeing coders left open for adjudication), reasons is empty and line 379 omits the paper from the adjudication dataset. Conversely, when a criterion is already decided (d['value'] in ('true', 'false')), line 220 still appends inconsistency reasons for it, pulling settled papers into adjudication with level = 'high'.

**Fix:** Append f"{LABEL[crit]}: left open by the authors" to reasons when d and d['value'] == 'open', and guard line 220 with not (d and d['value'] in ('true', 'false')) so already-decided criteria do not trigger inconsistency reasons.

### Parked R7 flags pull papers into adjudication but still prefill the criterion with medium or high confidence

`scripts/screening/calibration_adjudication.py:232` · inconsistency · confidence 0.90

```
elif any(f["kind"] == "rule" for f in fl):
```

Line 348 loads both 'rule' and 'parked' (R7) flags from calibration_review.csv, and line 218 ('if fl:') adds a 'possible rule violation' reason for either kind, causing papers with only a parked R7 flag to be included in the adjudication dataset. Yet line 232 checks only f['kind'] == 'rule', so a paper pulled in solely for a parked flag still has entry[crit] prefilled and confidence set to 'medium' or 'high' (low = 0), contradicting the docstring rules that calls are left empty and confidence is low whenever a flag stands.

**Fix:** Decide whether parked R7 flags trigger adjudication: either gate line 218 on any(f['kind'] == 'rule' for f in fl) so parked notes are informational only on papers already under adjudication, or change line 232 to 'elif fl:' so parked flags also clear the prefill and set low confidence.

### Rule-check cache lookup by (coder, record_id) ignores prompt version and current labels

`scripts/screening/calibration_flags.py:90` · data-safety · confidence 0.90

```
rules[(r["coder"], r["record_id"])] = r["answer"]               # the latest line wins
```

calibration_review.py keys review_cache.jsonl via cache_key(coder, rid, v), which includes the prompt version and the coder's current labels. By taking the last line per (coder, record_id) instead, calibration_flags.py returns a stale rule-check result whenever a coder reverts a label to a previously cached state (calibration_review hits the earlier cache entry and appends nothing, so the last line in the file is for the abandoned labels) or when entries from an older prompt version exist whose situation tags may not be in the current TAGS dict (causing KeyError at line 121).

**Fix:** Import load_cache and cache_key from calibration_review and look up each paper's entry by cache_key(coder, rid, g["values"]) rather than scanning by (coder, record_id).

### newest_export() selects adjudication export by filesystem mtime

`scripts/screening/calibration_gold.py:42` · data-safety · confidence 0.90

```
files = sorted(FULL.glob("calibration-adjudication-v*-coder1-*.json"), key=lambda p: p.stat().st_mtime)
```

Sorting export files by p.stat().st_mtime depends on filesystem copy/checkout order rather than when the export was created. After a git clone, git checkout, or directory copy, an older export can have a newer mtime, causing calibration_gold.py without --export to silently generate calibration_gold.csv and calibration_decisions.csv from a stale export.

**Fix:** Sort candidate exports by the timestamp/version embedded in the filename or by reading (stats.last_change or updated_at) from each JSON file instead of st_mtime.

### rule_check appends to CACHE before CACHE.parent is created, discarding paid API answers

`scripts/screening/calibration_review.py:341` · data-safety · confidence 0.90

```
with _LOCK, CACHE.open("a") as f:
```

OUT_HTML.parent.mkdir(parents=True, exist_ok=True) (which creates FULL / "metalens", the parent of CACHE) is only executed at line 753 after the model pass finishes. If calibration_review.py is run with --exports pointing outside FULL / "metalens" before that directory exists, every LLM call completes and incurs API cost, then raises FileNotFoundError on CACHE.open("a"), which work() catches at line 729 and turns into None, discarding all results.

**Fix:** Call CACHE.parent.mkdir(parents=True, exist_ok=True) before starting the ThreadPoolExecutor (or before CACHE.open("a") in rule_check).

### Hosted audit page pull() unconditionally overwrites newer local edits with stale server documents

`scripts/screening/excl_audit.py:130` · data-safety · confidence 0.90

```
async function pull(){try{const snap=await db.collection('labels').where('coder','==',cid()).get();snap.docs.forEach(d=>{const b=d.data()||{};if(b.rid){st[b.rid]={c1:b.c1||'',c2:b.c2||'',c4:b.c4||'',note:b.note||'',ts:b.ts||''}}});apply();try{localStorage.setItem(key(),JSON.stringify(st))}catch(e){}status()}catch(e){status('server not reached ('+((e&&e.code)||'error')+'); saved in this browser')}}
```

Although save() timestamps each label with s.ts and informs the coder that failed writes are "kept in this browser" (line 132), pull() ignores ts and unconditionally overwrites st[b.rid] and localStorage with whatever is on the server. When the coder reloads after an offline/failed save, or when adopt() (line 121) schedules push(rid) after a 500 ms delay and load() immediately calls pull(), newer local edits are silently clobbered by older server copies (and adopt() also deletes labels/anon__ docs immediately before the 500 ms push fires).

**Fix:** In pull(), compare timestamps and keep st[b.rid] when local ts is newer than server ts, then re-push any local records newer than or absent from the server. In adopt(), await the push to the named coder before deleting labels/anon__ documents and before calling pull().

### Inter-coder agreement counts papers that were only noted or cleared without any criterion label

`scripts/screening/excl_audit.py:256` · bug · confidence 0.90

```
both = [rid for rid in key if rid in la and rid in lb]
```

In the audit UI (save(p), line 122), typing a note or selecting and then clearing a dropdown writes an entry with empty c1, c2, and c4 into labels. Line 256 checks only rid in la and rid in lb rather than whether both coders actually labelled the criteria, so unlabelled papers are included in both and evaluated by decision() as "unsure" (!= "exclude"), inflating len(both) and spuriously counting as agreement on not-exclude.

**Fix:** Filter both to papers that satisfy the completion criterion for both la[rid] and lb[rid] (at least one "false" or all three of c1, c2, c4 non-empty).

### Fallback tier pool path uses SCREEN instead of ABSTRACTS and --tier does not filter merged pool

`scripts/screening/export_bibtex.py:72` · inconsistency · confidence 0.90

```
else SCREEN / f"{a.tier}_pool.jsonl")
```

When ABSTRACTS / 'pool.jsonl' does not exist, export_bibtex.py looks for <tier>_pool.jsonl in SCREEN (screening/abstract/), whereas export_t1_abstract_results.py line 67 reads ABSTRACTS / 'T1_pool.jsonl' (data/abstracts/). Also, when the merged pool.jsonl exists, --tier T1 exports all tiers without filtering, and line 64's help ('only used to name the output when no --ids') contradicts line 88, which always prefixes {a.tier}_ even with --ids.

**Fix:** Change the fallback path to ABSTRACTS / f'{a.tier}_pool.jsonl', filter by retrieved_by when --tier is given without --ids (or document clearly that pool.jsonl is unfiltered), and align the --tier help string with line 88.

### baseline() hardcodes prompt hash and crashes if the baseline store file is absent

`scripts/screening/fulltext_adversarial_trial.py:99` · bug · confidence 0.90

```
f = STORE / f"764c771f51_{MODEL}" / f"{rid}.jsonl"
```

baseline() hardcodes the prompt hash '764c771f51' instead of using fulltext_judge.prompt_hash() and opens f without checking f.exists(). If the main prompt hash changes or any record in --ids has no main-store file, baseline() raises FileNotFoundError even though lines 138 and 140 guard against None baseline values.

**Fix:** Import prompt_hash from .fulltext_judge (or allow overriding it via CLI) and return (None, None) when not f.exists().

### Unverified or empty t1_n sample-size quotes never flag human_review

`scripts/screening/fulltext_judge.py:526` · inconsistency · confidence 0.90

```
n_check = check_quote(n_ans.get("quote"), int(n_ans.get("page") or 0), pages) if n_ans.get("value", -1) >= 0 else "empty"
```

The protocol docstring (lines 15-21) states that the reader records the sample size with its quote and that every quote found nowhere sends the paper to human review. While t1_n_check is computed and written to the summary, lines 518-525 never inspect n_check when building reasons. If the extractor outputs a numeric t1_n >= 0 with a fabricated quote (n_check == "not_found") or a blank/too-short quote (n_check == "empty"), human_review remains False.

**Fix:** When HAS_N is True and n_ans.get("value", -1) >= 0 and n_check not in FOUND, append a reason (such as "t1_n quote not found") to reasons so human_review is set to True (after fixing _near() and optionally snapping the t1_n quote).

### Cache key omits max_pages, silently reusing truncated runs after increasing --max-pages

`scripts/screening/fulltext_screen.py:98` · data-safety · confidence 0.90

```
return prompt_hash(prompt_text, INSTRUCTION + json.dumps(SCHEMA, sort_keys=True))
```

paper_text(rid, max_pages) truncates papers longer than --max-pages (default 60), changing the input text sent to the model. Because neither request_hash() nor store.dir (line 182) includes max_pages, re-running with a higher --max-pages skips already-cached truncated papers on line 186 (`1 in store.done(rid)`) and silently keeps decisions based on truncated full texts.

**Fix:** Include max_pages in request_hash() (or in store.dir), or re-screen cached papers whose stored _input["truncated"] is True whenever max_pages increases.

### Audit stratum clean filters on t1_work_outcome == 'true' rather than verdict == 'include'

`scripts/screening/gold_v2.py:243` · inconsistency · confidence 0.90

```
elif g[rid]["t1_work_outcome"] == "true":
```

Both the docstring (line 13: "a seeded random draw of the unflagged includes") and printed summary (line 303: "audit of ... unflagged includes") state that the audit draw is sampled from unflagged includes. However, line 243 only checks t1_work_outcome == "true" (after t1_ai_treatment == "true" in candidates()) and ignores t1_per_person_team, t1_design, and verdict. Papers excluded or open in gold v1 on criteria 3 or 4 are therefore included in clean and reported as "unflagged includes", while unflagged candidates with t1_work_outcome != "true" (where c1 is still at stake) have zero audit probability.

**Fix:** Filter clean on g[rid]["verdict"] == "include" if auditing unflagged includes, or include all unflagged candidates and update the docstring and printed summary to match.

### inputmode='numeric' on #t1n blocks typing -1 on iOS phone keypads

`scripts/screening/label_mobile.py:38` · bug · confidence 0.90

```
'<input type="number" id="t1n" inputmode="numeric"></label>')
```

The field label on line 37 instructs coders to enter -1 when the sample size is not stated, but inputmode="numeric" triggers the digits-only keypad (0-9 without a minus sign) on iOS Safari/WebKit. Coders on iPhones or iPads cannot type -1 into #t1n, and although common.parse_n also treats blank as -1, the UI does not tell coders that leaving the field blank is valid.

**Fix:** Remove inputmode="numeric" so <input type="number"> opens the numbers-and-punctuation keyboard containing '-', and optionally clarify in the label that blank or -1 means not stated.

### score() silently drops human cannot-tell labels, biasing the automatic-gate error bound downward

`scripts/screening/n_first.py:220` · methods · confidence 0.90

```
if not r or not h or h.startswith("cannot"):
```

When a human coder marks a paper's over_200 status as "cannot..." (sample size cannot be established), the gate's own rule requires routing that paper rather than automatically excluding or passing it. Skipping h.startswith("cannot") removes those papers from rows, kept_wrong, and the set-2 error-rate Clopper-Pearson upper bound (lines 237-241) without even printing how many were skipped, understating the error rate of automatic decisions.

**Fix:** Count and display human "cannot..." labels explicitly, and treat them as gate errors for automatically decided papers (route == "0" / set 2) or report bounds both with and without them.

### Input record_ids are not deduplicated, causing duplicate API calls and duplicate rows in n_first.csv

`scripts/screening/n_first.py:261` · data-safety · confidence 0.90

```
rids = [r["record_id"] for r in (json.loads(l) for l in (T1 / "fulltext_scores.jsonl").open() if l.strip()) if r.get("status") == "done"]
```

Unlike n_check.py (line 46), which deduplicates fulltext_scores.jsonl into a dict keyed by record_id, n_first.py builds a plain list from fulltext_scores.jsonl (and from --rids-from on line 259). If any record_id appears twice, duplicate (rid, run) jobs execute concurrently (wasting model calls before caching completes), and lines 284-286 only remove matching keys from old, not within out, writing duplicate (record_id, run) rows into n_first.csv.

**Fix:** Deduplicate rids with list(dict.fromkeys(rids)) before constructing jobs, and deduplicate merged rows by (r["record_id"], r["run"]) before writing n_first.csv.

### fulltext_scores.jsonl is not deduplicated by record_id, risking cache races and non-deterministic rows in n_unit.csv

`scripts/screening/n_unit.py:74` · data-safety · confidence 0.90

```
todo = [r for r in rows if r.get("status") == "done" and isinstance(r.get("t1_n"), (int, float)) and r["t1_n"] >= 0]
```

Unlike n_sample.py (line 211), which deduplicates fulltext_scores.jsonl by record_id (latest 'done' entry wins), n_unit.py submits every 'done' row in the JSONL file to ThreadPoolExecutor. If a paper was re-scored and appended to fulltext_scores.jsonl, two worker threads concurrently access the same cache file store / f'{rid}.jsonl' and append duplicate rows for that record_id to n_unit.csv in non-deterministic completion order (out.sort preserves tie order from as_completed). Downstream readers keying n_unit.csv by record_id (such as n_sample.py line 212) then non-deterministically pick whichever thread finished last.

**Fix:** Deduplicate rows by record_id (keeping the last 'done' record per record_id) before constructing todo.

### Section-stripping regexes fail at end of file and crash if the T1 heading is missing

`scripts/screening/prompts.py:91` · bug · confidence 0.90

```
m = re.search(re.escape(head) + r".*?(?=^## )", text, re.S | re.M)
```

The lookahead (?=^## ) requires another level-2 heading after the section being removed. If ## T2 criteria or ## T3 criteria is the last section in criteria.md, m is None and the unwanted tier's criteria silently remain in the prompt. Line 97 uses the same lookahead for ^## Criteria (judge each separately) and line 98 immediately calls m.start()/m.end() without checking if m is None, raising AttributeError if that heading is missing or at the end of the file.

**Fix:** Change the lookahead to (?=^## |\Z) on lines 91 and 97, and guard line 98 with if m: (or raise a clear ValueError if an expected section heading is not found).

### Subsets other than T1-only or T3-only keep T1 criteria and emit an all-tiers output block

`scripts/screening/prompts.py:118` · inconsistency · confidence 0.90

```
return OUTPUT_BLOCK_T1 if tiers == ["T1"] else OUTPUT_BLOCK_T3 if tiers == ["T3"] else OUTPUT_BLOCK
```

Although --tiers accepts any comma-separated tier subset and fixed_text() documents returning criteria.md without the other tiers' sections, fixed_text() only drops T1's criteria inside if tiers == ['T3'] (lines 87-105) and output_block() only handles ['T1'] and ['T3']. Initializing a prompt with --tiers T2 or any two-tier subset (e.g. T1,T2 or T2,T3) leaves T1 criteria intact when T1 is omitted and appends OUTPUT_BLOCK instructing the model to answer every criterion of all three tiers, contradicting the stripped criteria.

**Fix:** Handle dropping T1's criteria whenever 'T1' not in tiers, construct the output block dynamically for the requested tiers, or explicitly validate that --tiers is one of the supported configurations (all tiers, T1, or T3).

### tag_crit indexes v[0] on string values and bypasses BEARS fallback when TAGS is a dict

`scripts/screening/situations_page.py:75` · bug · confidence 0.90

```
tag_crit = {t: v[0] for t, v in TAGS.items()} if isinstance(TAGS, dict) else {t: c for c, ts in BEARS.items() for t in ts}
```

Line 77 explicitly supports TAGS being a dict whose values are either (criterion, description) tuples or plain description strings (v[1] if isinstance(v, tuple) else v). Line 75 omits the tuple check and unconditionally takes v[0] whenever TAGS is a dict: if TAGS maps tags to description strings, v[0] is a single character and line 98 (SHORT[c]) crashes with KeyError. Even if TAGS values are tuples, the else branch is skipped so BEARS (lines 27-30) is completely ignored; any tag present in calibration_adjudication.csv/BEARS but absent from TAGS silently defaults to t1_work_outcome on line 84, displaying the wrong criterion's labels, gold cell, judge score, and quotes. Checking the definition of TAGS in scripts/screening/calibration_review.py would settle whether the KeyError triggers immediately or is latent.

**Fix:** Initialize tag_crit from BEARS unconditionally ({t: c for c, ts in BEARS.items() for t in ts}) and, if isinstance(TAGS, dict), update it only for tuple entries: tag_crit.update({t: v[0] for t, v in TAGS.items() if isinstance(v, tuple)}).

### PDF import omits pool_no_abstract.jsonl, dropping records that zotero_library.py matched

`scripts/screening/zotero_import.py:227` · inconsistency · confidence 0.90

```
pool = load_pool(a.pool)
```

zotero_library.py (lines 87-91) merges pool_no_abstract.jsonl into pool when matching Zotero PDFs, and zotero_import.py does the same under --abstracts (lines 218-223), but zotero_import.py does not load pool_no_abstract.jsonl in PDF import mode (line 227). Any record present only in pool_no_abstract.jsonl that is in --set is rejected as unmatched at line 238, skipped by --scan at line 266, and silently omitted from missing_pdf.csv at line 282.

**Fix:** Merge ABSTRACTS / "pool_no_abstract.jsonl" into pool when not a.pool before PDF import in main(), matching zotero_library.py and the --abstracts path.

### Lower-bound date filter ignores month and day for records with full dates

`scripts/search/import_manual.py:204` · methods · confidence 0.90

```
if in_window(r, d1) and (not r.get("date") or str(r["date"])[:4] >= str(d0.year))]
```

parse_csv retains full YYYY-MM-DD dates (line 132), and d0 is a full date (e.g. 2022-11-01). Comparing only the 4-digit year admits CSV records dated earlier in d0.year (such as 2022-02-15) even though they are known to precede d0. Similarly, parse_ris (line 77) discards month/day from DA/Y1 fields, preventing in_window(r, d1) from excluding post-d1 records within d1.year.

**Fix:** Compare against the matching prefix of str(d0)—str(r["date"]) >= str(d0)[:len(str(r["date"]))]—which still keeps ambiguous year-only dates from d0.year while excluding known earlier dates, and preserve YYYY-MM-DD when available in parse_ris.

### pool_table and sources_table omit pool_excluded records from screening sub-counts

`scripts/search/paper_tables.py:156` · inconsistency · confidence 0.90

```
rows += [(f"\\quad retrieved by the {tier} search", sum(1 for p in pool if tier in p["retrieved_by"]))
```

Both pool_table() (line 153) and sources_table() (line 214) define 'Records for screening' as len(pool) + len(excluded), and include excluded in the filled and predatory-journal rows. However, the per-tier and multi-tier retrieval breakdown rows in pool_table() (lines 156-158) and the 'Only here' and 'still without an abstract' counts in sources_table() (lines 196 and 205) iterate only over pool, omitting excluded. Whenever *_pool_excluded.jsonl is non-empty, these sub-counts disagree with the reported screening total.

**Fix:** Iterate over pool + excluded when computing retrieved_by counts in pool_table() and only and missing in sources_table().

### Shortfalls in the S2 engine query for no-abstract papers are silenced and unrecorded

`scripts/search/s2_search.py:229` · data-safety · confidence 0.90

```
ids, vinfo = cached_pull("engine", vq, years, None, a.refresh, a.refine_only,
```

Unlike the download pull (which logs per-year shortfalls, prints a WARNING on lines 222-223, and saves shortfall_years in broad), the engine pull suppresses logging with log=lambda s: None, never checks vinfo['shortfall_years'], and omits vinfo['expected'] and vinfo['shortfall_years'] from broad (line 239). If Semantic Scholar returns fewer records than total for any year of the engine query, no-abstract papers matching the variant are silently omitted from unverified with no warning or audit record.

**Fix:** Warn whenever vinfo['shortfall_years'] is non-empty and store 'engine_variant_expected': vinfo['expected'] and 'engine_shortfall_years': vinfo['shortfall_years'] in broad.

### _rate_headers conflates Retry-After with X-RateLimit-Reset, mishandling Unix timestamps and Retry-After: 0

`scripts/search/sources/base.py:90` · bug · confidence 0.90

```
"retry_after": num("retry-after") or num("x-ratelimit-reset"),
```

Two failure modes occur on HTTP 429: (1) Many APIs/gateways send x-ratelimit-reset as a Unix epoch timestamp (e.g., ~1.76e9) rather than relative seconds; treating it as a relative wait always exceeds MAX_RETRY_AFTER_S (180) and aborts with a bogus RateLimitError ('Resets in ~490000h') instead of sleeping a few seconds. (2) Because 0 is falsy in Python, a transient burst 429 with Retry-After: 0 (or with no Retry-After header) falls through to x-ratelimit-reset; on OpenAlex that header carries the daily quota reset (up to 86,400s) even when remaining > 0, prematurely aborting the run as quota-exhausted.

**Fix:** Parse retry-after and x-ratelimit-reset into separate keys using 'is not None' checks; if a reset value looks like a Unix timestamp (e.g., > 1_000_000_000), convert it with max(0, reset - int(time.time())); only raise RateLimitError from x-ratelimit-reset when retry-after is absent and remaining is 0 (or None).

### SourceError messages include url[:100], which can expose OPENALEX_API_KEY and REVIEW_CONTACT

`scripts/search/sources/base.py:134` · privacy · confidence 0.90

```
raise SourceError(f"{url[:100]}... -> HTTP {e.code}") from e
```

with_contact() appends mailto=REVIEW_CONTACT and api_key=OPENALEX_API_KEY to the request URL query string, while _load_dotenv() states that .env values must never be printed. On short URLs (such as Crossref queries, OpenAlex selftests, or short filter/citation URLs), mailto and api_key fall within the first 100 characters of url and are leaked into SourceError tracebacks and logs (both here and on line 138).

**Fix:** Sanitize the URL before formatting SourceError messages by stripping or redacting the api_key and mailto query parameters (e.g., via urllib.parse.urlsplit/parse_qsl).

### authors list can contain None entries in OpenAlex and Semantic Scholar, and empty strings for Crossref organizational authors

`scripts/search/sources/openalex.py:67` · bug · confidence 0.90

```
(a.get("author") or {}).get("display_name")
```

When an OpenAlex authorship record lacks author or display_name, or a Semantic Scholar author object lacks name (semanticscholar.py line 64), hit['authors'] receives None elements, which causes TypeError in downstream ', '.join(h['authors']) calls. Similarly, Crossref organizational authors have a['name'] with no given/family fields (crossref.py lines 57-60), so their names are dropped and replaced with empty strings.

**Fix:** Filter out None/empty author names in openalex.py and semanticscholar.py, and in crossref.py fall back to a.get("name") when given/family are absent and filter out empty strings.

### SemanticScholar truncates date_from and date_to to whole years instead of filtering to exact dates

`scripts/search/sources/semanticscholar.py:39` · methods · confidence 0.90

```
params["year"] = f"{y0}-{y1}" if y1 else f"{y0}-"
```

ArXiv, Crossref, and OpenAlex all apply exact YYYY-MM-DD date filters, whereas SemanticScholar slices date_from and date_to to 4-digit years and sends the 'year' parameter, even though Semantic Scholar's /graph/v1/paper/search/bulk endpoint supports exact date ranges via publicationDateOrYear=YYYY-MM-DD:YYYY-MM-DD. For any mid-year bound (such as ChatGPT's launch on 2022-11-30 or an October cutoff), both count() and harvest() include months of out-of-window papers, biasing Semantic Scholar counts relative to other sources.

**Fix:** Use params["publicationDateOrYear"] = f"{date_from or ''}:{date_to or ''}" when date_from or date_to is provided.

### Exact p_value is discarded whenever p_reported contains significance stars

`scripts/extraction/split.py:970` · bug · confidence 0.88

```
if p_reported and re.search(r"[<>≤≥*]", str(p_reported)):            # printed as an inequality or stars: no number
```

Pass c's prompt (lines 502-505) instructs the model to merge an exhibit estimate and its text mention into one estimate, copying a p-value added by the text into the same estimate. When a table prints stars (p_reported='**' or '***') and the text (or another column) prints an exact p-value (e.g., p_value=0.003), line 934 matches '*' in p_reported and unconditionally sets p_value=None, silently losing valid exact p-values.

**Fix:** Only clear p_value when it appears to be a bound fabricated from p_reported (for example, when p_reported has an inequality sign and p_value equals that bound, or when p_reported is stars-only and p_value is a standard star cutoff not printed in quote or text_quote).

### kindKey falls back to outcomeClass, mixing taxonomy levels inconsistently with kindOf

`dashboard/js/calc/percent.js:10` · inconsistency · confidence 0.85

```
export const kindKey = (d) => d.findingType || d.outcomeClass || "other";
```

common.js defines kindOf as `d.findingType || "other"` (used by direction.js and over-time.js), complexity.js filters strictly on `d.findingType === outcome`, and who-benefits.js folds unknown kinds back to 'other' via knownKinds. Because percent.js falls back to d.outcomeClass without folding and only filters out 'other' and 'performance_dispersion', any estimate lacking findingType is placed into a top-level group named after its outcomeClass (such as 'performance' or 'behaviour'), mixing two taxonomy levels in the percent figure's top-5 outcome kinds.

**Fix:** Use common.js's kindOf (`d.findingType || "other"`) in percent.js so estimates without a findingType are grouped consistently under 'other' across all figures.

### occupationSplit checks d.headline === true on subgroup rows where headline flags are not set

`dashboard/js/calc/who-benefits.js:128` · bug · confidence 0.85

```
const ms = d3.groups(rs, (d) => d.measure).map(([m, xs]) => ({ m, xs, roles: new Set(xs.map((d) => d.subgroup.trim())).size, head: xs.some((d) => d.headline === true) }))
```

The docstring on line 118 states that ties in role count are broken by 'a headline first on a tie'. However, occ contains only subgroup rows (d.subgroupRow is true), whereas headline flags (d.headline === true) live on full-sample headline rows (common.js line 37). Consequently head is always false and ties always fall back to alphabetical order of measure names, unlike skillComparisons (line 100) which correctly derives headMeasures from model.rows.

**Fix:** Pass model (or a precomputed headMeasures set of `${d.rec.id}|${d.measure}` from model.rows where d.headline === true) into occupationSplit and check headMeasures.has(`${xs[0].rec.id}|${m}`).

### inference_table silently truncates PPI estimates after the first 12

`labeling/compare.py:253` · data-safety · confidence 0.85

```
for e in est[:12]:
```

inference_table() slices est[:12] without any warning, footnote, or mention in the caption, even though the table uses LaTeX longtable (which supports multi-page output). If labeling/ppi_estimates.json contains more than 12 estimands, every estimate after the 12th is silently omitted from tables/ppi.tex and tables/appendix_extraction.tex.

**Fix:** Remove the [:12] slice so all estimates in ppi_estimates.json are rendered in the longtable, or if a cap is intentional, make it an explicit parameter and note the selection/truncation in the table caption.

### Floor check contradicts comment and undercounts via global median SE

`labeling/complexity/pairwise/full_neon/audit.py:57` · inconsistency · confidence 0.85

```
A["floor"][c] = {"within_1se_of_min": sum(1 for x in v if x < lo + mse), "within_2se_of_min": sum(1 for x in v if x < lo + 2 * mse), "range": [round(lo, 2), round(v[-1], 2)], "median_se": round(mse, 2)}
```

Line 53 states this computes "tasks whose 95% band includes the minimum task's band", but line 57 instead counts tasks within 2 global median SEs of the minimum theta. In Bradley-Terry fits, extreme floor tasks (near 0% win rate) have much larger individual SEs than the median task, so using mse instead of the minimum task's and each task's own SEs understates how many tasks are statistically indistinguishable from the floor.

**Fix:** Either update the comment to match the median-SE threshold or compute pairwise overlap/z-tests using each task's actual SE and the minimum task's SE (for example, th[c][t] - lo < 1.96 * np.hypot(se[c][t], se_min)).

### Per-dimension binary AUC evaluates only run r1 while ignoring r2

`labeling/complexity/pairwise/full_neon/audit.py:173` · inconsistency · confidence 0.85

```
"auc_dim": {c: auc([th[c][t] for t in by if B[t]["runs"]["r1"][c] == "yes"], [th[c][t] for t in by if B[t]["runs"]["r1"][c] == "no"]) for c in codes},
```

Unlike yes_r1, auc_dim is named as a full per-dimension agreement metric alongside auc_mean (which uses the combined B[t]["complex"] label), yet it only reads B[t]["runs"]["r1"][c] and discards r2 (whose disagreements with r1 are measured two lines later in runs_agree_dim).

**Fix:** Report AUC for both runs (or their average/consensus across runs) or rename the key to auc_dim_r1 so readers know it reflects only a single run.

### Decisions table marks chains with verified=None as 'number not reproduced'

`labeling/headline_plan/trial_page.py:83` · inconsistency · confidence 0.85

```
chip = ("<span class='chip ok'>number verified</span>" if ch and ch.get("verified") else "<span class='chip bad'>number not reproduced</span>" if ch else "")
```

In chain_block() on line 124, ch.get('verified') is treated as three-valued: True renders 'verified in code', explicit False renders 'not reproduced', and None/missing renders no chip. In decisions_table() on line 82, any truthy chain object whose verified field is None falls into the else branch and is labelled 'number not reproduced', contradicting Section 4/5 for the same chain.

**Fix:** Change the second condition on line 82 to 'if ch and ch.get("verified") is False else ""' so it matches chain_block() on line 124.

### followup_table treats unread audit keeps as meeting full-text criteria and handles unlabelled audit/decoy rows inconsistently

`screening/abstract/T1/compare.py:237` · bug · confidence 0.85

```
kept_after = [r for r in kept if resolved.get(r, "") != "no"]
```

Three inconsistencies appear in followup_table: (1) kept_after includes any record in kept whose fulltext_meets_criteria is not "no", so an unread exclusion ("") is counted as kept after full text and as a confirmed relevant miss in recall_table, unlike meets_criteria which requires "yes" for unclear records; (2) kept filters by labelled(reader[r]) (line 235), but audit_n = len(excl) (line 246) does not, leaving unlabelled exclusions in the elusion denominator; (3) for decoys (line 244), kept_d omits labelled(reader[r]), so any unlabelled decoy (whose verdict is "full_text") is counted as kept by the reader.

**Fix:** Filter both excl and decoy to records satisfying labelled(reader[r]) before counting denominators and keeps, and require resolved.get(r) == "yes" (or handle unread records explicitly) for kept_after.

### recall_table fallback branch compares abstract-level keeps against full-text-level elusion and ignores uncertainty in found

`screening/abstract/T1/compare.py:271` · methods · confidence 0.85

```
found = ppv_k / ppv_n * n_kept_pool
```

When fulltext_counts.json is absent, recall_table estimates relevant records among screener keeps using ppv_k / ppv_n, where ppv_k (line 209) counts screener keeps that coders kept from the abstract (including coder-unclear records that fail full-text screening). Yet the elusion rates a_k / a_n and (a_k + l_k) / (a_n + l_n) count only records that meet the criteria when read in full. Mixing an abstract-level numerator (found) with a full-text-level missed count (p * n_excl_pool) inflates found and biases implied recall upward. Furthermore, treating found as a fixed constant in found / (found + hi * n_excl_pool) ignores the sampling variance of ppv_k / ppv_n and understates the recall interval width.

**Fix:** In the fallback branch, estimate the relevant share among screener keeps from full-text-verified relevance (using meets over resolved screener keeps in batch1) so numerator and denominator use the same relevance definition, and propagate the sampling uncertainty of found into the recall interval.

### pool.jsonl title-to-rid map silently overwrites duplicate titles

`scripts/analysis/cx_expertise.py:15` · bug · confidence 0.85

```
rid_of = {norm(json.loads(l)["title"]): json.loads(l)["record_id"] for l in open(f"{ROOT}/data/abstracts/pool.jsonl")}
```

pool.jsonl contains raw multi-source records where the same paper can appear under multiple record_ids (as handled by scripts/screening/identity.py). A 1-to-1 dict comprehension keeps only the last record_id for each title; if complexity.json uses an earlier record_id for that study, cx.get((rid, u['task'])) misses and the study is silently dropped.

**Fix:** Resolve rid from the release's own dashboard/data/{rel}/studies.json (which holds only canonical included record_ids), or store all matching record_ids per title and pick the one present in cx.

### nums_of skips hyphenated numbers via broad MODEL_NAME regex, skips written counts, and omits years

`scripts/analysis/section_summary.py:333` · bug · confidence 0.85

```
return [(tok, v, d) for tok, v, d in numbers_in(MODEL_NAME.sub("", text or "")) if tok.lower() not in COUNTS]
```

Three gaps let fabricated numbers bypass check(): (1) MODEL_NAME (r"\b[A-Za-z]+[-‑]\d[\w.]*") strips any word-hyphen-digit sequence, so hyphenated expressions like '10-to-20%' (stripping 'to-20'), 'up-to-15%', or 'per-100' drop their numbers before checking; (2) filtering COUNTS skips written-out counts 'one' through 'twelve', allowing wrong small study counts in prose; (3) numbers_in() is called with default years=False even though seen uses years=True (line 339), leaving fabricated years and 4-digit counts in the year range unchecked.

**Fix:** Restrict MODEL_NAME to known model-name prefixes (e.g. GPT, Claude, Gemini, Llama, Mistral, DeepSeek, Qwen, PaLM), pass years=True to numbers_in() in nums_of() to match line 339, and require numeric digits for study/estimate counts or verify COUNTS against seen.

### Title-keyed ref_means.json does not exclude dropped duplicate reports, allowing silent overwrites

`scripts/dashboard/ref_means.py:35` · data-safety · confidence 0.85

```
k = "|".join([title, str(x.get("task_id") or ""), str(x.get("ref_arm") or ""), norm_s(str(x.get("measure") or "")), norm_s(str(x.get("subgroup") or "full sample")), norm_s(str(x.get("horizon") or ""))])
            out[k] = {"mean": float(x["mean"]), "sd": x.get("sd"), "n": x.get("n"), "page": x.get("page"), "quote": x.get("quote"), "rid": o["record"]}
```

ref_means.py loads every paper in studies.json without filtering out dropped records (same_study.OUT_OF_ANALYSIS / exclusions.json) and keys the output dictionary by paper title rather than record_id. When two reports of the same study (e.g., an excluded preprint in SAME_STUDY and the kept report) share a title and both exist in studies.json and labeling/ref_means/, whichever record ID sorts later silently overwrites the kept paper's reference mean, affecting the percent changes derived by estimates.py.

**Fix:** Skip record IDs listed as dropped or auto-excluded in exclusions.json (or same_study.OUT_OF_ANALYSIS), and detect/warn on key collisions across distinct record IDs.

### Guide screenshot script writes hardcoded Noy & Zhang example values into live Metalens records

`scripts/extraction/coder_guide.py:62` · data-safety · confidence 0.85

```
fill('.stg-cells .stg-entry .rv-decl[data-field="task_name"] .rv-editable', "Occupation-specific writing tasks")
```

Lines 62-69 fill empty task, arm and outcome cells on the live Metalens server (persisting via Tab) with hardcoded text from one specific study (Overleaf control, ChatGPT GPT-3.5 writing task, self-reported minutes). Because --doc accepts any coded paper ID without checking identity, running coder_guide.py against another paper that legitimately leaves arm_description, ai_model, how_measured or outcome_unit empty silently contaminates that paper's stored record in Metalens.

**Fix:** Gate the demo-fill calls behind an explicit opt-in flag (e.g. --fill-demo) or verify the target document ID before mutating cells, or inject text only client-side without saving to the server.

### Top-level cost metric counts only claims.json and omits extraction run cost

`scripts/extraction/compare_runs.py:112` · inconsistency · confidence 0.85

```
out["cost"] += cl.get("cost") or 0
```

The docstring states compare_runs.py aggregates tokens and cost across record.json, estimates.json, stability.json and claims.json. In measure(), token counts are summed only from record.json (lines 71-73), whereas out["cost"] accumulates only cl.get("cost") from claims.json (and is omitted from table()). Consumers reading out["cost"] from the saved JSON see only the claims-pass cost rather than total extraction cost.

**Fix:** Compute or sum the main extraction cost from record.json's usage/cost alongside claims.json (or rename the field to claims_cost) and display cost in table().

### Synthesis markdown parser drops first body line when no blank line follows heading

`scripts/extraction/dashboard.py:62` · bug · confidence 0.85

```
synth.append({"name": p.stem, "title": txt.splitlines()[0].lstrip("# ").strip(), "text": txt.split("\n## Statements")[0].split("\n", 2)[-1].strip()})
```

Splitting on '\n' with maxsplit=2 assumes there is always a blank line between the '# Title' line and the body. If a synthesis .md file starts with '# Title' immediately followed by two or more body lines, split('\n', 2)[-1] discards the first body line; if it has only one line, [-1] repeats the title as body; if the file is empty, txt.splitlines()[0] raises IndexError.

**Fix:** Split into lines once (e.g. lines = txt.split("\n## Statements")[0].splitlines()), skip empty files, take lines[0] for title, and join lines[1:] stripped for text.

### has_estimates_chain() prefix check collides across run names sharing a prefix

`scripts/extraction/match_runs.py:75` · bug · confidence 0.85

```
if k.startswith(f"estimates:1:run={run}"):
```

Matching `k.startswith(f"estimates:1:run={run}")` without a trailing delimiter allows a shorter run name such as `r2` to match cache keys from `r20`, `r2b`, or `r2_neon` in the same cache file. A paper whose `r2` was design-only (copying the primary's estimates) can therefore be misclassified by `--all --run r2` as having a genuine second estimates chain.

**Fix:** Require either end-of-string or a delimiter after `run={run}`, e.g. `prefix = f"estimates:1:run={run}"` and `if k == prefix or k.startswith(prefix + ":"):` (matching the exact delimiter used in `split.py`).

### Interactive spend confirmation is bypassed when stdin is not a TTY

`scripts/extraction/match_runs.py:144` · data-safety · confidence 0.85

```
if not yes and sys.stdin.isatty() and input("  call? [y/N] ").strip().lower() != "y":
```

When `match_runs.py` is run without `--yes` in a non-interactive context (redirected stdin, CI, cron, or background job), `sys.stdin.isatty()` is False, so the confirmation check is skipped entirely and paid LLM API calls proceed automatically instead of aborting.

**Fix:** Refuse to call the API without `--yes` when stdin is not a TTY: `if not yes and (not sys.stdin.isatty() or input("  call? [y/N] ").strip().lower() != "y"): return None`.

### routing() crashes if any split record.json has failed or null record

`scripts/extraction/route.py:128` · bug · confidence 0.85

```
rec = json.loads((d / "record.json").read_text(encoding="utf-8"))["record"]
```

`routing()` iterates over every `labeling/split/*/record.json` without checking `status == "done"` or verifying that `"record"` is a non-null mapping. If a single paper has a failed or incomplete extraction whose `record.json` has `"record": null` or omits `"record"`, line 128 raises `KeyError` or line 66 (`rec.get("study")`) raises `AttributeError`, aborting the entire routing run.

**Fix:** Load `data = json.loads(...)`, skip or explicitly flag records where `data.get("status") not in (None, "done")` or `not isinstance(data.get("record"), dict)` before calling `criteria()`.

### Early Ethics or Funding heading in Methods causes body_lines() to drop Results and Discussion

`scripts/extraction/sections.py:110` · bug · confidence 0.85

```
refs = next((i for i, k, _ in filtered if k == "references"), None)
```

KEYWORDS[0] ('references', line 29) matches headings containing ethics, data availability, funding, acknowledg, declarations, or disclosures, and classify() returns 'references' immediately on any match. If a paper has a subsection such as '2.5 Ethics' or '3.4 Ethics Approval' inside Methods before Results, refs points to that early heading and body_lines() drops everything after it (the entire Results and Discussion sections) until a post-refs appendix heading. Worse, scan() (line 99) also sets after_refs = True at that early heading, turning subsequent Table/Figure lines in Results and Discussion into 'appendix' headings.

**Fix:** Separate end-matter headings (ethics, funding, disclosures, acknowledgments, data availability) from 'references' or require 'references' in body_lines() and scan() to occur after the main body (e.g. matching actual bibliography headings or taking the last references-type heading after any methods/results heading).

### verify_parts can mark empty parts as 'fragments' and restore unverified quotes without updating check status

`scripts/extraction/split.py:675` · bug · confidence 0.85

```
ok = all(check_passage({"q": q, "p": pg}, pages, rpages, "q", "p")["check"] in FOUND for q, pg in parts if q)
```

verify_parts checks len(parts) < 2 before filtering out empty strings, so if all part texts are empty/None, all([]) evaluates to True and sets q['check']='fragments' on an empty quote. In addition, lines 645 and 649 overwrite r[qk] and q['quote'] with combined unconditionally even when ok is False; if checks.verify_quotes had previously snapped the quote to one found part and marked q['check']='page', verify_parts restores the unverified part into r[qk] and q['quote'] while leaving q['check'] as 'page'.

**Fix:** Filter nonempty = [(q, pg) for q, pg in parts if q] and continue if len(nonempty) < 2; when not ok, set q['check'] = 'not_found' (or only rewrite r[qk] and q['quote'] when ok is True).

### Percent-change sign check uses raw est['mean_ref'] even when mean_ref_kind is 'baseline' or 'pooled'

`scripts/extraction/split.py:1004` · methods · confidence 0.85

```
implied = (est["mean_treat"] - est["mean_ref"]) / abs(est["mean_ref"]) * 100     # the two arms' means decide the sign (18 Nov 2026)
```

Line 908 explicitly excludes mean_ref_kind == 'pooled' from ref_mean because a pooled mean is not the reference arm's mean, and mean_ref_kind == 'baseline' is a pre-treatment mean rather than the reference arm's post-treatment mean. Yet lines 960-964 use raw est['mean_ref'] unconditionally to compute the implied treatment-vs-reference percent change. In a study with a time trend where mean_ref is a pre-treatment baseline (e.g., baseline=100, mean_treat=110, control=120, true ev=-8.3%), implied=+10.0% passes the wide tolerance (tol=2.5) with opposite sign and falsely triggers a sign flip on a correct estimate.

**Fix:** Gate lines 960-964 on ref_kind in (None, 'outcome_mean') so the sign check only compares mean_treat against the reference arm's outcome mean from the same period and sample.

### Full-sample check only matches exact 'full sample', leaking full-sample estimates into subgroup section

`scripts/extraction/study_summary.py:149` · inconsistency · confidence 0.85

```
and (by_estimand.get(x["estimand_id"], {}).get("subgroup") or "full sample") != "full sample"]
```

subgroups.py (line 60) documents that extraction produces varied full-sample strings ('full sample', 'all', 'overall', 'pooled', 'whole sample', 'entire sample', 'all participants', 'total', plus different casings). Because line 149 only filters out the exact lowercase string 'full sample', non-headline main estimates labelled 'Full sample', 'overall', 'pooled', or 'all' are placed under '## Main estimates for parts of the sample' and presented to the model as subgroup splits.

**Fix:** Normalise the subgroup string with .strip().lower() and exclude all full-sample synonyms using the shared FULL set from scripts/extraction/subgroups.py.

### cell_of() outputs an empty row_label for table continuation rows

`scripts/extraction/validation_imports.py:351` · bug · confidence 0.85

```
panel, row_label = p_.get("panel"), row[0] if row else src.get("row")
```

In transcribed tables, continuation sub-rows have an empty first cell (row[0] == '', see pass_checks.continuation_rows) while the row list itself is non-empty. Because bool(row) is True, row[0] if row else src.get('row') evaluates to '' instead of falling back to the parent row label or src.get('row'), leaving row_label blank in both x_cells and exhibit_cells.

**Fix:** When row[0] is empty or whitespace, walk backward from r['row_i'] to the nearest non-empty p_['rows'][i][0], falling back to src.get('row') if none is found.

### Latest search result per source is chosen by non-deterministic st_mtime

`scripts/final/build.py:371` · data-safety · confidence 0.85

```
if source not in latest or f.stat().st_mtime > latest[source].stat().st_mtime:
```

When data/search/results/ contains multiple runs for a source, choosing the latest file via filesystem st_mtime is non-deterministic: git checkout, archive extraction, or copying files can give an older run a newer modification time, causing build.py to package the wrong search result file and print wrong record/unverified counts in final/data/search/README.md. Checking scripts/screening/build_pool.py and scripts/search/localfilter.py would settle the exact filename timestamp format and ensure both scripts use the same rule.

**Fix:** Select the latest file per source deterministically from the run timestamp in the filename (or inside the JSON) using the same ordering rule as build_pool.py, rather than st_mtime.

### Overview markdown table drops headline results from all tasks after the first

`scripts/overview.py:174` · inconsistency · confidence 0.85

```
t0 = p["tasks"][0]
```

The overview.md header states that the table's Key results column shows 'the first reported headline estimates, one per distinct outcome' for each paper, and collect() computes headline(t) for every task. However, lines 174-177 read only p['tasks'][0]['key_results'][:3], silently omitting headline results from tasks 1..k on multi-task papers and leaving the Key results cell blank if task 0 has no results even when later tasks do.

**Fix:** Aggregate key_results across all tasks in p['tasks'] (deduplicating by lowercased outcome name, up to 3 entries) when building the paper-level table cell, or explicitly state that the column reflects only the first task.

### FULLTEXT_DIR does not redirect FULLTEXT or FULLTEXT_T3

`scripts/paths.py:35` · data-safety · confidence 0.85

```
FULLTEXT_T1 = Path(os.environ.get("FULLTEXT_DIR") or FULLTEXT / "T1")
```

The module docstring states that SCREENING_DIR and FULLTEXT_DIR point the abstract and full-text stages elsewhere for tests and scratch runs. Unlike SCREENING_DIR (which redirects ABSTRACT so ABSTRACT_T1 and ABSTRACT_T3 move with it), FULLTEXT_DIR overrides only FULLTEXT_T1 directly while FULLTEXT (line 34) and FULLTEXT_T3 (line 36) remain pointed at the live screening/fulltext and screening/fulltext/T3 directories. Any test or scratch run setting FULLTEXT_DIR that reads or writes via FULLTEXT or FULLTEXT_T3 will silently touch production data, and FULLTEXT_DIR uses a different hierarchy convention from SCREENING_DIR.

**Fix:** Check how callers and tests set FULLTEXT_DIR; if it is meant to mirror SCREENING_DIR, set FULLTEXT = Path(os.environ.get("FULLTEXT_DIR") or SCREENING / "fulltext") and derive FULLTEXT_T1 = FULLTEXT / "T1" and FULLTEXT_T3 = FULLTEXT / "T3". If FULLTEXT_DIR is intentionally T1-only, document that explicitly in the docstring and provide an override for FULLTEXT and FULLTEXT_T3 as well.

### reviewer_model_agreement treats model uncertain decisions as exclusions

`scripts/screening/apply_n_rule.py:54` · methods · confidence 0.85

```
model_inc = bool(d["included_tiers"]) and not d["excluded"]
```

When the model leaves a paper uncertain (d['uncertain_tiers'] non-empty, d['included_tiers'] empty, d['excluded'] False) and routes it to review_queue.csv, model_inc evaluates to False — identical to a model exclusion. On these uncertain papers, line 55 counts every reviewer exclusion as 'same' (agreement) and every reviewer inclusion as 'different', biasing reviewer_model_agreement in summary.json. On multi-tier papers, comparing only boolean any-tier inclusion also counts agreement even when model and reviewer include different tiers.

**Fix:** Only tally same/different agreement when the model made a definite verdict (not d['uncertain_tiers']), tracking uncertain items separately, and compare included tier sets rather than any-tier booleans.

### Empty-string t1_n in a verified export wipes out decided and consensus sample size

`scripts/screening/calibration_gold.py:125` · bug · confidence 0.85

```
n = dn["value"] if dn and (not verified or e["values"].get("t1_n") is None or dn["decided_at"] >= day) else e["values"]["t1_n"] if verified and e["values"].get("t1_n") is not None else b["t1_n"]
```

Unlike fold_export (lines 83 and 89), which treats both None and "" as blank, and unlike the criterion loop (lines 110-121), which falls back when e_val == "", line 125 only checks is None / is not None. If Metalens exports an empty numeric t1_n field on a verified paper as "" instead of null, e["values"].get("t1_n") is not None is True, causing n to become "" and silently discarding both any earlier decision dn["value"] and the coders' consensus b["t1_n"].

**Fix:** Bind e_n = e["values"].get("t1_n") and check e_n in (None, "") / e_n not in (None, "") instead of is None / is not None so blank strings fall back to dn and b["t1_n"] while preserving 0 if ever present.

### counts[coder] counts all exported papers while reporting assigned sample papers

`scripts/screening/calibration_review.py:690` · inconsistency · confidence 0.85

```
"papers": len(rows), "labelled": sum(labelled(l) for l in labs.values()),
```

sample filters calibration_T1.csv to role == "sample", and counts[coder]["assigned"], todo(), and pair comparisons only consider assigned papers in sample. However, counts[coder]["labelled"], "verified", "flagged", "include", and "exclude" aggregate over all rows in by_coder[coder] without filtering to assigned sample papers, so non-sample (e.g. pilot) or unassigned records in an export inflate the reported "{labelled}/{assigned} assigned papers labelled" counts.

**Fix:** Filter each coder's rows to papers assigned to them in sample when computing counts (or track non-sample papers separately from assigned counts).

### Per-tier exclusions on multi-tier papers bypass the model_exclude review queue

`scripts/screening/fulltext_review.py:170` · methods · confidence 0.85

```
if r["excluded"]:
```

r["excluded"] is the record-level consequence from common.decide(agg, tiers), which is True only when every assessed tier is excluded. If a paper reaches full text for multiple tiers (e.g., T1|T2 or T1|T3) and the model excludes it from T1 while including it (or marking it uncertain) in another tier, r["excluded"] is False and the paper is not flagged with model_exclude in review_queue.csv. Any T1 false-negative exclusion on such a paper will therefore skip human review unless another flag happens to fire.

**Fix:** Flag any paper with at least one excluded tier: `if r["excluded"] or "exclude" in r["verdicts"].values(): reasons.append("model_exclude")`.

### load_set() reads fulltext_set.csv from FULLTEXT_T1 while docstring specifies screening/abstract/

`scripts/screening/fulltext_screen.py:105` · inconsistency · confidence 0.85

```
p = Path(path) if path else FULLTEXT_T1 / "fulltext_set.csv"
```

The module docstring (lines 10-11) states that the input is `screening/abstract/fulltext_set.csv` (written by evaluate.py --pool) and line 36 imports `SCREEN` (unused), whereas load_set() looks in `FULLTEXT_T1 / "fulltext_set.csv"` (`screening/fulltext/T1/fulltext_set.csv`). If evaluate.py --pool writes to screening/abstract/, default invocations of fulltext_screen.py will fail with SystemExit; inspecting scripts/screening/evaluate.py would settle which path is canonical.

**Fix:** Match load_set() and the module docstring to the actual path written by evaluate.py --pool (changing FULLTEXT_T1 to SCREEN on line 105 if evaluate.py writes under screening/abstract/, or updating the docstring and removing the unused SCREEN import otherwise).

### flags() does not join ai_vs_none and work_output outcomes by study

`scripts/screening/gold_v2.py:128` · methods · confidence 0.85

```
in_use = [o for o in f.get("outcomes") or [] if o.get("in_use") == "yes"]
```

Although SYSTEM and SCHEMA record a 'study' field on every arm and outcome, flags() (lines 126-132) checks ai_vs_none == 'yes' across the whole paper independently of whether an in-use work_output outcome occurs in the same study. A multi-study paper where Study 1 compares AI vs no-AI on a perception/test outcome and Study 2 compares two AI arms (no control) on a work output triggers none of F1, F2, or F3 and goes unflagged.

**Fix:** Compute AI-vs-none per study from arms (both ai_use == 'yes' and ai_use == 'no' present in the same study) and check F2/F3 only over outcomes belonging to studies that have an AI-vs-none comparison.

### --collect output filename omits tier and batch, overwriting same-day exports for the same coder

`scripts/screening/label_mobile.py:467` · data-safety · confidence 0.85

```
out = SCREEN / "labelling" / "exports" / f"labels_{coder}_{datetime.now(timezone.utc).strftime('%Y-%m-%d')}_mobile.json"
```

collect() writes to labels_{coder}_{YYYY-MM-DD}_mobile.json without including tier or batch and without checking whether the file exists. Collecting two tiers (e.g., T1 and T3) or two batches for the same coder on the same UTC date silently overwrites the first export file. It also omits out.parent.mkdir(parents=True, exist_ok=True).

**Fix:** Include tier (and batch if applicable) in the output filename (matching collect_labels.py's naming pattern) and call out.parent.mkdir(parents=True, exist_ok=True) before write_text().

### --collect overwrites same-day exports across tiers or batches and does not create the exports directory

`scripts/screening/label_mobile.py:467` · data-safety · confidence 0.85

```
out = SCREEN / "labelling" / "exports" / f"labels_{coder}_{datetime.now(timezone.utc).strftime('%Y-%m-%d')}_mobile.json"
```

collect() omits tier (and batch) from the output filename and writes directly with Path.write_text(). Collecting two tiers or two batches for the same coder on the same UTC date silently overwrites the first export file, and running --collect before screening/abstract/labelling/exports/ exists raises FileNotFoundError because out.parent.mkdir(parents=True, exist_ok=True) is not called.

**Fix:** Call out.parent.mkdir(parents=True, exist_ok=True), specify encoding="utf-8", and include tier (and an optional batch or folder stem) in the filename or refuse to overwrite an existing file without a flag.

### Cutoff boundary (< 200 / >= 200) conflicts with <= 200 / > 200 used across the rest of the screening gate

`scripts/screening/n_check.py:49` · inconsistency · confidence 0.85

```
dropped = [r for r in rows.values() if num(r.get("t1_n")) is not None and num(r["t1_n"]) < a.cutoff and units.get(r["record_id"], {}).get("is_people", "1") != "0"]
```

n_check.py treats t1_n < 200 as dropped (line 49) and human_n >= 200 as crossing upward (line 79), keeping n == 200. In contrast, n_first.py (lines 2, 42, 64-65), n_gate_check.py (line 33), and common.abstract_n_gate all drop n <= 200 and require strictly > 200 to pass. Checking scripts/screening/apply_n_rule.py (not in this bundle) would settle whether the judge-based cutoff used < 200 or <= 200; if <= 200, n_check.py omits n == 200 papers from the dropped frame and misclassifies human_n == 200 as crossing up. Additionally, the docstring (line 12) states --score checks crossings in either direction, whereas score() only checks upward crossings for rnd and no crossings for notp.

**Fix:** Verify apply_n_rule.py and align n_check.py's cutoff inequality (<= a.cutoff / > a.cutoff) with the review's sample-size rule, and either check downward crossings on notp or update the docstring.

### Re-running review_package preserves stale PDFs and ignores missing PDFs

`scripts/screening/review_package.py:82` · data-safety · confidence 0.85

```
if src.exists() and not (out / "papers" / f"{rid}.pdf").exists():
```

When review_package.py is re-run into an existing output directory after a wrong PDF in PDF_DIR has been replaced (a workflow explicitly tracked via common.rejected_pdfs()), the destination-exists check skips copying and silently leaves the outdated/wrong PDF in out/papers while overwriting the JSON. Conversely, if src does not exist, the paper is still written with source_pdf set and added to seed_manifest.skeleton.json with no warning.

**Fix:** Copy src whenever the destination does not exist or differs in size/mtime (or overwrite unconditionally), and warn or fail if src is missing.

### Judge rationale can come from a different prompt store than the displayed probability and quotes

`scripts/screening/situations_page.py:36` · inconsistency · confidence 0.85

```
stores = sorted((T1 / "llm").glob("*_gemini-3.1-pro-preview"))
```

Lines 36-38 select the judge rationale from whichever *_gemini-3.1-pro-preview directory sorts lexicographically last under T1/llm (and line 90 discards the mean probability p computed from that store), whereas lines 67 and 91-92 take the displayed probability pj and quotes from T1/fulltext_scores.jsonl, and lines 99 and 106 label both as judge (t1v2). If T1/llm contains another prompt store (such as t1v3_* or a two-digit version like t1v10_* that sorts before t1v2_*), the probability and rationale shown side by side come from different prompt runs.

**Fix:** Read judge_reasons from the exact store corresponding to fulltext_scores.jsonl (matching the prompt version recorded in scores or explicitly targeting t1v2_gemini-3.1-pro-preview), and verify that the store's mean probability matches pj.

### Unique-contribution count mishandles manual source names and multi-source pool records

`scripts/search/import_manual.py:194` · inconsistency · confidence 0.85

```
if "manual" in str(p.get("sources")):
```

import_manual.py writes each manual export under its directory name sdir.name (e.g. 'scopus', 'wos', line 222), not 'manual'. When computing how many papers were 'not found by any other source' (lines 224-226), if build_pool.py stores sdir.name in p['sources'] then 'manual' never matches and re-running after pool rebuild counts 0 unique records; conversely, if build_pool.py does tag records with 'manual', skipping every record containing 'manual' also drops records found by both an automated source and a manual source (e.g. ['openalex', 'manual']), overcounting unique contributions. Reading scripts/screening/build_pool.py would settle which failure mode occurs, but line 194 is wrong under either convention.

**Fix:** Build pool_keys per sdir from pool records that have at least one source other than the current source (e.g. any(s != sdir.name for s in (p.get('sources') or ()))).

### Latest search result file selected by os.path.getmtime instead of run timestamp

`scripts/search/paper_tables.py:135` · data-safety · confidence 0.85

```
d = json.load(open(max(fs, key=os.path.getmtime)))
```

_found() (line 135), sources_table() (line 184), and sources_table_both() (line 262) pick the latest search result file per source using os.path.getmtime. Because modification times are not preserved reliably across git clones, archive extraction, or file copies, regenerating paper tables on another machine or checkout can silently pick an older search run and publish wrong record counts.

**Fix:** Select the latest result file deterministically using the run_at field inside each JSON file (or ISO date ordering in the filename).

### PRISMA figure and flow table hardcode 'nine sources' and a fixed date window

`scripts/search/paper_tables.py:756` · inconsistency · confidence 0.85

```
rows = [("id", r"Records identified from nine sources:\\ " + n("raw") + r" returned, " + n("unique") + r" once a record returned by several sources is merged",
```

prisma_figure() (line 756) and flow_table() (line 802) hardcode 'nine sources', and flow_table() also hardcodes '1 January 2022 to 4 October 2026', whereas SOURCES (lines 90-105) defines 11 sources (all summed by _found('T1.primary') for n('raw')) and the captions state that every count is read from the stage files. Similarly, sources_table_both() (line 289) reads the frozen search window only from tiers[0] when multiple tiers are displayed.

**Fix:** Count the sources that have result files for the tier dynamically instead of hardcoding 'nine sources', read the search window from frozen_entry('T1.primary', blocks) in flow_table(), and report each tier's window in sources_table_both() if multiple tiers differ.

### Crossref abstracts are stored as raw JATS XML rather than plain text

`scripts/search/sources/crossref.py:56` · bug · confidence 0.85

```
abstract=it.get("abstract"),
```

Crossref returns abstracts formatted in JATS XML (e.g., '<jats:title>Abstract</jats:title><jats:p>...</jats:p>', inline '<jats:italic>' tags, and XML entities). Unlike nber.py (which strips markup before yielding hits), crossref.py emits the raw XML verbatim, which can break exact local phrase/Boolean matching and pollute abstracts passed to screening.

**Fix:** Strip XML tags and unescape HTML/XML entities (e.g., html.unescape + re.sub(r'<[^>]+>', ' ', ...), collapsing whitespace) on Crossref abstracts before passing them to hit().

### NBER date filtering only checks whole years, lets undated papers pass, and is ignored in count()

`scripts/search/sources/nber.py:76` · inconsistency · confidence 0.85

```
if year and ((y0 and year < y0) or (y1 and year > y1)):
```

NBER.harvest() truncates date_from and date_to to 4-digit years (lines 65-66), admitting months of out-of-window papers whenever bounds are not Jan 1 / Dec 31 even though displaydate (month+year) and publisheddate are present on each row; moreover, records where year cannot be parsed (year is None) bypass the check entirely. NBER.count() (lines 59-61) also accepts date_from/date_to and silently ignores them, returning all-time counts.

**Fix:** In harvest(), parse publisheddate (or month+year from displaydate) and compare at day/month granularity against date_from and date_to, and explicitly document or warn that count() cannot apply date bounds on the NBER endpoint.

### GLYPH regex strips real /<letter><digits> tokens and has a redundant branch

`scripts/textnorm.py:16` · bug · confidence 0.85

```
GLYPH = re.compile(r"/C\d+|/[A-Za-z]\d+")
```

The /C\d+ branch is completely redundant with /[A-Za-z]\d+, and matching any ASCII letter after '/' strips legitimate text tokens such as quarters ('2024/Q1', '2024/Q2'), model names ('GPT-4/o1', 'GPT-4/o3'), arm/version tags ('/t1', '/s1', '/v2'), and units ('/m2', '/h1'). This causes false verification positives (norm('2024/Q1') == norm('2024/Q2') == '2024' and norm('GPT-4/o1') == norm('GPT-4/o3') == 'gpt4') as well as false negatives whenever one side has spaces around the slash ('2024 / Q1' -> '2024q1' vs '2024/Q1' -> '2024').

**Fix:** Remove the redundant /C\d+| branch and restrict GLYPH to the actual glyph-placeholder prefixes pypdf emits in the corpus (for example r"/[CGga]\d+" rather than all 52 letters [A-Za-z]).

### Unfiltered and unguarded extractions.jsonl lookups silently bias row_stats and routing counts

`labeling/compare.py:275` · bug · confidence 0.80

```
model_counts = {e["record_id"]: e.get("n_results", 0) for e in ext}
```

Three failure modes arise from how extractions.jsonl is joined: (1) line 275 does not filter e.get('status') == 'done' (unlike checks_table() line 208 and main() line 288) and does not guard against None values, so a non-done record or null n_results overwrites a paper's count with 0 or None (crashing on n_model - deleted at line 159); (2) in row_stats() line 156, if extractions.jsonl is missing or lacks a reviewed paper's record_id, model_counts.get(p['record_id'], 0) silently returns 0, forcing matched = 0 and pulling recall and precision toward 0 instead of flagging missing data; (3) in checks_table() line 231, any reviewed stratum-U paper absent from extractions.jsonl is silently classified as not routed (r not in rout_ids).

**Fix:** Build model_counts only from done records using (e.get('n_results') or 0) (and similarly guard quotes_total/quotes_failed with 'or 0' on line 210), exclude or raise an error when a reviewed paper in row_stats() is missing from model_counts, and restrict rou/unr in checks_table() to papers present in done (reporting any missing papers explicitly).

### n_excl_pool is derived by subtracting n_kept_pool from n_pool, silently counting unscreened pool records as exclusions

`screening/abstract/T1/compare.py:262` · bug · confidence 0.80

```
n_excl_pool = n_pool - n_kept_pool
```

n_pool is len(in_pool) from abstracts.csv (line 464), whereas n_kept_pool is summed over rows from llm_labels.csv (dec). If any in_pool record in abstracts.csv lacks entries in llm_labels.csv (for example, a record without an abstract or not yet screened), n_pool - n_kept_pool (used in recall_table line 262, summary_table line 311, and main_table line 349) silently counts it as excluded by the screener and multiplies it by the elusion rate to compute missed records and implied recall.

**Fix:** Compute n_excl_pool directly as sum(1 for r in rows if r["in_pool"] and r["verdict"] == "exclude") and check or report any in_pool records missing from llm_labels.csv.

### _other does not apply taxonomy/mapping.csv term mapping or deduplication to open multi fields

`scripts/extraction/metalens.py:403` · inconsistency · confidence 0.80

```
return [term if x == "other" else x for x in val]
```

For open enum fields (lines 399-401), _other() checks T.mapped(v['field'], cell) so proposed terms folded into accepted taxonomy codes via taxonomy/mapping.csv become canonical codes. For open multi fields (lines 402-403), _other() skips the term mapping completely and substitutes the raw free-text term; if that term (or its mapped code) already exists in val, it also produces a duplicate value in the list.

**Fix:** Look up the normalized proposed term in T.term_mapping() (or via T.mapped) for multi fields too, substituting the mapped code when available and otherwise term, and deduplicate the resulting list while preserving order. Checking taxonomy.py and mapping.csv will confirm which open multi fields currently have active mappings.

### units_verified marks 'unsure' and 'model_only_drop' estimands as verified, contradicting its docstring

`scripts/extraction/pull.py:249` · inconsistency · confidence 0.80

```
if m.get("match") in ("matched", "model_only_keep", "model_only_drop", "unsure"):
```

The docstring of units_verified states it returns '(task, outcome) of the MODEL's estimands the coder matched or kept', yet line 249 also includes 'model_only_drop' and 'unsure'. Including 'unsure' treats a unit where the coder explicitly flagged uncertainty as verified in downstream consumers. Whether 'model_only_drop' is intended to count as a verified unit depends on downstream usage in merge.py and coder_checks.py (not in this bundle), but 'unsure' directly contradicts both the function name and docstring.

**Fix:** Exclude 'unsure' from units_verified (and exclude 'model_only_drop' as well, or update the docstring if dropped estimands are intentionally counted as reviewed units).

### Single full-sample stratum weight is biased within splits when split counts are rounded

`scripts/screening/sample_labels.py:129` · methods · confidence 0.80

```
weight = (len(members) / len(pool)) / (k / n) if k else 0
```

Each sampled record receives one weight based on the full-sample stratum size k, but lines 130-131 allocate test and tune_dev with integer rounding (n_test = round(k * test_share), n_dev = round((k - n_test) * dev_share)). Whenever those products are non-integer (notably in smaller strata, e.g., k=10 yields 20% in tune_dev versus 15% for k=100, and k=3 yields 0 in tune_dev), the per-split sampling fraction differs across strata and weighted metrics evaluated on test or tune_dev alone are biased. In addition, dividing by len(pool) rather than sum(len(v) for v in by.values()) causes stratum weights not to sum to 1 if any pool record matches no stratum rule.

**Fix:** Compute split-specific weights (stratum pool share divided by stratum share within that split) or record stratum pool counts so evaluation scripts re-weight each split by N_h / n_split_h, and assert that every pool record is assigned to a stratum.

### s2_search.py enforces window end d1 locally but never enforces window start d0

`scripts/search/s2_search.py:218` · bug · confidence 0.80

```
records = [r for r in (_record(p) for p in raw.values()) if in_window(r, d1)]
```

Because Semantic Scholar's bulk API query filters only by calendar year (years = range(d0.year, d1.year + 1)), line 218 checks in_window(r, d1) (upper bound only) and never filters out records dated before d0. If a variant's frozen window or blocks['date_from'] starts after January 1 (e.g. 2022-11-30), or if an S2 record has year == d0.year with a publicationDate in the prior year, pre-window records are silently kept and stored under window [d0, d1].

**Fix:** Also enforce the lower bound d0 locally for records with a full date (e.g., keep records where not r['date'] or len(r['date']) < 10 or r['date'] >= d0.isoformat()) alongside in_window(r, d1).

### _decompose() silently truncates Crossref/NBER queries in row-major order, dropping later technology terms

`scripts/search/render.py:197` · methods · confidence 0.78

```
if len(queries) >= max_queries:
```

_decompose() generates the Cartesian product of groups[0] (technology terms) and groups[1] (anchor terms) with 'for t in tech: for a in anchors:' and returns immediately once len(queries) reaches max_queries=60 without warning. Whenever len(tech) * len(anchors) > 60 (for instance, 12 technology terms in A1_generic|A2_systems times 10 anchor terms), every technology term after the first 6 (such as specific system names in A2_systems) is silently omitted from all Crossref and NBER queries. Actual impact depends on block sizes in blocks.json and whether Crossref/NBER harvest via render.render().

**Fix:** Remove the silent truncation or raise/warn when len(tech) * len(anchors) > max_queries, and if capping is necessary, cap anchors per technology term (or iterate anchors in the outer loop) so every technology term is queried.

### Arms, sample sizes, and roles are flattened across tasks instead of scoped by task_id

`scripts/analysis/team_vs_solo.py:121` · bug · confidence 0.75

```
arms.setdefault(V(a.get("arm_id")), a)
```

Each outcome o carries o['task_id'] (line 178), but collect() merges every task's arms into one paper-level dict using setdefault. If a multi-task paper reuses local arm IDs (such as A1, A2, A3) across tasks with different n_arm or arm roles, later tasks silently inherit the first task's n_arm and kinds, corrupting SD recovery (line 60), SE-to-SD scaling (line 80), J(n1, n2), and role classification. Even when arm IDs are unique across tasks, As (line 161) pools AI arms from all tasks, so len(cands) > 1 falsely stamps 'several AI arms, all paired' (line 180) on tasks with a single AI arm. Inspecting record.json files for multi-task papers with AI-alone arms would confirm whether arm IDs collide across tasks in this corpus.

**Fix:** Index arms, kinds, n_arm, a_of_h, and th_pairs by task_id and look up o['task_id'] for each outcome.

### Run-matching key ignores task_label.key_of rule for non-single-task entries

`scripts/dashboard/task_types.py:82` · inconsistency · confidence 0.75

```
why = next((a.get("reason") for a in (r.get("runs") or {}).values() if (a.get("entry_type"), (a.get("task_label") or "").strip() or None) == key), "")
```

scripts/extraction/task_label.py defines key_of(a) as what two runs must agree on: the entry kind and, only for a single task, the label. For a bundle, general work, or non-task entry, r.get("adopted") is None; if a model run returned that entry_type while also emitting a non-empty task_label string (such as "other" or "none"), line 82 compares (entry_type, label) against (entry_type, None), fails to match, and silently stores an empty reason in task_types.json.

**Fix:** Reuse L.key_of(a) == key directly (since task_label is already imported as L) or ignore a.get("task_label") whenever a.get("entry_type") is not a single task.

### adjudication_final() leaves final_verdict uncorrected after post-hoc cell corrections

`scripts/final/build.py:119` · bug · confidence 0.75

```
if c["field"] == "rationale":
```

adjudication_final() pulls the five T1 criterion cells from labels_reference.csv (which has post-hoc corrections applied, per the docstring) and overrides rationale from adjudication_corrections.csv, but takes final_verdict verbatim from the original uncorrected adjudication.csv (line 124). Any post-hoc correction in adjudication_corrections.csv that changes a criterion cell enough to flip the T1 verdict (or directly corrects final_verdicts, category, or theme) leaves final/src/abstract_screening/human_labels/adjudication.csv with a stale final_verdict that contradicts the criterion cells on the same row. Inspecting screening/abstract/adjudication_corrections.csv and scripts/screening/correct_adjudication.py would settle whether any existing row's verdict flipped.

**Fix:** Derive final_verdict from the corrected criterion cells in labels_reference.csv using the decision rule in scripts/screening/common.py (exclude if any cell is false, include if all are true, full_text otherwise), and apply any corrections to category, theme, or final_verdicts from adjudication_corrections.csv as well.

### candidates() omits gold v1 papers with open c1 or true c2 when c1 is not true

`scripts/screening/gold_v2.py:102` · methods · confidence 0.75

```
return sorted(rid for rid, r in g.items() if r["t1_ai_treatment"] == "true")
```

Narrowing criteria 1 and 2 under t1v3 cannot flip "false" to "true", but it can resolve an open/unclear ("") t1_ai_treatment cell to "false" (turning verdict_v2 from "open" to "exclude") and can change t1_work_outcome from "true" to "false" on papers where t1_ai_treatment is "" or "false". Filtering strictly on r["t1_ai_treatment"] == "true" skips any such gold v1 records from the fact pass and flagging. Checking calibration_gold.csv would settle whether any records have t1_ai_treatment == "" or (t1_ai_treatment == "false" and t1_work_outcome == "true").

**Fix:** Select r["t1_ai_treatment"] != "false" or r["t1_work_outcome"] == "true" in candidates(g), and update at_stake() to treat F1/F2 as at stake whenever t1_ai_treatment != "false".

### fold() copies dropped_tiers from other onto canon even for tiers where a copy survived

`scripts/screening/identity.py:209` · bug · confidence 0.75

```
canon["dropped_tiers"].setdefault(t, v)
```

When canon survived in tier t (t in canon["retrieved_by"] and not in canon["dropped_tiers"]) and duplicate other was dropped in tier t (t in other["dropped_tiers"]), line 209 marks tier t as dropped on canon. Conversely, if canon was dropped in tier t while other survived in tier t, t is added to canon["retrieved_by"] (line 193) but never removed from canon["dropped_tiers"]. In addition, line 215 overwrites dropped["dropped_tiers"] and line 326 resets it to {} on rerun, losing other's original tier drop reasons. Inspecting build_pool.py would settle how downstream code interprets overlapping retrieved_by and dropped_tiers.

**Fix:** Only copy dropped_tiers entries for tiers not in canon["retrieved_by"], and delete from canon["dropped_tiers"] any tier present in canon["retrieved_by"].

### _collect_gemini zips responses positionally even when response count mismatches request count

`scripts/screening/llm_screen.py:189` · data-safety · confidence 0.75

```
for cid, resp in zip(entry["custom_ids"], responses):
```

Line 186 warns when len(responses) != entry['n'], yet _collect_gemini() proceeds to zip entry['custom_ids'] and responses by index and marks entry['status'] = 'collected'. If a batch job returns fewer responses than requests because a middle item was dropped, positional zipping silently records subsequent papers' screening decisions under the wrong record_id and run number.

**Fix:** If responses is non-empty and len(responses) != entry['n'], abort collection for that batch (do not write to store or mark collected) so the mismatch can be inspected without corrupting record IDs.

### Manual exclusion count nd subtracts external exclusions.auto size from model.dropped and can omit 'Left out:' prefix

`dashboard/js/main.js:97` · bug · confidence 0.70

```
const lo = model.leftOut || {}, na = Object.keys((ctx.exclusions || {}).auto || {}).length, nd = Object.keys(model.dropped || {}).length - na, nt = Object.keys((ctx.exclusions || {}).same_trial || {}).length;
```

nd is calculated by subtracting the total key count of ctx.exclusions.auto from model.dropped instead of partitioning model.dropped itself. If ctx.exclusions.auto contains any record ID not present in this release's model.dropped (or overlapping another exclusion reason), na overcounts and nd undercounts—potentially becoming negative (and since a negative number is truthy, line 100 would print a negative paper count). In addition, when lo.entries and nd are 0 while na > 0 (or nt > 0), lines 101-102 append "; <n> papers..." directly after "main specifications" without the ". Left out:" prefix. Inspecting derive.js and exclusions.py would settle whether exclusions.auto is guaranteed to be a subset of model.dropped in every release.

**Fix:** Partition the keys of model.dropped against (ctx.exclusions || {}).auto so na counts only dropped records in auto and nd counts the remaining dropped records (guaranteeing nd >= 0), and assemble the non-empty "Left out" clauses in an array joined with "; " prefixed by ". Left out: ".

### Subgroup outcomes without cell n fall back to full-arm n_arm when converting SE to SD

`scripts/analysis/team_vs_solo.py:57` · methods · confidence 0.65

```
n = c.get("n") or n_arm.get(c["arm_id"])
```

Line 178 records o['subgroup'], indicating that outcomes can represent subgroups rather than the full arm. When a subgroup outcome reports cell SE (line 60) or contrast SE (lines 78-80) without subgroup sample sizes c['n'], both line 57 and line 78 substitute the full-arm n_arm. Multiplying a subgroup SE by sqrt(N_arm) instead of sqrt(n_sub) inflates the implied SD/sp by sqrt(N_arm / n_sub) and shrinks g by the same factor. Inspecting scripts/extraction/arm_stats.py and labeling/ai_alone/stats/*.json would settle whether subgroup outcomes with SEs and missing cell n occur in practice.

**Fix:** Only fall back to n_arm when o['subgroup'] denotes the overall sample; for subgroup outcomes with missing cell n, leave n as None so SE-to-SD conversion is not performed with the full-arm sample size.

### Broad occupation explorer 'Mean rank' sort does not switch when toggling from US to Global

`dashboard/js/adoption.js:1734` · inconsistency · confidence 0.45

```
return b.mean_pctile - a.mean_pctile;
```

When switching the Broad Occupation Explorer from US to Global (state.broadGeo = 'global'), the Anthropic, OpenAI, and ATLAS columns and their individual sort options switch from *_us to *_global via getA/getO/getG, but the default 'Mean rank' sort still orders by r.mean_pctile. Inspecting dashboard/data/adoption/adoption.json would settle whether r.mean_pctile is computed solely from US shares (which is likely since Microsoft is US-only), causing Global mode to remain sorted by US rank.

**Fix:** Inspect adoption.json; if mean_pctile is US-only, either compute the mean percentile dynamically from the active geography's columns or label the sort button 'Mean rank (US)'.

### Missing occupations or missing OpenAI data in regional comparison are coerced to 0% instead of missing

`dashboard/js/adoption.js:2066` · methods · confidence 0.45

```
const av = aMap.get(name) || 0;
```

In drawRegionOccBars (lines 2051-2077), any occupation absent from rp.anth.occ or rp.oai_major.occ (or if rp.oai_major is missing, which line 2052 guards against) is coerced to 0 and displayed as '0%' on line 2076 rather than '—', and summed as 0 in the combined top-5 sort on line 2054. Inspecting dashboard/data/adoption/geo_analytics.json would settle whether occ arrays contain all 22 major groups or are truncated to top-K (in which case non-overlapping ranks are wrongly shown as 0%).

**Fix:** Check aMap.has(name) / oMap.has(name), render '—' when a share is unavailable instead of '0%', and verify geo_analytics.json includes all 22 major groups per region.

### ceiling() and rows_table() omit the filled == 'model' filter applied in accuracy()

`labeling/compare.py:116` · inconsistency · confidence 0.45

```
if c["reviewed"] == "1" and c["role"] in ("primary", "second"):
```

accuracy() restricts to c['filled'] == 'model' (line 85), whereas ceiling() (line 116) and rows_table() (lines 181 and 185) omit that filter. If human_cells.csv includes empty optional cells (filled != 'model'), ceiling() counts blank-blank pairs as two-coder agreement (inflating the ceiling column relative to the model accuracy columns in accuracy_table()) and rows_table() counts matched rows with zero model-filled numbers as confirmed; if it includes coder-added rows, ceiling() pairs unrelated rows by list index and rows_table() mixes added rows into matched-row statistics. Inspecting scripts/extraction/collect_labels.py to see what values the filled column takes in human_cells.csv would settle whether this actually corrupts the numbers.

**Fix:** Check the semantics of filled in scripts/extraction/collect_labels.py and apply a consistent filter across accuracy(), ceiling(), and rows_table() (e.g., filtering filled == 'model' in ceiling() and on matched-row checks where appropriate, or filtering out empty-empty pairs explicitly).

### Taxonomy page does not filter out papers listed in exclusions.json

`scripts/dashboard/taxonomy_page.py:55` · inconsistency · confidence 0.45

```
outs, oopt = table(rel / "tables" / "outcomes.json")
```

The page header states it shows how extracted terms map to the categories the figures use, yet taxonomy_page.py aggregates outcomes.json, entries.json, and results.json without consulting rel/exclusions.json (produced by scripts/dashboard/exclusions.py for the dashboard to omit excluded papers and duplicate trial reports). If the release's table files retain those papers and leave filtering to dashboard/js/derive.js, the taxonomy page's counts and term lists include excluded and duplicate studies absent from the analysis figures. Checking scripts/dashboard/build.py and dashboard/js/derive.js (not in this bundle) would settle whether tables/*.json contains excluded papers.

**Fix:** If tables/*.json includes papers listed in exclusions.json, load rel/exclusions.json and drop excluded records before aggregating outs, ents, and res (or state explicitly on the page that counts are prior to exclusions).

### Mapping studies to record ids by title alone collides on duplicate titles

`scripts/dashboard/taxonomy_page.py:71` · bug · confidence 0.45

```
rid_of = {v.get("title"): k for k, v in studies.items()}
```

rid_of indexes studies.json solely by title. If two records in a release share the same title (such as a working paper and a published version of the same trial, or records with missing titles), the later record id overwrites the earlier one; lookups via rid_of.get(r.get("_title")) then link references to the wrong paper page (line 74) and pull the other paper's task labels, descriptions, reasons, and quotes from task_types.json whenever task_id values collide (line 103). Inspecting scripts/dashboard/build.py (not in this bundle) would settle whether tables/*.json carries a direct record-id column and whether studies.json can hold duplicate titles.

**Fix:** Use a direct record-id column from tables/*.json if present, or disambiguate rid_of by (title, study_label) and raise an error on key collisions.

### Reads raw split record.json directly instead of merged/corrected records

`scripts/extraction/arm_stats.py:110` · inconsistency · confidence 0.45

```
rec = json.loads((ROOT / "labeling/split" / rid / "record.json").read_text(encoding="utf-8")); rec = rec.get("record", rec)
```

arm_stats.py loads labeling/split/<rid>/record.json directly rather than reading via scripts/extraction/records.py or the merged canonical dataset. Because hand corrections are kept in labeling/split/fixes.jsonl and coder corrections are merged separately, any fix to an arm's participant_type (affecting ai_alone_arm/noai_reference), arm_id, or tasks/outcomes may be missed in scaffold(rec). Inspecting scripts/extraction/records.py, scripts/extraction/fixes.py, and scripts/analysis/team_vs_solo.py would settle whether fixes are applied in place to record.json or overlaid at read time.

**Fix:** Load records through the shared record loader (scripts/extraction/records.py) or canonical merged dataset so arm_stats.py sees the same arm/task IDs and classifications as team_vs_solo.py.

### Globbing CORRECTIONS/*.json may mix validation-workflow files into full-record cells and mark deleted rows unchanged

`scripts/extraction/collect_labels.py:53` · bug · confidence 0.45

```
for p in sorted(CORRECTIONS.glob("*.json")):
```

The repository map indicates that pull.py stores validation-workflow corrections as labeling/corrections/<rid>.<coder>.<mode>.json alongside full-extraction files <rid>.<coder>.json. Because collect_labels.py globs every *.json in CORRECTIONS and emits every cell of cells_of(mp, rid) with human_value = val and changed = 0 unless its path appears in c["diffs"], any partial validation-workflow file whose rid matches load_model(rid) would fabricate unchanged cells for all unreviewed fields. Likewise, cells belonging to model tasks/arms/rows listed in c["deleted"] are still emitted by cells_of(mp, rid) as unchanged unless pull.py also records them in diffs or labeling/compare.py excludes them using row_alignment.csv. Inspecting scripts/extraction/pull.py and labeling/compare.py would settle both points.

**Fix:** Restrict the glob or filter out validation-workflow files not meant for full-record evaluation, and skip cells whose path starts with any deleted node path in c.get("deleted").

### Complexity cache key omits complexity_prompt() and COMPLEXITY_SCHEMA hash

`scripts/extraction/complexity.py:54` · data-safety · confidence 0.45

```
ans = cached_call(cache, client, f"complexity:{r}:{h}", S.complexity_prompt(), user_text(d),
```

score_task writes to Cache(store_dir(model) / f"{rid}.jsonl") with key f"complexity:{r}:{h}", hashing only the four task descriptions. If store_dir(model) keys only on the main extraction prompt hash (schema.prompt_hash()) without incorporating complexity_prompt() or COMPLEXITY_SCHEMA, editing labeling/complexity_rubric.md will silently reuse stale cached complexity scores. Inspecting prompt_hash() in scripts/extraction/schema.py and store_dir() in scripts/extraction/extract.py would settle whether the complexity rubric is already included in store_dir(model).

**Fix:** Include a hash of S.complexity_prompt() and S.COMPLEXITY_SCHEMA in the cache key (e.g. f"complexity:{ph}:{r}:{h}").

### --run filter may skip all papers for secondary runs when stability.json stores only the first run

`scripts/extraction/design_disagreements.py:68` · bug · confidence 0.45

```
if S.get("run") != run:
```

The CLI accepts --run (e.g. r3), but gather() skips any paper whose stability.json has S.get('run') != run. According to stability.one's signature ('the first run carries the estimate comparison and the two-run annotation'), stability.json may only store the first run (e.g. r2) when multiple runs exist, in which case --run r3 silently skips every paper and emits an empty report. Inspecting stability.one in scripts/extraction/stability.py is needed to settle whether stability.json ever stores other runs.

**Fix:** If runs/<run>/design.json exists and stability.json is for another run, load and align the requested run via stability.load and stability.align instead of skipping the paper.

### Raw value_of equality may diverge from stability.compare_design and text_same on free-text fields

`scripts/extraction/design_disagreements.py:78` · inconsistency · confidence 0.45

```
if value_of(ps.get(f)) != value_of(rs.get(f)):
```

Lines 78, 89, and 101 re-implement design-cell comparison with raw value_of(...) != value_of(...), whereas stability.py exposes compare_design and text_same ('Two free-text cells name the same thing: equal after normalisation, or one contains the other'). RULES['ai_model'] on line 31 explicitly mentions wording-only differences like 'Copilot in Bing' vs 'Microsoft's Copilot in Bing'. If stability.compare_design uses text_same (or normalizes multi-value lists differently from value_of), design_disagreements.py reports different disagreement counts and rates than stability.py. Inspecting compare_design and value_of in scripts/extraction/stability.py would settle this.

**Fix:** Reuse stability.compare_design (or stability.text_same for free-text fields) so disagreement counts match stability.py.

### migrations.py drift() calls extract.load_model instead of records.load_record

`scripts/extraction/migrations.py:83` · inconsistency · confidence 0.45

```
m = load_model(c["record_id"])
```

merge.py uses records.all_records() so four-pass split records under labeling/split/ win over legacy labeling/model/ files, whereas migrations.py imports load_model from the legacy scripts/extraction/extract.py. Unless extract.load_model internally delegates to records.load_record (which cannot be confirmed without extract.py's implementation), drift() either silently skips four-pass papers (returning []) or compares coder diffs against stale legacy records.

**Fix:** Inspect scripts/extraction/extract.py:load_model to confirm whether it reads labeling/split/; if not, import and call `load_record` from `.records` in migrations.py.

### Re-running a paper with a halved pass-c call may re-trigger the truncated API call

`scripts/extraction/split.py:1354` · data-safety · confidence 0.45

```
ans = cached_call(cache, client, k, estimates_prompt(), estimates_user(title, es, ex, text, active, note), ESTIMATES_SCHEMA,
```

When a pass-c request under key k truncates and is split into f"{k}a" and f"{k}b" (lines 1301-1302), ask() does not check whether those split keys are already present in cache.calls before calling cached_call on k. If scripts/extraction/llm.py's cached_call does not cache truncated failures under k, re-running split.py on that paper (e.g., after pass d fails) will pay for the full truncated max-token model call on k again before falling back to the cached halves—and if the retry happens not to truncate, it will return a different answer than the previously cached halves. Inspecting scripts/extraction/llm.py (cached_call) would settle whether truncated failures are cached.

**Fix:** Before calling cached_call on k in ask(), check whether the split child keys already exist in cache.calls and recurse directly into the two halves if so.

### mapped() does not apply term_mapping() to multi-select open fields

`scripts/extraction/taxonomy.py:1181` · bug · confidence 0.45

```
if v == "other" and term:
```

Two open-vocabulary variables are multi-select (data_source on line 391 and focus_topic_secondary on line 426), where _val(cell) is a list of codes (such as ['experimental_data', 'other'] or ['other']) rather than the string 'other'. Because mapped() tests `v == 'other'`, it evaluates to False for lists and silently skips term_mapping() for those fields. Inspecting scripts/extraction/schema.py and callers of mapped() would settle how 'proposed' is stored on multi cells and whether mapped() is invoked on them.

**Fix:** When `isinstance(v, list)` and `'other' in v` with a non-empty `term`, replace `'other'` with the mapped code from term_mapping() and deduplicate the resulting list.

### Multi-label j_tasks category comparison may mismatch list storage or comma spacing

`scripts/extraction/validation_report.py:154` · inconsistency · confidence 0.45

```
t.add(("category agreement coder–model", "task category"), norm(r.get("category")) == labels[tid])
```

For bundle and general_work entries, validation_presets.py line 153 instructs coders to type comma-separated labels into the enum column via allow_other. If record.json stores task_label as a list of codes, norm(tk.get("task_label")) returns a tuple whereas norm(r.get("category")) returns a string, making equality always False; even when both are strings, minor comma-spacing differences ("a, b" vs "a,b") cause spurious disagreements in both coder-model and coder-coder comparisons. Checking scripts/extraction/task_label.py and scripts/extraction/records.py would settle whether task_label is stored as a list or comma-separated string.

**Fix:** Canonicalize task_label and j_tasks.category into a normalized tuple of comma-split tokens (splitting strings on ",", stripping and lowercasing each non-empty label) before comparing.

### Splitting final_verdicts on whitespace drops the verdict if a space follows 'T1:'

`scripts/final/build.py:124` · bug · confidence 0.45

```
rid = r["record_id"]; v = next((x.split(":", 1)[1] for x in re.split(r"[;,\s]+", r.get("final_verdicts", "")) if x.startswith("T1:")), "")
```

Because re.split(r"[;,\s]+", ...) splits on whitespace before matching 'T1:', any value with a space after the colon (e.g. 'T1: include; T3: exclude') splits into ['T1:', 'include', ...], so x.split(':', 1)[1] returns '' and silently erases final_verdict (also making v.strip() on line 126 contradictory). Multi-word verdicts would also be truncated at the first space. Inspecting screening/abstract/adjudication.csv or scripts/screening/adjudicate_ui.py would settle whether current rows include a space after 'T1:'.

**Fix:** Extract the T1 verdict with a regex that allows optional whitespace after the colon, e.g. m = re.search(r"(?:^|[;,\s])T1:\s*([^;,\s]+)", r.get("final_verdicts", "")) (or match up to the next delimiter/tier tag if verdicts can contain spaces).

### Human-label CSVs lacking a 'tiers' column bypass T1 filtering

`scripts/final/build.py:179` · bug · confidence 0.45

```
if rows and "tiers" in rows[0]:
```

build_src() copies five shared abstract-screening CSVs (labels_sample.csv, labels_long.csv, labels_long_raw.csv, labels_reference.csv, labels_disagreements.csv) into the T1-only folder final/src/abstract_screening/human_labels/, but only filters to T1 rows when the file has a 'tiers' column. If any of those five files omits 'tiers' (as the defensive column check suggests), T3-only records are copied unfiltered into T1's human_labels/ directory. Also, if filtering ever leaves rows empty, line 181 writes an empty file without a header instead of preserving reader.fieldnames. Inspecting the headers of those five CSVs in screening/abstract/ would settle whether any lacks 'tiers'.

**Fix:** Collect the T1 record_id set from labels_sample.csv first and filter all five CSVs to record_ids in that set (and use reader.fieldnames when calling write_csv).

### Lexicographic filename sorting in newest_exports can pick an older browser download over a newer duplicate

`scripts/screening/batch_reference.py:47` · data-safety · confidence 0.45

```
for f in sorted(glob.glob(str(Path(folder) / "labels_*.json"))):
```

Both batch_reference.py (line 47) and batch_review_page.py (line 42) pick each coder's newest export by taking the last file in lexicographic filename order. If a coder exports twice with the same base filename (for example on the same day) and the browser saves the newer download as 'labels_coder1_2026-10-15 (1).json', ASCII space (0x20) sorts before '.' (0x2E), so the newer '(1)' file is processed first and silently overwritten by the older unnumbered file. Inspecting the export filename format and JSON schema in scripts/screening/label_ui.py and label_mobile.py would settle whether duplicate filenames can occur and whether an internal timestamp is stored.

**Fix:** Order exports by an internal export timestamp field in the JSON if present, or by file modification time (Path(f).stat().st_mtime) rather than raw filename order.

### Predatory-journal flagging runs before identity.link() merges versions of a paper

`scripts/screening/build_pool.py:543` · inconsistency · confidence 0.45

```
e["predatory_list"] = next((listed[n] for n in map(norm_journal, e["venues"])
```

Step 5 flags predatory_list before Step 5b calls identity.link(kept, prefer_ids()). If identity.fold() merges a predatory-journal version into a preprint version without propagating predatory_list, the surviving record loses the flag contrary to the docstring rule ("A record is flagged if any of its versions appeared in a listed journal"); conversely, other_venue() (lines 538-540) cannot see an exception DOI prefix or exception record_id that resides on the other merged record. Inspecting fold() in scripts/screening/identity.py (not in this bundle) would settle whether predatory_list itself is propagated.

**Fix:** Run Step 5 predatory-journal flagging after Step 5b identity.link() so it evaluates the complete merged venues, dois, and canonical record_id of every paper.

### Sample-size confidence entry uses key 'n' instead of preset field name 't1_n'

`scripts/screening/calibration_adjudication.py:251` · inconsistency · confidence 0.45

```
conf["n"] = {"level": "low" if nflags or (dn is None and len(nvals) != 1) else "high",
```

All four criteria in conf (line 240) are keyed by their exact preset field names (t1_ai_treatment, t1_work_outcome, t1_per_person_team, t1_design), whereas the sample-size field is named 't1_n' in build_preset() (line 102) and entry (line 250) but keyed as 'n' in conf. Because there is no t1_n_review field, conf['n']['notes'] is the only place in the record containing decided_text(dn) and t1_n flag details (nflags). If Metalens matches confidence keys to preset field names, both the triage level and the sample-size flag notes will be silently ignored. Inspecting scripts/screening/fulltext_metalens.py and Metalens's ingest/UI code would settle whether Metalens expects 't1_n' or 'n'.

**Fix:** Verify how fulltext_metalens.py and Metalens map entry['confidence'] keys to fields, and if keyed by field name change conf['n'] to conf['t1_n'].

### Reads labels_reference.csv directly instead of common.load_reference(), potentially missing later batches

`scripts/screening/fulltext_judgement_page.py:48` · inconsistency · confidence 0.45

```
ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
```

scripts/screening/common.py exposes load_reference(), whose docstring notes that labels_reference.csv is only "the first batch", while batch_reference.py and topup_sample.py handle additional labelling batches. Reading labels_reference.csv directly will omit abstract-stage reference labels (showing blank dashes) for any paper from a subsequent batch. Checking the full body of common.load_reference() (not included in this bundle) would settle whether later batch files are merged there.

**Fix:** Import and call load_reference() from .common instead of reading SCREEN / "labels_reference.csv" directly.

### candidates() excludes papers with non-true criterion 1 or unclear cells despite t1v3 narrowing both criteria 1 and 2

`scripts/screening/gold_v2.py:102` · methods · confidence 0.45

```
return sorted(rid for rid, r in g.items() if r["t1_ai_treatment"] == "true")
```

candidates() restricts fact extraction and flagging to papers with t1_ai_treatment == 'true' in gold v1, and at_stake() (line 138) only triggers F3 when t1_work_outcome == 'true'. Narrowing criteria 1 and 2 can also change (1) t1_work_outcome from 'true' to 'false' on papers where t1_ai_treatment was 'false' or '' (unclear), and (2) an unclear ('') cell on criterion 1 or 2 to 'false', flipping verdict from 'open' to 'exclude'. Inspecting screening/fulltext/T1/calibration_gold.csv (not in this bundle) is needed to settle whether any calibration papers actually had unclear cells or c2='true' with c1!='true'.

**Fix:** Include papers with t1_ai_treatment in ('true', '') or t1_work_outcome in ('true', '') in candidates(g), and treat '' as at stake alongside 'true' in at_stake().

### Concurrent worker threads for r1 and r2 access the same per-paper cache file via separate Cache instances

`scripts/screening/n_first.py:272` · data-safety · confidence 0.45

```
futs = {ex.submit(one, rid, (pool.get(rid) or {}).get("title", ""), run, client, a.model, store): (rid, run) for rid, run in jobs}
```

jobs orders (rid, "r1") and (rid, "r2") consecutively (line 265), so with the default --workers 4 and --runs r1,r2, two threads call one() on the same rid concurrently and each constructs its own Cache(store / f"{rid}.jsonl") (line 103). Unless Cache in scripts/extraction/llm.py (not in this bundle) uses OS file locking or a global path-keyed lock across instances, concurrent writes can interleave/corrupt the JSONL cache or lose one run's cached entry. Inspecting Cache in scripts/extraction/llm.py would settle whether cross-instance concurrent writes are safe.

**Fix:** Parallelize over distinct rids (running r1 and r2 sequentially per paper), or share one thread-safe Cache per rid, or write separate cache files per (rid, run).

### gate_check_table filters out gate == 'passed' for pilot set 1 as well as set 2

`scripts/search/paper_tables.py:600` · bug · confidence 0.45

```
drawn = sum(1 for r in sample if r["set"] == no and r.get("gate") != "passed")
```

The docstring (lines 588-590) explains that only set 2 had extra passed papers added to labels_sample.csv after the reader labelled the exclusions, whereas set 1 (the pilot) is a stratified draw of 30 papers that includes passed papers (counted in ps on line 613). Because r.get('gate') != 'passed' is applied inside the loop to both set 1 and set 2, if labels_sample.csv records gate == 'passed' for set-1 passed papers, the pilot's 'Papers drawn' row is undercounted. Inspecting screening/fulltext/T1/sample_size/labels_sample.csv or scripts/screening/n_sample.py would settle whether set 1 uses gate == 'passed'.

**Fix:** Apply the gate != 'passed' exclusion only when no == '2': drawn = sum(1 for r in sample if r['set'] == no and (no != '2' or r.get('gate') != 'passed')).

### refine() in report()/write() likely overwrites citation links in matched, contradicting filter metadata

`scripts/search/snowball.py:196` · inconsistency · confidence 0.45

```
kept, _, _ = refine(with_ab, variant_groups(variant, blocks))
```

candidates() stores seed citation links ('cites:<rid>', 'cited_by:<rid>') in w['matched']['row1'] (line 168-169), and write() records in out['filter'] that 'matched names the seeds (record ids)' (lines 218-220). Calling localfilter.refine(with_ab, ...) records which search terms matched in each row; for --term-filter runs, kept's matched field will hold search-term matches rather than seed IDs, contradicting lines 218-220, and if refine() mutates input dicts in place it would also corrupt with_ab before the multi-seed count on line 204 and before write(term_filter=False). Reading scripts/search/localfilter.py (not in this bundle) is needed to confirm whether refine() overwrites 'matched' in place or on copies.

**Fix:** Pass copies of with_ab into refine() so with_ab's citation matched dict is never mutated, and when term_filter is True either preserve citation links in a dedicated field or update out['filter']['rows'] and out['filter']['matching'] to match the actual keys stored in kept.

### Crossref leaves or_semantics=False despite query.bibliographic matching with OR semantics

`scripts/search/sources/crossref.py:20` · inconsistency · confidence 0.45

```
supports_boolean = False
```

Source.or_semantics (base.py line 194) is defined as 'True if counts are OR-matches, not precision signals', and NBER sets or_semantics = True. Crossref's docstring (lines 4-7) similarly warns that Crossref has no boolean support and its hit counts are indicative only because query.bibliographic performs token-level relevance matching (OR semantics), yet Crossref inherits or_semantics = False. Inspecting scripts/search/probe.py (not in this bundle) is needed to confirm whether probe.py uses or_semantics to label or exclude non-precision counts.

**Fix:** Set or_semantics = True on Crossref if downstream callers such as probe.py use that flag to mark OR-semantic sources.

### Geographic reach bar chart assigns platform colors by array index rather than platform identity

`dashboard/js/adoption.js:2600` · inconsistency · confidence 0.40

```
const colorByIdx = ["var(--c2)", "var(--c6)", "var(--c1)", "var(--c3)"];
```

drawGeography colors each platform's bar using colorByIdx[i] assuming data.geography is ordered [Anthropic, OpenAI, ATLAS, Microsoft]. If data.geography in dashboard/data/adoption/adoption.json is sorted by country count (ATLAS, OpenAI, Anthropic, Microsoft) or alphabetically (as in MAP_SPECS), platforms receive each other's brand colors. Inspecting adoption.json would settle the actual array order.

**Fix:** Map bar fill color by matching g.source (e.g., Anthropic -> var(--c2), OpenAI -> var(--c6), ATLAS -> var(--c1), Microsoft -> var(--c3)) instead of array index i.

### Status bar displays meta.n_papers while overview tiles and papers page use model.papers.length

`dashboard/js/landing.js:13` · inconsistency · confidence 0.40

```
<span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>
```

Both landing.js (line 13) and papers-page.js (line 17) print meta.n_papers in the release status line, while landing.js (line 26) prints model.papers.length as the study count and papers-page.js lists model.papers. If buildModel() drops excluded papers or duplicate study reports listed in exclusions.json from model.papers while meta.n_papers counts all extracted records in the release, the status bar and the page body will show conflicting paper counts. Checking dashboard/js/derive.js and scripts/dashboard/build.py would settle whether the two counts can diverge.

**Fix:** If exclusions are applied in buildModel(), either display model.papers.length consistently or label the distinction explicitly in the status line.

### Unweighted pooling of labelled exclusions with the random audit may be biased if the labelled sample is stratified

`screening/abstract/T1/compare.py:280` · methods · confidence 0.40

```
("audit and the labelled sample's exclusions, pooled", a_k + l_k, a_n + l_n)):
```

recall_table pools the screener's exclusions from batch1 (l_k, l_n) directly with the simple random exclusion audit (a_k, a_n), asserting in line 301 that batch1 exclusions are a random sample of exclusions too; initial_table and gold_table also report unweighted agreement, recall, and kappa over batch1. However, the repository contains scripts/screening/topup_sample.py ("Add a second batch of labelled records to one stratum without touching the first"), showing that the labelled sample is stratified. If stratification has unequal sampling fractions within screener exclusions (or oversamples keeps relative to excludes), unweighted pooling biases pooled elusion/recall and unweighted decision agreement/kappa do not reflect the pool. Inspecting scripts/screening/sample_labels.py, topup_sample.py, and export_t1_abstract_results.py is needed to settle what the strata are.

**Fix:** Check sample_labels.py and topup_sample.py; if sampling probabilities vary across strata within exclusions (or across keeps/excludes), apply inverse-probability weights or avoid unweighted pooling with the simple random audit.

### collect() does not filter st['outcomes'] by subgroup or horizon

`scripts/analysis/team_vs_solo.py:144` · methods · confidence 0.40

```
for o in st["outcomes"]:
```

collect() emits a point for every entry in st['outcomes'] and stores o['subgroup'] and o['horizon'] (line 178) without restricting to overall/headline entries. If arm_stats.py outputs both overall and subgroup (or multiple horizon) rows for the same outcome, collect() double-counts them as separate points in the scatter plot, the 'outcome x team-arm points' caption count (line 215), and the unweighted group linear fits (line 204). Inspecting scripts/extraction/arm_stats.py and labeling/ai_alone/stats/*.json is needed to confirm whether multiple subgroups or horizons per outcome appear in st['outcomes'].

**Fix:** Filter st['outcomes'] to overall/headline subgroup and horizon entries (or deduplicate to one entry per task x measure x team arm) before plotting and fitting trendlines.

### scaffold deduplicates arms across tasks solely by arm_id

`scripts/extraction/arm_stats.py:84` · bug · confidence 0.40

```
arms.setdefault(V(a.get("arm_id")), a)
```

scaffold() builds one flat dict of arms across all tasks in rec["tasks"] keyed only by arm_id. If a multi-task paper assigns local arm IDs per task (for example arm_1, arm_2 repeated across tasks with different arm labels or AI-alone roles), setdefault silently drops the later tasks' arm definitions from the scaffold. Inspecting scripts/extraction/schema.py and scripts/extraction/split.py would settle whether arm_id is guaranteed study-unique or task-scoped.

**Fix:** If arm_id is task-scoped, list arms per task in scaffold(rec) (or key by (task_id, arm_id)); if arm_id is meant to be globally unique, verify that colliding arm_ids across tasks have identical metadata rather than silently ignoring later entries.

### run() reads estimands.json and estimates.json directly instead of derived record.json

`scripts/extraction/claims.py:439` · inconsistency · confidence 0.40

```
em = json.loads((folder / "estimates.json").read_text(encoding="utf-8"))
```

split.py's signatures show derive_roles(em) (which promotes an estimand's sole estimate to role='main') and canon_ids(es, em, de) running during finish() and rescore() to rebuild record.json from the stored pass files. If split.py stores raw pass-a/pass-c outputs in estimands.json and estimates.json without writing back derive_roles/canon_ids, then claims.py reading estimates.json directly will miss derived 'main' roles (affecting resolve_ids at line 427 and main_unclaimed at line 501) and use uncanonicalized IDs. Inspecting split.py to see whether estimands.json and estimates.json are written before or after derive_roles() and canon_ids() would settle this.

**Fix:** If split.py saves raw pass files before derive_roles() and canon_ids(), apply derive_roles(em) (or read the canonicalized/derived estimates from record.json) in claims.py.

### Single Cache instance shared across 4 worker threads without visible locking

`scripts/extraction/ref_means.py:162` · data-safety · confidence 0.40

```
store = STORE / f"ref_means_{phash()}_{a.model}"; store.mkdir(parents=True, exist_ok=True); cache = Cache(store / "calls.jsonl")
```

main() passes one shared Cache(store / 'calls.jsonl') instance into four concurrent threads via ThreadPoolExecutor(max_workers=4) (lines 157-158), unlike relabel.py line 107 which uses one cache file per paper. If Cache in scripts/screening/fulltext_judge.py does not synchronize its in-memory dict and appends to calls.jsonl with a threading.Lock, concurrent LLM responses can interleave writes and corrupt calls.jsonl. Inspecting Cache in scripts/screening/fulltext_judge.py (not included in this bundle) will settle whether it is thread-safe.

**Fix:** Verify that fulltext_judge.Cache holds a threading.Lock around reads/writes; if not, add a lock inside Cache or use per-paper cache files as relabel.py does.

### Sample-size boundary < 200 may be off by one relative to screening cutoff > 200

`scripts/extraction/route.py:81` · inconsistency · confidence 0.40

```
if sizes and max(sizes) < 200:
```

`route.py` flags `C5_all_sizes_below_200` only when `max(sizes) < 200`, allowing a paper with sample size exactly `200` to pass unrouted. However, the repository description of `scripts/screening/n_first.py` states the gate as "more than 200 people" and `scripts/screening/common.py`'s `abstract_n_gate` excludes samples of "`cutoff` people or fewer" (`<= cutoff`). If criterion 5 excludes `n <= 200`, a paper with `n == 200` will not be routed for review. Inspecting `scripts/screening/apply_n_rule.py` and `scripts/screening/n_first.py` would settle whether the criterion boundary is `< 200` or `<= 200`.

**Fix:** Check the canonical boundary in `scripts/screening/apply_n_rule.py` and `scripts/screening/n_first.py`, and if `n == 200` is excluded, change `< 200` to `<= 200` (and update the code/docstring text accordingly).

### check_cards may drop valid verbatim passages returned as fragments, near_page, other_page, or elsewhere

`scripts/extraction/task_card.py:124` · bug · confidence 0.40

```
obj = check_passage({"quote": (p.get("text") or "").strip(), "page": p.get("page")}, pages, rpages)
            if obj["check"] in ("page", "snapped", "table_cells") and not readable(obj["quote"]):
                flags.append(f"{t['task_id']}: the text layer is unreadable on page {obj['page']} (a passage of symbols); the paper needs OCR")
```

fulltext_judge.check_quote returns 'page', 'near_page', 'other_page', 'elsewhere', 'fragments', 'not_found', or 'empty', and summarize.py and synthesize.py accept all seven verified statuses. task_card.py only accepts ('page', 'snapped', 'table_cells'). If split.py:check_passage leaves 'fragments' (a verbatim quote split by a header/footnote), 'elsewhere' (spanning a page break), or 'near_page'/'other_page' (printed vs PDF page offset) unmapped, check_cards drops genuine verbatim passages from the neutral task card and flags them as not found. Reading scripts/extraction/split.py:check_passage (not in this bundle) would settle whether those statuses can be returned.

**Fix:** If check_passage can return 'fragments', 'near_page', 'other_page', or 'elsewhere', accept checks.FOUND_ALL (or at least 'fragments' and 'near_page') in check_cards.

### _effective_options() ignores withdrawn actions and RETIRED codes in amendments

`scripts/extraction/taxonomy.py:952` · bug · confidence 0.40

```
adds = [a for a in amendments if a.get("action") == "add" and a.get("field") == v["field"]]
```

RETIRED (lines 257-268) states that retired codes such as task_label: 'mixed_work' are never offered in prompts or presets, and REVISIONS (line 274) notes that the 24 Nov mixed_work amendment was withdrawn. However, _effective_options() only reads `action == 'add'` entries from the append-only amendments.jsonl and never handles withdrawal actions or filters out RETIRED codes. If amendments.jsonl still retains the historical add entry for mixed_work for changelog(), _effective_options() will re-insert mixed_work into task_label's active options. Inspecting labeling/taxonomy/amendments.jsonl and scripts/extraction/taxonomy_update.py would settle whether the line was deleted in place.

**Fix:** Exclude codes in `RETIRED.get(src, {})` (and respect any withdraw/remove action) when applying amendments in _effective_options().

### pilot_fields hardcodes role to 'contrast' and arm_stats to False on every exhibit_cells row

`scripts/extraction/validation_imports.py:651` · inconsistency · confidence 0.40

```
"estimand_text": unit_text(es, z) if z else None, "role": "contrast"})
```

In check_file (lines 393-399), each cited cell records est.get('role') and populates arm_stats from n_ref/mean_ref/sd_ref/n_treat/mean_treat/sd_treat. In pilot_fields (lines 649-651), arm_stats is hardcoded to False and role is hardcoded to 'contrast' for every row regardless of est's fields. Checking Metalens's bundled contract v20 preset definition of exhibit_cells (not included in this bundle) would settle whether these constants are required by the v20 schema or accidentally stubbed.

**Fix:** Verify the exhibit_cells column definitions in Metalens's bundled v20 preset; if role should carry the estimate's role or arm_stats should reflect whether arm statistics are present on est, populate them from est instead of hardcoding.

### Null t1_n in fulltext_decisions.jsonl causes TypeError during threshold filtering

`scripts/screening/apply_n_rule.py:57` · bug · confidence 0.40

```
n = d.get("t1_n", -1)
```

If fulltext_decisions.jsonl contains an explicit JSON null for 't1_n', d.get('t1_n', -1) returns None rather than -1. For any included T1 record without a reviewer_n override, lines 74, 76, 85, and 86 evaluate r['n'] > 200 and r['n'] < 0, raising TypeError. Checking scripts/screening/fulltext_review.py would settle whether fulltext_decisions.jsonl can emit null for t1_n or always writes an integer.

**Fix:** Replace with n = d.get('t1_n'); n = -1 if n is None else n.

### Reads labels_reference.csv directly instead of common.load_reference(), potentially missing later-batch reference labels

`scripts/screening/label_review_page.py:42` · inconsistency · confidence 0.40

```
ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
```

The signature of scripts/screening/common.py notes that load_reference() loads labels_reference.csv as the first batch (presumably merging later batches such as T3 batch 2). Reading SCREEN / "labels_reference.csv" directly (alongside SCREEN / "labels_long.csv" and SCREEN / "adjudication.csv") means any record in --review from a later batch will render blank ('–') in its reference row. Settling whether this actually occurs requires checking common.py's load_reference() implementation and whether t3_label_review.csv includes batch-2 records.

**Fix:** Use common.load_reference() for ref, and load the corresponding batch coder/adjudication files when --review includes records beyond batch 1.

### pdf_path points to FULL/pdf instead of data/pdfs/pdf

`scripts/screening/metalens_export.py:48` · inconsistency · confidence 0.40

```
"pdf_path": str(FULL / "pdf" / f"{decision['record_id']}.pdf"),
```

to_metalens() builds pdf_path under FULL / 'pdf' (screening/fulltext/T1/pdf/<rid>.pdf per the docstring), whereas the repository map indicates scripts/screening/fetch_pdfs.py stores PDFs under data/pdfs/pdf/<record_id>.pdf. Reading scripts/screening/fulltext_screen.py and scripts/paths.py would settle whether FULL / 'pdf' is valid or broken.

**Fix:** Import the canonical PDF directory from scripts/paths.py instead of hardcoding FULL / 'pdf'.

### fulltext_scores.jsonl is not deduplicated by record_id

`scripts/screening/review_package.py:42` · bug · confidence 0.40

```
rows = [json.loads(l) for l in (T1 / "fulltext_scores.jsonl").open() if l.strip()]
```

Unlike pool.jsonl on lines 39-40 and situations_page.py on lines 67-68, review_package.py loads fulltext_scores.jsonl as a flat list rather than keying by record_id. If fulltext_scores.jsonl ever contains appended re-scores for the same record_id, that paper will appear multiple times in chosen, creating duplicate rows in checklist.csv, inflating paper counts, and assigning the same paper to multiple coders via round-robin partitioning (i % a.parts) in seed_manifest.skeleton.json. Checking how fulltext_scores.jsonl is written in fulltext_review.py/fulltext_judge.py would settle whether duplicate record_id lines can occur.

**Fix:** Deduplicate rows by record_id keeping the latest entry, e.g. by loading into a dict keyed by d['record_id'] before iterating over its values.

### zip(parse_ris(text), chunks) can silently misalign RIS records with rid tags and PDF URLs

`scripts/screening/zotero_import.py:86` · bug · confidence 0.40

```
for rec, raw in zip(parse_ris(text), chunks):
```

read_export() splits the RIS text on ER lines keeping every non-whitespace chunk, then zips those raw chunks with the list returned by parse_ris(text). If parse_ris() skips any non-whitespace chunk (such as a header block or a record missing a TY or title field), zip() silently shifts every subsequent record by one, pairing the wrong title, DOI, and abstract with another record's rid tag and PDF attachments. Inspecting parse_ris() in scripts/search/import_manual.py (not in this bundle) would settle whether it can ever return fewer items than chunks.

**Fix:** Parse each raw chunk individually (e.g., parse_ris(raw)) inside a loop over chunks, or assert len(recs) == len(chunks) before zipping.

### localfilter.py and probe.py check top-level blocks.get('frozen') instead of render.frozen_entry/frozen_window

`scripts/search/localfilter.py:128` · inconsistency · confidence 0.40

```
"blocks_frozen": blocks.get("frozen", False),
```

manual_kit.py (line 84) and institutional_search.py (line 406) determine freeze status and frozen date windows per variant via render.frozen_entry and render.frozen_window, whereas localfilter.py (line 126) and probe.py (lines 144, 182) read a top-level blocks.get('frozen', False), and probe.py (lines 92-93) ignores frozen_window altogether. If blocks.json stores freezes per tier/variant rather than as a top-level boolean, every search result JSON records blocks_frozen inaccurately and probe.py misreports freeze status and date windows. Inspecting scripts/search/blocks.json and scripts/search/render.py would settle whether a top-level 'frozen' boolean is still maintained.

**Fix:** After checking blocks.json and render.py, use frozen_entry(variant, blocks) in localfilter.py (and per-variant frozen_entry / frozen_window in probe.py) if freezing is tracked per variant rather than globally.

## Low (110)

### Unused state.demoView, unused platform/metric descriptor fields, and redundant stroke branch

`dashboard/js/adoption.js:143` · dead-code · confidence 1.00

```
demoView: "gender_bar",   // "gender_bar" | "gender_trend" | "age_bar"
```

state.demoView is never read or updated anywhere (drawDemographics always draws both charts). Similarly, PLATFORMS[i].deep and PLATFORMS[i].fmt2 (lines 6-9) and NET_METRICS[i].unit (lines 1110-1119) are never referenced, and line 2210 ('if (reg && isoToReg[d.id] === reg) return "var(--stroke)";') returns the identical value as the fallback on line 2211.

**Fix:** Remove state.demoView, the unused deep/fmt2/unit properties, and the redundant if branch on line 2210.

### Matrix row gridlines stop at W instead of the full SVG width when horizontally scrolled

`dashboard/js/charts/corpus.js:75` · bug · confidence 1.00

```
svg.append("g").selectAll("line").data(tasks).join("line").attr("class", "grid").attr("x1", left - 4).attr("x2", W).attr("y1", (t) => y(t) + rh / 2).attr("y2", (t) => y(t) + rh / 2);
```

On narrow screens where left + roles.length * cw + 10 exceeds W, line 70 widens the SVG to Math.max(W, left + roles.length * cw + 10) for horizontal scrolling, but line 75 sets x2 to W so the horizontal row separators cut off before the rightmost AI-role columns.

**Fix:** Compute const svgW = Math.max(W, left + roles.length * cw + 10); and use svgW for both svgIn on line 70 and .attr("x2", svgW) on line 75.

### Unused lineY Map populated in drawForest

`dashboard/js/charts/forest.js:36` · dead-code · confidence 1.00

```
const pos = new Map(), lineY = new Map(); let yy = top;
```

lineY is created on line 36 and populated for every line on line 43, but is never read anywhere in drawForest.

**Fix:** Remove lineY from line 36 and its lineY.set(...) call from line 43.

### Switching Rows or Outcome in percent chart omits tidyAbout(), misplacing 'How to read this figure'

`dashboard/js/charts/percent.js:89` · bug · confidence 1.00

```
row.querySelectorAll("button[data-by]").forEach((b) => b.addEventListener("click", () => { pctBy = b.dataset.by; drawPercent(root, model, opts); }));
```

drawForest and drawPanel insert <details class="about"> inside block() before drawPercent appends the legend (line 95) and countLine (line 112). main.js calls tidyAbout() after redraw() to move details.about to the bottom of each card, but the data-by and data-kind click handlers on lines 89-90 invoke drawPercent directly without calling tidyAbout(root), leaving the "How to read this figure" fold above the legend and count line after any toggle.

**Fix:** Import tidyAbout from ./shared.js and call tidyAbout(root) at the end of drawPercent.

### Unused d3 global binding and stale comment referencing removed Bradley-Terry tab

`dashboard/js/compare.js:4` · dead-code · confidence 1.00

```
const d3 = window.d3;
```

d3 is never referenced anywhere in compare.js, and the file header comment on line 3 still describes a second tab showing Bradley-Terry positions that is no longer implemented in this file (similarly, papers-page.js line 22 defines an unused `const sc = studies;`).

**Fix:** Remove the unused `const d3 = window.d3;` declaration, update the header comment to reflect only the pairwise judgment UI, and remove the unused `sc` alias in papers-page.js.

### Unused facet helper and discarded view() computation in redraw()

`dashboard/js/main.js:77` · dead-code · confidence 1.00

```
const facet = (root, v, draw) => {
```

The local facet function (lines 77-87) is never called anywhere in main.js, and redraw() computes const v = view(); on line 94 (filtering all rows and papers on every redraw) without ever using v.

**Fix:** Delete the unused facet function (along with the stale .facet-body selector on line 137) and remove const v = view(); on line 94.

### Removed citation-chip code still fetches pages.json and builds unused maps on every page load

`dashboard/js/synthesis.js:28` · dead-code · confidence 1.00

```
try { const pr = await fetch(new URL("../papers/pages.json", import.meta.url), { cache: "no-cache" }); if (pr.ok) pages = await pr.json(); } catch (e) { /* no study pages */ }
```

Line 75 stopped rendering citation chips, leaving chip() (lines 41-54), CHANGE_WORD (line 19), RID/EST/FIG_LABEL/figLabel (lines 12-18), describeEstimate/d3 (lines 8, 10), and the .cite event wiring (lines 97-99) unreachable. Lines 28-33 still issue an unused HTTP fetch for ../papers/pages.json and build ridOfTitle, studyOf, and byEst maps over all papers and rows on every load of analysis.html, and the file header (lines 4-6) still documents the removed chips and previous-text fold.

**Fix:** Delete the unused citation-chip helpers, imports, pages.json fetch, map construction, and DOM listeners, and update the header comment to describe the inline number-diff toggle.

### Unused codes Counter, unused papers_lab parameter, and unused paper count in ceiling()

`labeling/compare.py:211` · dead-code · confidence 1.00

```
codes = Counter()
```

In checks_table(), the codes Counter and its nested loop (lines 211-214) compute issue counts that are never read, and the papers_lab parameter (line 207) is unused. Additionally, the third element returned in ceiling()'s tuple (line 123) is never used by accuracy_table() and is not filtered by level.

**Fix:** Delete the unused codes Counter loop, remove the papers_lab parameter from checks_table() and its call site on line 279, and remove (or level-filter and display) the unused third element of ceiling()'s return tuple.

### Unused re import and unused chars field in L

`labeling/complexity/pairwise/full_neon/audit.py:4` · dead-code · confidence 1.00

```
import json, csv, random, re, sys
```

The re module is imported on line 4 and never used. Similarly, line 138 computes "chars": len(card_text(by[t])) inside L (calling card_text a second time per task) without ever reading L[t]["chars"].

**Fix:** Remove re from the import statement and drop the unused "chars" key from L.

### Unused dictionary 'atomic'

`labeling/headline_plan/trial_page.py:19` · dead-code · confidence 1.00

```
atomic = {a["id"]: a for a in d["atomic_claims"]}
```

The module-level dict 'atomic' is built on line 19 but never referenced anywhere in the file.

**Fix:** Delete line 19.

### Unused import FOUND_ALL as FOUND

`labeling/headline_plan/trial_plan.py:22` · dead-code · confidence 1.00

```
from scripts.extraction.checks import FOUND_ALL as FOUND                         # noqa: E402
```

FOUND is imported from scripts.extraction.checks on line 22 and never used anywhere in the file.

**Fix:** Delete line 22.

### Unused computations in summary_table, unread summary["gold_n"], and duplicate TABLES.mkdir

`screening/abstract/T1/compare.py:313` · dead-code · confidence 1.00

```
ag = [r[2] for r in cr]; ka = [r[3] for r in cr]; ncell = [r[1] for r in cr]
```

Lines 311-319 of summary_table compute n_excl_pool, cr, ag, ka, ncell, r_audit, r_pool, helper rr(), and 28 unpacked variables (ak..arup, pk..prup) that are never used. Elsewhere, summary["gold_n"] = len(rows) (line 402) is never read, and TABLES.mkdir(exist_ok=True) on line 470 duplicates line 458.

**Fix:** Remove lines 311-319 in summary_table, the unused summary["gold_n"] assignment on line 402, and the duplicate TABLES.mkdir(exist_ok=True) on line 470.

### Unused imports and unused Outcome.__init__ parameter and attributes

`scripts/analysis/team_vs_solo.py:18` · dead-code · confidence 1.00

```
from collections import defaultdict
```

defaultdict (line 18) and Path (line 19) are imported but never used anywhere in the module. In Outcome.__init__ (lines 51-52), the arms parameter passed on line 145 is never referenced, and self.rid and self.o are stored but never read.

**Fix:** Remove the unused defaultdict and Path imports, drop the arms parameter from Outcome.__init__ (and its call on line 145), and remove the unused self.rid and self.o attributes.

### No-op replace("other: ", "other: ") in lab()

`scripts/dashboard/taxonomy_page.py:39` · dead-code · confidence 1.00

```
return s.replace("other: ", "other: ").replace("_", " ")
```

s.replace("other: ", "other: ") replaces a substring with the identical string and has no effect. If the prefix was meant to be stripped or capitalized, it is silently left unchanged; otherwise the call is dead code.

**Fix:** Remove .replace("other: ", "other: ") if the lowercase prefix should be kept, or change the second argument to the intended replacement (such as "" or "Other: ").

### Unused import html

`scripts/extraction/dashboard.py:16` · dead-code · confidence 1.00

```
import html
```

The html module is imported on line 16 but never referenced anywhere in scripts/extraction/dashboard.py.

**Fix:** Remove the unused import (or use it if HTML escaping is moved server-side).

### validate() builds run_only by iterating a set, producing non-deterministic match.json order

`scripts/extraction/match_runs.py:117` · data-safety · confidence 1.00

```
for b in b_ids - used_b:
```

Iterating the set difference `b_ids - used_b` orders `run_only` by Python's randomized hash seed, so repeated runs of `match_runs.py` (even from cache) rewrite `match.json` with `run_only` in different orders, unlike `primary_only` (line 158) which preserves list order.

**Fix:** Preserve the deterministic order of `B`: iterate `for x in B:` with `b = x["estimand_id"]` and skip if `b in used_b` (tracking seen IDs to avoid duplicates).

### Personal local filesystem path and username hardcoded as METALENS_SRC default

`scripts/extraction/metalens.py:878` · privacy · confidence 1.00

```
METALENS_SRC = os.environ.get("METALENS_SRC", "/Users/einsie0004/Documents/research/42_labelling_software/stages-layout")
```

A developer's macOS username ('einsie0004') and private local directory structure are hardcoded in the repository as the default value of METALENS_SRC.

**Fix:** Default METALENS_SRC to '' (empty string) and guard bundled_preset() and metalens_spec() so they only inspect METALENS_SRC when the environment variable is explicitly set.

### --validate CLI flag is documented to run Metalens's validator but performs no validation

`scripts/extraction/metalens.py:1050` · inconsistency · confidence 1.00

```
print("validation runs as part of --import; use --import --force on a scratch copy to re-check")
```

The module docstring (line 6) documents '--validate [--ids FILE]' as checking import files with Metalens's validator, and line 1048 reads --ids for it, yet passing --validate only prints a message and exits without validating any files.

**Fix:** Either implement --validate to load existing JSON import files and run PS.validate_result(obj, spec) on them, or remove the --validate flag and update the usage docstring.

### pairs_only enters an infinite loop when cross-paper pairs are fewer than target

`scripts/extraction/pairwise.py:310` · bug · confidence 1.00

```
while len(human) < min(n_pairs, len(ids) * (len(ids) - 1) // 2):
```

The loop bound len(ids) * (len(ids) - 1) // 2 counts all unordered card pairs including same-paper pairs, while line 307 skips pairs with i.split(':')[0] == j.split(':')[0]. On any small card set where the number of distinct cross-paper pairs is below min(n_pairs, n*(n-1)//2) (e.g., 10 tasks across 2 papers of 5 tasks each has 45 total pairs but only 25 cross-paper pairs), the loop never terminates.

**Fix:** Compute the list of valid cross-paper pairs (or cap the target by the number of cross-paper pairs: sum over distinct papers p < q of count[p] * count[q]) and sample directly with rng.sample.

### Compiled CITE regex is unused

`scripts/extraction/synthesize.py:38` · dead-code · confidence 1.00

```
CITE = re.compile(r"\[([0-9a-f]{12}:\d+)(?:,\s*[0-9a-f]{12}:\d+)*\]")
```

CITE is defined at module level to match bracketed citation lists, but check() on line 102 uses an unbracketed inline regex re.findall(r"[0-9a-f]{12}:\d+", s), leaving CITE completely unused.

**Fix:** Either remove CITE or use it in check() to verify that citations appear inside square brackets as specified in PROMPT.

### Unreachable 'iwa' field branches in effective() and manuscript_rows()

`scripts/extraction/taxonomy.py:982` · dead-code · confidence 1.00

```
if v["field"] == "iwa":
```

VARIABLES contains no field named 'iwa' (O*NET IWAs are handled separately in scripts/extraction/onet.py), making this branch in effective() (which is also a no-op since w already copies v['help'] on line 980) and the matching `elif v['field'] == 'iwa':` branch in manuscript_rows() (line 1227) unreachable dead code.

**Fix:** Remove lines 982-983 in effective() and lines 1227-1228 in manuscript_rows().

### Unused import Counter

`scripts/final/build.py:23` · dead-code · confidence 1.00

```
from collections import Counter
```

Counter is imported at line 23 and never used anywhere in the module.

**Fix:** Remove `from collections import Counter`.

### Unused constant RECORDED_COLS (and unused import tier_labelled on line 46; unused SCREEN in abstract_worklist.py line 28);

`scripts/screening/adjudicate.py:54` · dead-code · confidence 1.00

```
RECORDED_COLS = ["t1_n"]
```

RECORDED_COLS is defined on line 54 of adjudicate.py and never referenced anywhere in the module (t1_n is hardcoded directly on lines 72, 81, 96, 195, and 292).

**Fix:** Remove RECORDED_COLS (or use it where t1_n is handled) and drop unused imports tier_labelled in adjudicate.py and SCREEN in abstract_worklist.py.

### Unused import tri from common

`scripts/screening/adjudicate_ui.py:47` · dead-code · confidence 1.00

```
reference_agg, row_tiers, tri, write_csv)
```

tri is imported from .common on line 47 but never referenced anywhere in adjudicate_ui.py.

**Fix:** Remove tri from the import list.

### Unused import itertools

`scripts/screening/assign_coders.py:16` · dead-code · confidence 1.00

```
import itertools
```

itertools is imported on line 16 but never used in assign_coders.py.

**Fix:** Remove the unused import.

### Unused import ABSTRACT_T3 in batch_reference.py and batch_review_page.py

`scripts/screening/batch_reference.py:38` · dead-code · confidence 1.00

```
from ..paths import ABSTRACT_T3, ARCHIVE  # noqa: E402
```

ABSTRACT_T3 is imported in scripts/screening/batch_reference.py (line 38) and identically in scripts/screening/batch_review_page.py (line 29), but is never used in either module.

**Fix:** Remove ABSTRACT_T3 from the import statement in both files.

### Unused constant MAX_SIMILAR and unused import model_readings

`scripts/screening/calibration_adjudication.py:74` · dead-code · confidence 1.00

```
MAX_SIMILAR = 25
```

MAX_SIMILAR (line 74) and the imported function model_readings (line 59) are never referenced anywhere in calibration_adjudication.py (where_text uses MAX_LISTED = 8 instead).

**Fix:** Remove MAX_SIMILAR = 25 and drop model_readings from the import on line 59.

### No-op string replacement in trial README generation

`scripts/screening/calibration_package.py:123` · dead-code · confidence 1.00

```
guide = guide.replace("**calibration test**", "**calibration test**")
```

Replaces "**calibration test**" with the exact same string, having no effect.

**Fix:** Delete line 123 (and if intended to adjust the trial README's dataset-saving instructions, replace the "Saving your work" section so trial coders are not told to place test exports in screening/fulltext/T1/metalens/exports/).

### Unused append() helper in main() and unused variable n in candidate_pairs()

`scripts/screening/identity.py:350` · dead-code · confidence 1.00

```
def append(path, rows):
```

The nested helper append() defined on lines 350-353 inside main() is never called, and n = len(entries) on line 98 of candidate_pairs() is never used.

**Fix:** Delete append() (lines 350-353) and the unused assignment n = len(entries) (line 98).

### .open display:inline-block overrides a.hidden = true, leaving a dead link when a record has no URL or DOI

`scripts/screening/label_mobile.py:92` · bug · confidence 1.00

```
.open{display:inline-block;font-size:14px;color:var(--accent);margin-bottom:14px;text-decoration:none;font-weight:500}
```

When a record has neither a DOI nor a URL (r.link is empty), line 319 removes href and sets a.hidden = true to hide 'Open the paper'. Because the author rule .open{display:inline-block} overrides the user-agent [hidden]{display:none} stylesheet rule and no author [hidden] rule is defined, 'Open the paper' remains visible in link color as a non-clickable dead link.

**Fix:** Add [hidden]{display:none !important} (or .open[hidden]{display:none}) to the stylesheet.

### Unused TIER mapping and unused csv import

`scripts/screening/label_review_page.py:28` · dead-code · confidence 1.00

```
TIER = {"t3": "T3", "t1": "T1"}
```

TIER (line 28) and import csv (line 14) are defined in label_review_page.py but never referenced anywhere in the module.

**Fix:** Remove the unused csv import and delete TIER (or replace it with a tier-to-label map used for the page title, storage key, and export filename).

### Unused compiled regex _SECTION

`scripts/screening/prompts.py:78` · dead-code · confidence 1.00

```
_SECTION = re.compile(r"^## .*$", re.M)
```

_SECTION is compiled at module level and never referenced anywhere in prompts.py.

**Fix:** Delete line 78.

### Unused module-level constant ORDER

`scripts/screening/topup_sample.py:35` · dead-code · confidence 1.00

```
ORDER = ["T1", "T3"]                      # first match wins, as in the first draw (T2 dropped)
```

ORDER is defined at line 35 and never referenced anywhere in topup_sample.py; stratum precedence comes from the --strata CLI argument parsed on line 54.

**Fix:** Delete the unused ORDER constant (or use it as the default for --strata).

### Summary print raises StopIteration when a stratum in --strata has no sampled rows

`scripts/screening/topup_sample.py:123` · bug · confidence 1.00

```
print("weights:", {s: next(r["weight"] for r in rows if r["stratum"] == s) for s in strata},
```

Line 101 guards against samp_n[s] == 0, allowing a stratum in --strata (default T1,T3) to have zero rows in labels_sample.csv (for instance on a T1-only pool). Line 123 calls next(...) without a default value, raising StopIteration and exiting with an error after writing the output files.

**Fix:** Provide a default value to next(): next((r["weight"] for r in rows if r["stratum"] == s), 0).

### Docstring reports wrong output directory for status.csv and missing_pdf.csv, with leftover unused imports

`scripts/screening/zotero_import.py:19` · inconsistency · confidence 1.00

```
Writes screening/fulltext/T1/status.csv (one row per record seen) and
```

Lines 19-21 state that the script writes screening/fulltext/T1/status.csv and screening/fulltext/T1/missing_pdf.csv, whereas lines 229, 277, and 283 actually read and write PDFS / "status.csv" and PDFS / "missing_pdf.csv" (under data/pdfs/). The stale aliases FULLTEXT_T1 as FULL (line 44) and SCREEN (line 41) are imported and never used.

**Fix:** Update the docstring to name data/pdfs/status.csv and data/pdfs/missing_pdf.csv, and remove the unused FULL and SCREEN imports.

### Unused kept_ids variable in localfilter.store

`scripts/search/localfilter.py:114` · dead-code · confidence 1.00

```
kept_ids = {id(r) for r in kept}
```

kept_ids is computed in store() and never referenced anywhere. (It also hashes Python object ids of the newly copied dicts returned by refine(), which would not match object ids in the original records list.)

**Fix:** Delete line 112 (kept_ids = {id(r) for r in kept}).

### Tautological "or True" filter in rids(rev) checks the working tree and passes non-paper files

`scripts/extraction/compare_runs.py:48` · dead-code · confidence 0.99

```
return sorted(Path(x).name for x in r.stdout.split() if (Path(T.ROOT) / x / "record.json").exists() or True) if r.stdout else []
```

The condition (Path(T.ROOT) / x / "record.json").exists() or True is always True, and even without "or True" it inspects the working tree instead of the requested git revision rev. Consequently, top-level files like design_unsettled.csv and fixes.jsonl are returned as record IDs and cause wasted git show calls before being skipped.

**Fix:** Use git ls-tree -d --name-only rev labeling/split/ (with splitlines()) and remove the dead working-tree existence check.

### data/search/README.md omits the results/ subdirectory prefix for search files

`scripts/final/build.py:389` · inconsistency · confidence 0.99

```
[(name, f"{source}: {n} records, {u} unverified", "record_id, title, abstract, doi, url, venue, date") for source, name, n, u in counts]
```

Line 375 copies each search result JSON into final/data/search/results/<name>, but the file table in final/data/search/README.md lists it as `<name>` at the root of data/search/ instead of `results/<name>`, unlike the manual exports row immediately below which includes its `manual/` prefix.

**Fix:** Use f"results/{name}" as the file path in the README table entry.

### parse_p fails to parse parenthesized or bracketed p-value inequalities such as (<0.001) or [< 0.01]

`scripts/extraction/pass_checks.py:412` · inconsistency · confidence 0.98

```
m = re.search(r"(?:^|\bp\s*)(?:<|≤|<=|below)\s*" + _CUT, s, re.I)
    if m:
        return ("lt", _cut(m.group(1)))
```

Line 396 explicitly allows optional surrounding parentheses or brackets for exact p-values (so "(0.003)" and "[0.003]" parse as ("eq", 0.003)), but the inequality check on line 393 requires either start-of-string ^ or a preceding 'p'. As a result, table cells printing p-values in parentheses or brackets as "(<0.001)", "[< 0.01]", or "(<.05)" fail to match and return None.

**Fix:** Allow optional leading '(' or '[' in the inequality pattern: r"(?:^[\[\(]?\s*|\bp\s*)(?:<|≤|<=|below)\s*" + _CUT.

### Help texts reference removed field name design_type

`scripts/extraction/taxonomy.py:499` · inconsistency · confidence 0.98

```
"study's design_type, in a reversed design the worker the AI replaces, discrepancies", ev="none"),
```

Both task_notes (line 499) and control_type's no_ai_concurrent definition (line 525: 'randomized or assigned; design_type says which') tell models and coders to refer to a field named design_type, which does not exist in VARIABLES (replaced by research_design and identification_strategy).

**Fix:** Replace design_type with research_design (or identification_strategy where appropriate) on lines 499 and 525.

### Impossible dead branch in todo() contradicts docstring, alongside dead code in main()

`scripts/screening/calibration_review.py:287` · dead-code · confidence 0.98

```
if st == "verified" and not all(lab.values()) and verdict(lab) == "include":
```

todo()'s docstring (line 273) promises to report "verified with a cell empty", but lines 287-288 are a no-op pass whose condition is impossible because verdict(lab) == "include" requires all(x == "true" for x in vals), making not all(lab.values()) always False. main() also has a redundant load_decisions() call at line 717 (overwritten at line 747) and a dead "if a.no_model: pass" block at lines 751-752.

**Fix:** Delete the dead branches and duplicate load_decisions() call, and either update todo()'s docstring or explicitly flag verified papers with missing cells where intended.

### Unused helper months() and unused imports in arxiv_search.py

`scripts/search/arxiv_search.py:90` · dead-code · confidence 0.98

```
def months(d0, d1):
```

months(d0, d1) (lines 88-95) is never called anywhere in the module, left over from an earlier month-based harvesting design; Counter (line 51) and ROOT (line 64) are also unused.

**Fix:** Delete months(), along with the unused Counter import and ROOT variable.

### Zero reference line is drawn outside the plot area when the x-axis domain is strictly positive

`dashboard/js/charts/belief.js:71` · bug · confidence 0.95

```
svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom).attr("stroke", "var(--muted)").attr("stroke-dasharray", "3 3");
```

When the user selects "the average across the studies" on a clearly positive measure and enters a narrow positive prior, lo = Math.min(P0[0], P1[0], P2[0]) - 5 can be greater than 0. Because x is unclamped and the zero line is drawn unconditionally, x(0) falls to the left of the axis (in the left margin or off-chart).

**Fix:** Only append the zero reference line when lo <= 0 && hi >= 0 (or include 0 in the x domain).

### Bar-chart findings text misstates study-level counting rule for research design and breaks if all bars fold into Other

`dashboard/js/charts/corpus.js:154` · inconsistency · confidence 0.95

```
findings(sp.card, `${sp.field === "sample_expertise" ? "By expertise in the task's domain" : sp.field === "research_design" ? "By research design" : "By who did the work"}, the most common ${sp.study ? "kinds" : "samples"} are ${andList(top)}, out of ${N} studies; a study counts under each kind its AI arms have.`,
```

For research_design (sp.study === true, level === "study"), the caption on line 145 states studies are classified by the design of their main comparison, yet line 154 unconditionally appends "a study counts under each kind its AI arms have", which only applies to the two arm-level fields. In addition, if cross-filtering leaves every category with fewer than two studies so all fold into OTHER_BAR, top (line 153) is empty and the sentence renders "the most common kinds are , out of N studies".

**Fix:** Omit the per-AI-arm clause when sp.study is true, and branch on top.length === 0 to report that all N studies fall into single-study categories grouped under Other.

### Study-mode hover tooltip mislabels mixed-direction studies as No clear effect

`dashboard/js/charts/over-time.js:76` · inconsistency · confidence 0.95

```
if (tips) tips.mark(dots, (p) => describeEstimate(p.d._items ? p.d._items[0] : p.d, (p.d._items ? p.d._items[0] : p.d).pct ? "pct" : null, tables, { extraNote: `${basis === "ran" ? "Study started" : "Paper appeared"}: ${p.w.exact ? monthText(p.w.t) : p.w.year} · ${DIR[p.dir].label}` }));
```

In byStudy mode, both the legend (line 41) and the findings text (line 91) use DIR[k].study ("No clear or mixed effect") so studies with conflicting significant estimates are not called null. Line 76 ignores byStudy and prints DIR[p.dir].label, labelling mixed-direction studies in their dot tooltip as "No clear effect".

**Fix:** Replace DIR[p.dir].label with (byStudy && DIR[p.dir].study ? DIR[p.dir].study : DIR[p.dir].label) to match the legend and summary text.

### Docstrings and stdout message disagree with the files actually read and written

`screening/abstract/T1/compare.py:21` · inconsistency · confidence 0.95

```
t1_summary.tex    the one table the manuscript carries: pool, first round, follow-up, recall
```

The module docstring states that compare.py writes llm_decisions.csv (actually tables/llm_decisions.csv, line 459), omits fulltext_counts.json from inputs (line 7), omits t1_main.tex and t1_followup_summary.tex from outputs (also omitted from the stdout message on lines 483-484), and describes t1_summary.tex as covering pool, first round, follow-up, and recall when it actually contains gold_table (screener and coders against gold standard). In addition, meets_criteria's docstring (line 166) cites fulltext_resolutions.csv even though resolutions come from labels.csv.

**Fix:** Update the module docstring, meets_criteria docstring, and stdout print on lines 483-484 to accurately list all input and output files and their contents.

### Paper task-mix summary displays '0 complex' for papers with only unscored tasks

`scripts/build_page.py:67` · bug · confidence 0.95

```
f"{pc} complex" if not ps else f"{ps} simple" if not pc else f"{pc} complex · {ps} simple"
```

Line 82 anticipates tasks with missing or non-standard labels (lab = t['label'] or '?'), but lines 66-68 build the group header mix string from only pc and ps. If a paper has one or more unscored tasks and pc == 0, ps == 0, 'not ps' is True and the header renders '1 task · 0 complex'. If a paper mixes scored and unscored tasks, the unscored tasks are silently omitted so the breakdown does not sum to len(p['tasks']).

**Fix:** Compute an unscored count pu = len(labels) - pc - ps and join only the non-zero components among complex, simple, and unscored.

### median_se uses upper-middle element instead of true median for even task counts

`scripts/dashboard/complexity_data.py:51` · methods · confidence 0.95

```
med = lambda xs: sorted(xs)[len(xs) // 2]
```

When len(xs) is even, sorted(xs)[len(xs) // 2] returns the upper-middle value rather than the average of the two middle values (and raises IndexError if xs is empty), biasing the published median_se upward.

**Fix:** Use statistics.median(xs) from the Python standard library.

### Module docstring describes sections and an image copy that the script no longer performs

`scripts/dashboard/paper_pages.py:10` · inconsistency · confidence 0.95

```
Writes dashboard/papers/<rid>.html, dashboard/papers/pages.json ({rid: "papers/<rid>.html"}, read by
```

Lines 2-11 state that the script renders tasks with their O*NET work activities, each unit's level of analysis and arms, and copies `dashboard/img/main_estimate_tree.png`. None of those sections are included by render(), and main() never copies `main_estimate_tree.png`.

**Fix:** Update the module docstring to match what render() and main() currently generate.

### Extensive unreachable methods, unused variables, unused shutil import, and wasted onet.json reads

`scripts/dashboard/paper_pages.py:128` · dead-code · confidence 0.95

```
def tasks_section(self):
```

Over 160 lines of the module are never reached by render() or main(): Page methods est_line (85-92), unit_name (94-95), tasks_section (128-143), attributes_table (268-288), chain_block (290-300), claim_card (302-310), claim_group_card (320-334), discussion_section (392-404), task_head (406-419), evidence_section (421-430), and appendix_section (432-436); helper task_pill (42-54); unused import shutil (line 15); unused local variable `meas` (line 253); unused counts `n_num`, `n_ver`, `n_ch`, `n_other` (lines 445-448); and loading onet.json from disk for every paper in main() (lines 550-551) even though `self.onet` is never rendered.

**Fix:** Delete the unreachable methods, unused helper/variables/import, and the unused onet.json read in main(), or wire the intended sections back into render() if any were omitted accidentally.

### compare() reports diff at index 0 when one page's text is a prefix of the other

`scripts/dashboard/snapshot.py:98` · bug · confidence 0.95

```
if "cards" not in x:
            i = next((k for k in range(min(len(x["text"]), len(y["text"]))) if x["text"][k] != y["text"][k]), 0)
            print(f"{n}: text differs at {i}: …{x['text'][max(0, i - 60):i + 80]!r} | …{y['text'][max(0, i - 60):i + 80]!r}"); continue
```

Unlike line 110 (which defaults to min(len(u['text']), len(v['text']))), line 99 defaults next(...) to 0. If text is appended to or truncated from the end of a non-analysis page (index, papers, methods, or study), the generator exhausts and compare() reports 'text differs at 0', displaying the identical beginning of both pages instead of the trailing change.

**Fix:** Change the fallback argument 0 to min(len(x['text']), len(y['text'])), matching line 110.

### claims_hash() ignores the --model argument and docstring cache path disagrees with code

`scripts/extraction/claims.py:299` · inconsistency · confidence 0.95

```
return hashlib.sha256(json.dumps([ABSTRACT_PROMPT, ABSTRACT_SCHEMA, MAP_PROMPT, MAP_SCHEMA, MODEL], sort_keys=True).encode()).hexdigest()[:10]
```

When invoked with --model M (different from the default MODEL), run() (line 497) and main() (line 614) call claims_hash(), which always hashes the module constant MODEL rather than M, recording an inconsistent prompt/model hash in claims.json and claims.md. In addition, the module docstring (line 30) states calls are cached under labeling/llm/claims_<hash>_<model>/ while line 444 uses STORE / f'claims_{model}', and claims_md() (line 530) labels every pool fallback as '(not found in the PDF)' even when line 188 fell back because the PDF abstract was cut short.

**Fix:** Change claims_hash(model=MODEL) to hash its model parameter and pass model/a.model from run() and main(); align the docstring cache path with claims_<model> and display a['how'] for pool fallbacks in claims_md().

### has_number checks unfiltered r.get('numbers'), disagreeing with filtered numbers list

`scripts/extraction/claims.py:459` · bug · confidence 0.95

```
sentences.append({**s, "kind": kind, "numbers": [n for n in r.get("numbers") or [] if n], "has_number": bool(r.get("numbers")),
```

If the step-1 model returns an empty string inside the numbers array (e.g. ['']), s['numbers'] is filtered to [] while s['has_number'] is set to bool(['']) == True, misclassifying the sentence under counts['with_number'] instead of counts['without_number'].

**Fix:** Compute nums = [n for n in r.get('numbers') or [] if n] first and set 'numbers': nums, 'has_number': bool(nums).

### codebook.py --check reports cumulative stage errors as preset problems

`scripts/extraction/codebook.py:232` · bug · confidence 0.95

```
print(f"preset: {len(fields)} fields checked" + ("" if not bad else f", {bad} problems"))
```

bad is incremented by T.check_stages() on line 200 before the preset check runs. When stage checks fail but the preset itself has zero errors, line 232 still prints "preset: N fields checked, <stage_bad> problems", misattributing stage problems to the preset.

**Fix:** Track preset_bad separately for lines 213-232, print preset_bad on line 232, and add preset_bad into bad.

### screen_ai_vs_arms and screen_outcome_vs_outcomes omit kind="data" despite comment and labels_checks convention

`scripts/extraction/coder_checks.py:282` · inconsistency · confidence 0.95

```
out.append(issue("screen_ai_vs_arms", "warn", "study.screen_ai_treatment", "criterion 1 true but no reference arm of yours has a no-AI control type"))
```

Line 279 comments that these two checks record evaluation data rather than fixes ("data: the coder decides, this only records a tension"), matching screen_ai_vs_reference in labels_checks (line 135, kind="data"). However, lines 282 and 285 omit kind="data", defaulting to kind="fix", so fixlist_md places them under "To look at" instead of "Recorded for the evaluation" and coder_checks.csv logs kind="fix".

**Fix:** Pass kind="data" in both issue(...) calls on lines 282 and 285.

### Console summary double-counts kind="data" warnings compared to fixlist_md

`scripts/extraction/coder_checks.py:380` · inconsistency · confidence 0.95

```
print(f"{rid} {coder} ({wf}): {n_fail} fail, {sum(i['severity'] == 'warn' for i in issues)} warn, {sum(i['kind'] == 'data' for i in issues)} data -> {FIXLIST / f'{f.stem}.md'}"
```

fixlist_md (line 346) defines warns as severity == "warn" and kind == "fix" so issues with severity == "warn" and kind == "data" (screen_ai_vs_reference, coder_unit_unmatched, unit_without_estimate) appear only in the data count. Line 380 counts all severity == "warn" issues regardless of kind, printing a higher warning count on stdout than in the generated fixlist file.

**Fix:** Count warnings on line 380 with sum(i['severity'] == 'warn' and i['kind'] == 'fix' for i in issues) to match fixlist_md.

### apply_row overwrites any result_notes value supplied in f['set']

`scripts/extraction/fixes.py:73` · bug · confidence 0.95

```
r["result_notes"] = (notes + " " if notes else "") + marker(f)
```

notes is captured at line 60 before applying f.get('set') at lines 63-65. If a fix includes 'result_notes' in 'set', line 73 overwrites it with the pre-fix notes plus marker(f), silently discarding the update.

**Fix:** Re-read notes = str(r.get('result_notes') or '') after the f.get('set') loop before appending marker(f).

### match() eagerly constructs L.client() on every chunk even when answers are cached

`scripts/extraction/match_runs.py:151` · bug · confidence 0.95

```
part = L.cached_call(cache, client or L.client(), key, SYSTEM, user, SCHEMA, model=MODEL, max_tokens=48000)
```

When `match()` is called with its default `client=None`, `client or L.client()` is evaluated before `L.cached_call()` checks the cache. This creates a new `genai.Client` on every chunk and aborts with `SystemExit("no GOOGLE_API_KEY")` even when every chunk is already in the local cache.

**Fix:** Resolve `client` lazily only on a cache miss (or check `cache.get(key)` before constructing `client = client or L.client()` once outside the loop).

### done[rid] computes split and workflow mode values that are discarded without writing imported.csv

`scripts/extraction/metalens.py:984` · dead-code · confidence 0.95

```
done[rid] = {"record_id": rid, "mode": workflow or ("pilot" if split and assisted else "split" if split else "blind" if blind else "evidence" if evidence_only else "assisted"), "prompt_hash": m.get("prompt_hash"),
```

Because line 953 ignores imported.csv when split is True and line 1000 returns before writing IMPORTED whenever scratch or split is True, the workflow, 'pilot', and 'split' branches in done[rid]['mode'] are never written anywhere. Additionally, the docstring (lines 22-24, 939) states that only out_dir skips imported.csv, not split/workflow imports.

**Fix:** Document in write_imports() that split/workflow imports do not read or write imported.csv and simplify done[rid] to the reachable modes (or track split/workflow imports in their own manifest if skip-unless-force protection is intended).

### Unused helper outcomes_of(rid)

`scripts/extraction/validation_report.py:108` · dead-code · confidence 0.95

```
def outcomes_of(rid):
```

outcomes_of(rid) is defined on lines 85-87 but never called anywhere in validation_report.py; judgment() reads outcomes via estimands_of(rid) instead.

**Fix:** Delete outcomes_of(rid).

### abstract_screening/README.md hardcodes 675 kept records while other READMEs compute the count

`scripts/final/build.py:216` · inconsistency · confidence 0.95

```
("results/kept_for_full_text.csv", "the 675 records that go on to full text", "record_id, abstract_verdict (include / full_text)"),
```

build_data() (line 361) and main() (line 410) dynamically interpolate the kept-record count from kept_t1(), whereas build_src() calls kept_t1() on line 189 and then hardcodes '675' in abstract_screening/README.md. On any living-review update to decisions.jsonl, abstract_screening/README.md will contradict final/README.md and data/pdfs/README.md produced by the same run.

**Fix:** Bind kept = kept_t1() before line 189 and interpolate f"the {len(kept):,} records that go on to full text" on line 216.

### Non-DOI, non-SSRN URLs are mislabelled 'DOI' in the HTML table and SSRN URLs without a DOI are not sorted with SSRN records

`scripts/screening/abstract_worklist.py:63` · inconsistency · confidence 0.95

```
f'<td>{"|".join(e["retrieved_by"])}</td><td>{"SSRN" if "ssrn.com" in u else "DOI"}</td>'
```

page_url(e) falls back to e.get('url') when a record has no DOI, and the summary counter on line 100 classifies pages as 'SSRN' vs 'other'. However, line 63 labels any non-SSRN URL as 'DOI' even when e has no DOI, and line 56 checks only (e.get('doi') or '').startswith('10.2139') so an SSRN record with only a URL is not prioritized alongside SSRN DOIs.

**Fix:** Use 'SSRN' if 'ssrn.com' in u else ('DOI' if e.get('doi') else 'URL') in the table cell and sort SSRN records by 0 if 'ssrn.com' in page_url(e) else 1.

### Agreed t1_n values are not validated before write_reference, causing an unhandled ValueError on bad input

`scripts/screening/adjudicate.py:324` · inconsistency · confidence 0.95

```
if (c in ALL_CRITERIA and v.strip().lower() not in
```

validate() checks parse_n on t1_n for input sheets and reports clean errors, but main() only validates agreed values when c in ALL_CRITERIA. If a reviewer enters a non-integer string in the agreed column of labels_disagreements.csv for t1_n, validation passes and write_reference crashes with an unhandled ValueError inside norm_cell -> parse_n before writing labels_reference.csv or human_agreement.md.

**Fix:** Also validate agreed entries where c == 't1_n' using parse_n (catching ValueError and appending to bad) before calling write_reference.

### --test N caps output at 10 papers and drops edge-case groups when N < 10

`scripts/screening/calibration_package.py:107` · bug · confidence 0.95

```
pick = pick[:n]
```

The five groups in test_package have fixed quotas summing to 10 (4 clear includes, 3 clear excludes, 1 middling, 1 non-converged, 1 quote-not-found), followed by pick = pick[:n]. Calling --test N with N > 10 silently returns at most 10 papers, and calling it with N < 10 (e.g. --test 5) takes only the first groups (4 clear includes and 1 clear exclude) and drops all three edge-case groups, contradicting the docstring.

**Fix:** Allocate at least one paper from each edge-case group before filling clear includes/excludes when n >= len(groups), and draw additional papers from res when n > 10.

### tex() strips text between '<' and '>' inequalities in titles and abstracts

`scripts/screening/export_bibtex.py:36` · bug · confidence 0.95

```
s = re.sub(r"<[^>]+>", " ", s or "")                 # stray markup from the indexes
```

The pattern <[^>]+> matches from any '<' to the next '>' across arbitrary text. In abstracts containing inequalities such as 'p < 0.05 ... N > 200', everything between '<' and '>' is silently deleted from the exported BibTeX entry.

**Fix:** Restrict the markup regex to actual HTML/XML tags, e.g. r"</?[a-zA-Z][a-zA-Z0-9:-]*(?:\s[^>]*)?>".

### abstracts.csv row order is non-deterministic because excl is a set

`scripts/screening/export_t1_abstract_results.py:82` · data-safety · confidence 0.95

```
ids += [rid for rid in list(excl) + list(decoys) if rid not in ids]
```

excl is built as a set (line 76), so list(excl) iterates in hash-randomized order across Python invocations, causing non-deterministic row ordering in screening/abstract/T1/abstracts.csv. Also, if any record not in pool or labelled appeared in both excl and decoys, checking 'rid not in ids' inside the comprehension would append it twice.

**Fix:** Sort excl and decoys (e.g. sorted(excl) + sorted(decoys)) and track seen IDs in a set while appending unique IDs.

### Borderline CSV path disagrees with docstring and is overwritten during dry-run reports

`scripts/screening/identity.py:57` · inconsistency · confidence 0.95

```
BORDERLINE = ABSTRACTS / "identity_borderline.csv"
```

Line 24 of the docstring says borderline pairs are written to screening/abstract/identity_borderline.csv, but line 57 sets BORDERLINE to data/abstracts/identity_borderline.csv (and decide()'s docstring on line 133 says verdict "review" instead of "borderline"). In addition, main() writes to this global BORDERLINE path even without --apply and even when --pool specifies a different file.

**Fix:** Align the docstring with the actual BORDERLINE path (and "borderline" verdict), and derive the borderline output path from pool_path or avoid clobbering the main file when --pool points elsewhere.

### Untoggling a criterion leaves a stale labelled_at timestamp on an incomplete record

`scripts/screening/label_mobile.py:221` · bug · confidence 0.95

```
if (complete(l) && !l.labelled_at) l.labelled_at = l.last_changed;
```

Criterion buttons toggle off when tapped again (line 288: cur === v ? "" : v). If a coder taps False on a criterion (completing the record and populating labelled_at) and then taps it again to clear it, complete(l) becomes false but labelled_at stays set to the earlier timestamp, so the exported JSON and cloud document still report a labelled_at value for an incomplete/unlabelled record.

**Fix:** Set l.labelled_at = complete(l) ? (l.labelled_at || l.last_changed) : null; so incomplete records do not retain a stale labelled_at timestamp.

### Digit shortcut can move focusIdx beyond the current record's shown criteria

`scripts/screening/label_ui.py:126` · bug · confidence 0.95

```
else{const p=DATA.keys.indexOf(k);if(p>=0){focusIdx=p;render()}}});
```

DATA.keys is sliced to len(ALL_CRITERIA) (line 161) rather than the number of criteria shown for the current record. Pressing a digit key past the shown criteria (e.g. '5' on a 4-criterion T1-only record) sets focusIdx >= shown.length, removing the focus highlight and causing subsequent t/f/u presses to silently no-op in setFocused().

**Fix:** Check `if(p>=0&&p<crits(RECS[idx]).length){focusIdx=p;render()}`.

### A Zotero row without a PDF clobbers status metadata for an already-found PDF

`scripts/screening/zotero_import.py:245` · bug · confidence 0.95

```
status[rid].update(pdf_found=0, zotero_key=row.get("Key", ""), match=how,
```

When a Zotero export contains both a BibTeX-imported item (no PDF) and a Connector-saved item (with PDF) for the same record_id, or when a record already has a PDF from a previous run, a later row with no attachments resets status[rid]["pdf_found"] to 0. The subsequent disk scan (lines 264-273) restores pdf_found=1 but overwrites zotero_key to empty string and match to 'hand' (and re-extracts if --force is set).

**Fix:** Skip setting pdf_found=0 at lines 244-246 when status.get(rid, {}).get("pdf_found") is already 1 or (PDF / f"{rid}.pdf").exists().

### OpenAlex.harvest() calls _throttle() after fetch() instead of before, skipping throttling on initial and <=200-hit calls

`scripts/search/sources/openalex.py:83` · inconsistency · confidence 0.95

```
self._throttle()
```

Unlike every other adapter (arxiv.py, crossref.py, nber.py, semanticscholar.py), OpenAlex.harvest() places self._throttle() at the end of the loop instead of before fetch() (line 58). Calling harvest() immediately after count() or in a loop over multiple queries sends unthrottled bursts—especially when limit <= 200, where line 81 returns before line 83 is ever reached—contradicting the comment on line 38 ('bursts trip a 429 even inside the polite pool').

**Fix:** Move self._throttle() to the top of the 'while cursor:' loop, right before fetch(...).

### _blank omits 'proposed' key on open fields that have their own quote

`scripts/extraction/split.py:798` · inconsistency · confidence 0.92

```
return {v["field"]: ({"value": None, "quote": "", "page": 0} if S.wrapped(v) and v["ev"] == "value" and not v["qg"] else
```

Unlike cell() (lines 754-759) and the design prompt (lines 674-676), which include 'proposed': None on every open wrapped field whether or not it has its own quote, _blank() uses a mutually exclusive if/else. When assemble falls back to _blank('study'), _blank('task'), or _blank('arm') (lines 862, 865, 881), open own-quoted fields lack the 'proposed' key.

**Fix:** Build blank records via cell(): return {v['field']: cell(level, v['field'], None) for v in S.model_fields(level)}.

### q_failed counts only 'not_found', omitting 'empty' and other unverified quote statuses

`scripts/screening/fulltext_adversarial_trial.py:144` · inconsistency · confidence 0.92

```
row[f"{c[3:]}_q_failed"] = sum(q["check"] == "not_found" for q in qs)
```

Line 82 admits a quote into the judge evidence pool when rec['check'] in FOUND, whereas line 144 counts failed quotes as q['check'] == 'not_found'. Empty quotes ('empty') or any other status outside FOUND returned by check_quote() are excluded from the evidence pool but omitted from *_q_failed.

**Fix:** Change the condition to sum(q['check'] not in FOUND for q in qs) so it is the exact complement of verified quotes.

### Hardcoded x-axis month indices and labels on dynamically scaled monthly time series

`dashboard/js/adoption.js:724` · bug · confidence 0.90

```
for (const [idx, lbl] of [[0, "Jul 2024"], [6, "Jan 2025"], [12, "Jul 2025"], [18, "Jan 2026"], [26, "Sep 2026"]]) {
```

In drawTimeTrends ('oai_ade' line 724, 'oai_topics' line 796) and drawDemographics (line 890), the x-scale domain is built dynamically from months.length - 1, but tick indices and date labels are hardcoded to 0..26 (Jul 2024-Sep 2026). In a living review where trends.json or demographics.json gains new months or shifts start date, the axis labels will misalign or omit new endpoints (or overflow if fewer than 27 months).

**Fix:** Generate tick indices and labels directly from the months array (e.g., every 6th entry plus months.length - 1, formatted from months[idx]).

### Bootstrap rank percentiles truncate upper bound downward with int()

`labeling/complexity/pairwise/full_neon/audit.py:128` · bug · confidence 0.90

```
boot = {t: {"lo": int(np.percentile(v, 5)), "hi": int(np.percentile(v, 95)), "sd": round(float(np.std(v)), 1)} for t, v in ranks.items()}
```

Converting positive floats with int() takes the floor, so fractional 95th-percentile ranks are shifted downward (for example, 24.95 becomes 24), systematically understating rank_hi and median_90_width in cx_overview.json. np.std(v) also defaults to ddof=0 instead of sample SD ddof=1 over NB=60 resamples.

**Fix:** Use round() (or math.floor for lo and math.ceil for hi to preserve at least 90% coverage) and pass ddof=1 to np.std(v).

### bottom50_sd hardcodes rank > 104 instead of using len(ids_) - 50

`labeling/complexity/pairwise/full_neon/audit.py:130` · bug · confidence 0.90

```
"top38_sd": round(float(np.median([boot[t]["sd"] for t in ids_ if int(rank[t]["rank"]) <= 38])), 1), "bottom50_sd": round(float(np.median([boot[t]["sd"] for t in ids_ if int(rank[t]["rank"]) > 104])), 1)}
```

rank > 104 only selects the bottom 50 tasks when the corpus has exactly 154 tasks. If ids.txt or skip.txt changes the task count, bottom50_sd averages the wrong subset (or yields NaN from np.median([]) if len(ids_) <= 104).

**Fix:** Replace 104 with len(ids_) - 50 (and parameterize the top slice against the complex count or len(ids_) if intended as a dynamic quantile).

### Non-integer sample size and dimension score strings are interpolated into HTML unescaped

`scripts/build_page.py:76` · bug · confidence 0.90

```
f'<span>n&nbsp;=&nbsp;{n}</span>'
```

Line 63 explicitly allows non-integer strings for p['n'], and line 76 interpolates n directly into HTML without html.escape (E). A sample-size string containing '<', '>', or '&' (such as '>500' or '453 & 200') produces broken HTML markup. Similarly, line 30 interpolates s into the title attribute without E().

**Fix:** Escape n with E(str(n)) on line 76 and escape s with E(str(s)) on line 30.

### GRIM check requires n is not None even though it uses n_obs or n

`scripts/extraction/checks.py:468` · bug · confidence 0.90

```
if m_t is not None and n is not None and value_of(r.get("measure_kind")) in COUNT_KINDS:
```

On both lines 444-446 and 452-454, grim_ok is called with n_obs or n, yet the guard requires n is not None. When a count-outcome row reports n_obs without n, the GRIM check is silently skipped.

**Fix:** Change the guard to (n_obs or n) is not None (and deduplicate the two identical GRIM blocks by running the check before the vs is None branch).

### Unused AGGREGATE regex constant

`scripts/extraction/headlines.py:42` · dead-code · confidence 0.90

```
AGGREGATE = re.compile(r"\b(composite|overall|aggregate|aggregated|combined|average|mean|total|summary|global|sum)\b", re.I)   # the words that make a measure an aggregate of others
```

`AGGREGATE` is defined immediately below the narrower `COMPOSITE` regex (line 40) and is never referenced anywhere in `headlines.py`; it appears to be an unused draft left behind when `COMPOSITE` replaced it.

**Fix:** Delete the unused `AGGREGATE` definition.

### significance_issues regex truncates four-star significance (****) to three stars (***) 

`scripts/extraction/pass_checks.py:466` · bug · confidence 0.90

```
tail = re.search(r"(\*{1,3})\s*$", str(e.get("cell_as_printed") or e.get("effect_reported") or ""))
```

Because the pattern lacks a negative lookbehind for '*', a four-star cell such as '0.50****' (common for p < 0.0001) matches its final three asterisks and is parsed as ('stars', 3). When the table notes specify a 4-star convention ({..., 3: 0.001, 4: 0.0001}), line 467 then falsely warns stars_se_inconsistent because the implied p-value falls below the 4-star threshold.

**Fix:** Match up to four stars with r"(\*+)\s*$" (or r"(?<!\*)(\*{1,4})\s*$") so four-star cells are counted as 4 rather than truncated to 3.

### several_main_for_one_contrast does not normalize subgroup and only scores the first duplicate estimate

`scripts/extraction/pass_checks.py:661` · inconsistency · confidence 0.90

```
mains[(x.get("task_id"), x.get("arm_id"), x.get("vs_arm_id"), x.get("outcome_id"), x.get("subgroup") or "", x.get("horizon") or "")].append(e)
```

First, subgroup is keyed verbatim rather than normalized with FULL_SAMPLE as line 652 does, so two main estimates for the same contrast where one estimand has subgroup=None and the other has subgroup='full sample' (or differing in case/whitespace) are placed in different buckets and missed. Second, line 656 attaches the warning only to estimates[{ests[0].get('estimate_id')}], so triage() (lines 698–702) only adds the warning and score to ests[0], leaving ests[1:] unscored even though one of the later entries is often the spurious extra main estimate.

**Fix:** Normalize subgroup (map FULL_SAMPLE matches to '' and lowercase/strip others, and strip/lowercase horizon) in the mains key, and emit the warning for each estimate in ests (or handle multi-estimate paths in triage).

### Pass c prompt contradicts itself on whether two exhibits of the same quantity are one estimate or two

`scripts/extraction/split.py:502` · inconsistency · confidence 0.90

```
or a different exhibit reporting the same quantity are each an estimate. Estimates of the
```

Lines 490-491 tell the model that 'a different exhibit reporting the same quantity' is a separate estimate, directly contradicting lines 505-507 ('Two estimates of one estimand differ in their specification, never only in where they are reported'). When a paper displays the same specification in both a table and a figure, the prompt gives conflicting instructions and encourages duplicate estimates.

**Fix:** Remove 'or a different exhibit reporting the same quantity' from line 491 and clarify that when a figure and table report the identical specification, they form one estimate sourced from the table.

### majority() hardcodes count 1 for TEXT_FIELDS and drops votes when distinct values share str(k)

`scripts/extraction/stability.py:392` · bug · confidence 0.90

```
return {"status": "agree" if same else "wording", "adopted": prim_raw, "from": "primary", "votes": {str(v): 1 for v in vals}, "of": len(vals)}
```

For TEXT_FIELDS (ai_model), `{str(v): 1 for v in vals}` sets every distinct wording's vote count to 1 instead of counting occurrences, understating agreement in alt[f] when multiple runs share a wording. Similarly, on lines 397-401, `{str(k): v for k, v in c.items()}` overwrites counts if two runs emit the same value with different Python types (e.g., 2024 vs "2024" for period_start_year or sample_size), causing the vote totals in d["votes"] to sum to less than d["of"].

**Fix:** Use `dict(Counter(str(v) for v in vals))` for TEXT_FIELDS, and aggregate or normalize keys before stringifying so identical string representations accumulate rather than overwrite.

### mock_fill pairs rows from sheets A and B positionally instead of by record_id

`scripts/screening/adjudicate.py:118` · bug · confidence 0.90

```
for ra, rb in zip(rows_a, rows_b):
```

Unlike main() (lines 275-276), which aligns sheets A and B by record_id, mock_fill zips rows_a and rows_b positionally and uses row_tiers(ra) for both. If the two coder sheets have different row orders (such as per-coder shuffled blind sheets), mock_fill pairs unrelated records and fills rb using ra's tiers.

**Fix:** Index rows_b by record_id (e.g. by_id = {r['record_id']: r for r in rows_b}) and look up rb = by_id[ra['record_id']] inside the loop.

### Merging situation tags by tuple(other) alone can misreport the denominator n_all

`scripts/screening/calibration_adjudication.py:177` · bug · confidence 0.90

```
out.setdefault(key, [[], len(other), len(own)])[0].append(t)
```

In inconsistent(), two situation tags t1 and t2 on the same paper and criterion that happen to have the exact same set of oppositely-labelled papers (other) are grouped under key = tuple(other), preserving len(own) from the first tag. If the coder labelled different numbers of same-direction papers in t1 and t2 (e.g., 5 opposite out of 6 total for t1, and 5 opposite out of 7 total for t2—both under MAX_MINORITY = 1/3), the adjudication text reports '5 of their 6 papers in this situation (t1, t2)', which is inaccurate for t2.

**Fix:** Include len(own) in the deduplication key—key = (tuple(other), len(own))—and unpack (other, _) in the return comprehension on line 179.

### Seed manifest containing plaintext password is written before restricting file permissions to 0600

`scripts/screening/calibration_adjudication.py:305` · privacy · confidence 0.90

```
MANIFEST_OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
```

write_manifest() writes coder1's plaintext Metalens password to MANIFEST_OUT using Path.write_text() (which creates the file with the process's default umask, typically world-readable 0644) and only restricts permissions with os.chmod(MANIFEST_OUT, 0o600) on the next line, leaving a brief window where the password file is readable by other local users.

**Fix:** Open MANIFEST_OUT atomically with mode 0o600 via os.open(MANIFEST_OUT, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600) (and os.fchmod(fd, 0o600) in case the file already existed) before writing the JSON.

### TuningStage.extra_for_agent() reads stale quote_checks.csv not updated by screen_and_decide()

`scripts/screening/fulltext_screen.py:334` · bug · confidence 0.90

```
return quote_report(ids)
```

TuningStage.screen_and_decide() (lines 324-329) runs screen() and returns decisions_from_store(store.dir) without calling check_quotes() or updating FULL / "quote_checks.csv". extra_for_agent() then calls fulltext_review.quote_report(ids), which reads FULL / "quote_checks.csv" from disk, returning either an empty dict or stale quote-check diagnostics from a prior prompt run. (Note also that tune_prompt.py is absent from the repository map, so TuningStage and quote_report may be unused dead code.)

**Fix:** Compute check_quotes(decisions) during screen_and_decide() and pass the fresh checks into quote_report(), or remove TuningStage and quote_report() if the tuning loop has been retired.

### page() crashes with FileNotFoundError in page_norm() when an --ids paper has no text file

`scripts/screening/gold_v2.py:261` · bug · confidence 0.90

```
f = cached_facts(rid, a.model) or {}; pages = page_norm(rid)
```

facts() checks if TXT_DIR / f"{rid}.txt" exists (line 111) and page() handles missing cached facts (line 264), but line 261 unconditionally calls page_norm(rid), which opens TXT_DIR / f"{rid}.txt" without checking existence and raises FileNotFoundError for any --ids paper lacking a text dump.

**Fix:** Check p.exists() inside page_norm(rid) and return {} when the text file is missing (or skip calling page_norm when f is empty).

### fold() omits canon's own doi and venue when canon lacks the plural list fields

`scripts/screening/identity.py:185` · bug · confidence 0.90

```
canon["dois"] = sorted(set(canon.get("dois") or []) | set(other.get("dois") or []) | ({other["doi"].lower()} if other.get("doi") else set()))
```

Although fold() documents support for the flat per-tier schema (lines 181-182), if canon has a singular doi without a dois list, line 185 builds canon["dois"] from other["doi"] only and omits canon["doi"]. Line 192 has the same omission for canon["venue"] when canon["venues"] is absent.

**Fix:** Include ({canon["doi"].lower()} if canon.get("doi") else set()) in canon["dois"] (lowercasing existing dois) and ({canon["venue"]} if canon.get("venue") else set()) in canon["venues"].

### Missing --ids file silently falls back to exporting all decisions

`scripts/screening/metalens_export.py:62` · bug · confidence 0.90

```
want = [r["record_id"] for r in read_csv(a.ids)] if Path(a.ids).exists() else list(decisions)
```

If a user passes --ids with a misspelled or nonexistent path, Path(a.ids).exists() is False and main() silently exports every paper in fulltext_decisions.jsonl with no error or warning.

**Fix:** Only fall back to list(decisions) when --ids is not explicitly provided, and exit with an error if a supplied --ids file does not exist.

### Unsynchronized concurrent updates to shared usage dict across worker threads

`scripts/screening/n_unit.py:92` · bug · confidence 0.90

```
usage[k] += u.get(k) or 0
```

one(r) runs across up to a.workers threads in ThreadPoolExecutor and increments the shared usage dict with non-atomic += without synchronization, which can drop token counts under thread interleaving and misreport total API cost.

**Fix:** Return the per-call usage dict from one(r) and accumulate usage on the main thread inside the as_completed() loop, or protect the update with a threading.Lock.

### Generated HTML embeds absolute local filesystem paths in PDF links

`scripts/screening/situations_page.py:95` · privacy · confidence 0.90

```
rows.append(f"<tr class='{E(g.get('verdict', ''))}'><td><a href='file://{E(str(pdf))}'>{E(rid)}</a><br>{E(g.get('title', adj[rid]['title'])[:90])}<br><span class='mut'>gold: {E(g.get('verdict', '?'))}; cell {E(g.get(c) or '—')} ({E(g.get(c + '_source') or '—')}); n {E(g.get('t1_n') or '?')}</span></td>"
```

Embedding file://{str(pdf)} writes the generating user's absolute machine path (including home directory / username) into every row of screening/fulltext/T1/situations.html, exposing local path details if the file is shared or committed and breaking PDF links on any other team member's computer.

**Fix:** Link to each PDF using a relative path from screening/fulltext/T1/situations.html: ../../../data/pdfs/pdf/{E(rid)}.pdf.

### Missing <meta charset='utf-8'> causes UTF-8 mojibake when pages are opened from disk

`scripts/screening/label_mobile.py:40` · bug · confidence 0.88

```
TEMPLATE = r"""<title>__TITLE__</title>
```

The docstring states that generated pages work when opened directly from disk, and the template and embedded JSON contain UTF-8 characters (the minus sign in N_FIELD, ellipsis in JS status text, and non-ASCII characters in titles and abstracts). Without <meta charset="utf-8">, browsers that default local file:// pages to Windows-1252/Latin-1 (such as Safari) decode those characters as mojibake both on screen and in JSON exported via exportText().

**Fix:** Add <meta charset="utf-8"> at the top of TEMPLATE right next to <title>__TITLE__</title>.

### complex_by_rank_block outputs counts rather than shares on unequal final block

`labeling/complexity/pairwise/full_neon/audit.py:179` · inconsistency · confidence 0.85

```
A["binary"]["complex_by_rank_block"] = [{"from": i + 1, "to": min(i + 20, len(order)), "complex": sum(1 for t in order[i:i + 20] if B[t]["complex"] == "yes")} for i in range(0, len(order), 20)]
```

Line 174 states this computes the "share complex per block of 20 ranks", but line 176 records raw counts. Because the last block has fewer than 20 tasks whenever len(order) is not a multiple of 20, its raw count is not directly comparable to the other blocks.

**Fix:** Include block size n and share (round(complex / n, 3)) in each block dictionary, or update the comment to specify counts.

### Discussion claim cards omit subgroup_or_horizon qualifier

`labeling/headline_plan/trial_page.py:173` · inconsistency · confidence 0.85

```
f"<div><b>{E(a['id'])}</b> {E(a['statement'])} <span class='mut'>→ {E(u['id'] + ' · ' + FT.get(u['category'], u['category']) + ' · task ' + u['task']) if u else 'no unit'} · {E(a['direction'])}</span> "
```

claims_section() (line 142) displays a['subgroup_or_horizon'] when present on an atomic claim, but discussion_claims_section() omits it. For any discussion claim restricted to a subgroup or time horizon, the reader is not shown that scope qualifier in Section 5.

**Fix:** Append "{(' · ' + E(a['subgroup_or_horizon'])) if a.get('subgroup_or_horizon') else ''}" after E(a['direction']) on line 172, matching line 142.

### spread_issues scrapes parenthesised numbers from rows[ri + 1] even when it is a different variable row

`scripts/extraction/pass_checks.py:534` · bug · confidence 0.85

```
cells = " ".join(str(c) for c in rows[ri][1:]) + (" " + " ".join(str(c) for c in rows[ri + 1][1:]) if ri + 1 < len(rows) else "")
```

In descriptive tables whose note says 'standard deviations in parentheses', SDs are printed inline on rows[ri] and rows[ri + 1] is the next variable or summary row. Unconditionally concatenating rows[ri + 1][1:] causes a false fail (se_from_sd_parentheses or sd_from_se_parentheses) whenever the estimate's SE or SD coincides numerically with a parenthesised number in the adjacent variable's row.

**Fix:** Only append rows[ri + 1][1:] when rows[ri + 1] is a sibling spread sub-row (empty first cell or an '(se)'/'(sd)' label) rather than a new named row.

### derive_findings and derive_contrast leave stale *_proposed values after overwriting coded fields

`scripts/extraction/split.py:389` · bug · confidence 0.85

```
o["measure_kind"] = None
```

When derive_findings clears measure_kind on a non-performance outcome or overwrites finding_type (line 382), or when derive_contrast overwrites contrast_type (line 400), the paired *_proposed field (measure_kind_proposed, finding_type_proposed, contrast_type_proposed) is not cleared. If the model had used "other" with a proposed term, the record is left with a non-null *_proposed value alongside a non-"other" (or null) code, violating the schema/prompt rule that _proposed is null unless the code is "other".

**Fix:** Set o["measure_kind_proposed"] = None whenever o["measure_kind"] is set to None, and clear finding_type_proposed / contrast_type_proposed to None whenever the derived code is not "other".

### routed_file truncation can drop high-severity flags in later units while keeping warnings in earlier units

`scripts/extraction/validation_imports.py:490` · bug · confidence 0.85

```
flags = flags[:ROUTED_CAP]
```

collect_flags sorts by (paper vs unit, alphabetical group string, severity order) on line 477. When a paper has more than ROUTED_CAP (60) flags, slicing flags[:ROUTED_CAP] drops coder_flag and check_fail items in alphabetically later task/arm groups while keeping lower-priority check_warn items from earlier groups.

**Fix:** When len(flags) > ROUTED_CAP, select the top ROUTED_CAP flags by severity priority first (criterion, coder_flag, check_fail, unstable, check_warn) and then sort the kept flags by group for display.

### write('check', out_dir=...) unconditionally mutates the global CHECK_LOG

`scripts/extraction/validation_imports.py:705` · data-safety · confidence 0.85

```
log_check(logs)
```

When write('check', ids=..., out_dir=custom_dir) is called to generate a trial or alternate export in another directory, it still updates the global CHECK_LOG file (labeling/extraction/metalens/check_exhibits.csv), potentially overwriting production log records.

**Fix:** Only call log_check(logs) when out_dir is None (the default production import folder), or write the log inside out_dir when a custom out_dir is supplied.

### Unused extractor variable and call() helper left over from unblinded preset

`scripts/screening/fulltext_metalens.py:149` · dead-code · confidence 0.85

```
p, x = r["judge"][c], r["extractor"][c]
```

After switching fulltext_metalens.py to blind coding, x (the extractor's per-criterion output) is unpacked on line 149 and never used, and the helper function call(p) on lines 116-117 is no longer called anywhere in the file (verify whether any other script imports call from fulltext_metalens before removing it).

**Fix:** Simplify line 149 to `p = r["judge"][c]` and delete `call(p)` on lines 116-117 if no external caller imports it.

### load_dotenv is not called for the Anthropic backend

`scripts/screening/llm_screen.py:573` · inconsistency · confidence 0.85

```
client = anthropic.Anthropic(max_retries=5)
```

load_dotenv() (line 70) is called in gemini_client() (line 116) to load API keys from .env, but is never called before instantiating anthropic.Anthropic() at line 573. Runs using Anthropic models fail to pick up ANTHROPIC_API_KEY when it is stored in .env.

**Fix:** Call load_dotenv() before creating anthropic.Anthropic(max_retries=5) (or once at the start of screen()).

### Unused SCHOLAR and BROOKINGS query tables left after those sources were dropped

`scripts/search/manual_kit.py:35` · dead-code · confidence 0.85

```
SCHOLAR = {
```

SCHOLAR (lines 35-57) and BROOKINGS (lines 58-63) are never referenced anywhere in manual_kit.py after Google Scholar and the Brookings website were dropped on 2026-10-06 (lines 29-30, 141-144). Checking scripts/search/import_manual.py and scripts/search/paper_tables.py would confirm no other module imports them.

**Fix:** Delete the unused SCHOLAR and BROOKINGS dictionaries once confirmed not imported elsewhere.

### Generated UTF-8 HTML document omits charset declaration

`labeling/headline_plan/trial_page.py:184` · bug · confidence 0.80

```
page = f"""<title>Headline Estimate Trial</title>
```

The HTML file is written as UTF-8 on line 241 and contains non-ASCII UTF-8 characters throughout (middle dots, em dashes, curly quotes, check/cross marks, arrows, multiplication sign), but omits <!doctype html> and <meta charset="utf-8">. When opened locally via file:// or served without a UTF-8 Content-Type header, browsers default to Windows-1252 and render those symbols as mojibake.

**Fix:** Prepend '<!doctype html><meta charset="utf-8">' before '<title>Headline Estimate Trial</title>' on line 183.

### Data period formatting in facts() does not guard against literal 'None' strings or end-year-only values

`scripts/dashboard/paper_pages.py:125` · inconsistency · confidence 0.75

```
rows.append(("Data period", f"{ys[0]}" + (f"–{ys[1]}" if ys[1] and ys[1] != ys[0] else "")))
```

Elsewhere in the file (lab() on line 58, called in facts() on line 120, and lines 255 and 388), missing record fields are explicitly guarded against the literal string `"None"`. In facts(), `ys` checks only truthiness (`if ys[0]:` and `if ys[1]`), so a record with `period_end_year = "None"` renders `"2024–None"` and `period_start_year = "None"` renders `"None"`. Additionally, if only `period_end_year` is populated, the data period row is dropped.

**Fix:** Normalize each year with `None if y in (None, "", "None") else y` before formatting, and handle the case where only `ys[1]` is present.

### Summary JSON records extraction prompt_hash instead of summary prompt hash

`scripts/extraction/summarize.py:146` · inconsistency · confidence 0.75

```
out = {"record_id": rid, "status": "done", "model": model, "prompt_hash": S.prompt_hash(),
           "summarized_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "summary": ans.get("summary") or "",
```

summary_store() (lines 90-93) hashes [S.SUMMARY_PROMPT, S.SUMMARY_SCHEMA, model] separately because the extraction prompt may change while the summary call need not (line 104). However, line 146 writes S.prompt_hash() (the extraction prompt hash) as prompt_hash in labeling/summaries/<rid>.json, so the recorded provenance hash neither tracks SUMMARY_PROMPT changes nor stays invariant when cached summaries are reused across extraction prompt edits.

**Fix:** Extract the summary hash from summary_store() and store it in prompt_hash (recording extraction_prompt_hash separately if needed).

### Expandable skill-comparisons table may mislabel non-comparable unit pairs as No clear diff

`dashboard/js/charts/who-benefits.js:130` · bug · confidence 0.45

```
+ unified.map((u) => `<tr><td>${esc(u.study)}</td><td>${esc(u.measure)}</td><td>${u.source}</td><td>${esc(u.note)}</td><td class="n">${esc(u.detail)}</td><td>${u.flipped ? "×−1 (High−Low)" : "as reported"}</td><td>${u.dir === "equalizing" ? "Equalizing (novices +)" : u.dir === "experts" ? "Experts +" : "No clear diff"}</td></tr>`).join("") + "</tbody></table></div>";
```

The headline summary (line 55) and listed table (lines 61 and 122) distinguish four verdicts including "unclear" (two groups reported in different units that cannot be compared). In the expandable table of all unified comparisons on line 130, the ternary only checks for "equalizing" and "experts", mapping every other value to "No clear diff". If calc/who-benefits.js assigns u.dir = "unclear" on unified rows with incompatible units, those rows are mislabelled as "No clear diff"; inspecting dashboard/js/calc/who-benefits.js for the possible values of u.dir on unified items would settle whether "unclear" occurs there.

**Fix:** Handle u.dir === "unclear" explicitly (for example, "Not comparable (units differ)" or reuse verdictText(u.dir)) instead of falling through to "No clear diff".

### Hardcoded corpus totals in Read details can diverge from dynamic release counts

`dashboard/methods.html:144` · inconsistency · confidence 0.45

```
Over the 116 included papers this gives 237 tasks, 820 arms, 6,300 estimands and 6,399 estimates; 98% of the quotes are found on their page.
```

While the funnel prose uses data-fill spans (lines 50-51) and step 5 renders live counts into #release-counts (line 139), the Read details template hardcodes specific corpus counts (116 papers, 237 tasks, 820 arms, 6,300 estimands, 6,399 estimates) as static text. In a living review, these numbers silently become stale and contradict #release-counts whenever a new release is cut. Comparing against dashboard/js/methods.js and the current release data would settle whether they already diverge.

**Fix:** Fill these extraction totals dynamically from the active release alongside #release-counts (using data-fill spans as in the search template), or explicitly label them with the release version/date they refer to.

### retrieved_by is not filtered to TIERS, allowing unlabelled tiers like T2 into r.tiers

`scripts/screening/label_ui.py:156` · bug · confidence 0.45

```
"tiers": "|".join(t for t in (e.get("retrieved_by") or []) if not only or t in only)})
```

Line 35 indicates T2 is curated by hand and not labelled, and line 157 restricts DATA.tiers to TIERS, but line 156 copies every entry of e.get('retrieved_by') when only is None. If pool records carry 'T2' in retrieved_by and 'T2' is not in TIERS, r.tiers will include 'T2', causing progress() (line 97, using r.tiers.split('|')[0]) to bucket multi-tier records under T2 and causing any T2-only record to crash render() via Finding 5. Checking TIERS/CRITERIA in common.py and retrieved_by values in pool.jsonl would settle whether T2 can occur here.

**Fix:** Filter retrieved_by against `tiers` (or `TIERS`) in addition to `only`: `if t in tiers`.

### Abstract claims filter does not exclude discussion claims if sentence IDs overlap

`labeling/headline_plan/trial_page.py:136` · bug · confidence 0.40

```
subs = [a for a in d["atomic_claims"] if a["sentence_id"] == s["id"]]
```

claims_section() matches d['atomic_claims'] solely by sentence_id without checking a.get('source') != 'discussion'. If trial_plan.py assigns overlapping sentence IDs across abstract_sentences and conclusion_sentences (for example S1, S2 in both), discussion claims will be duplicated under abstract sentences in Section 4. Inspecting labeling/headline_plan/trial_plan.py would settle whether sentence IDs are disjoint.

**Fix:** Filter out discussion claims explicitly: [a for a in d['atomic_claims'] if a.get('source') != 'discussion' and a['sentence_id'] == s['id']].

### Unfinished Metalens placeholder exporter likely superseded by fulltext_metalens.py

`scripts/screening/metalens_export.py:46` · dead-code · confidence 0.40

```
return {"schema": "pending",
```

metalens_export.py emits a placeholder payload marked 'schema': 'pending' because the Metalens schema had not yet been supplied, while the repository map now includes scripts/screening/fulltext_metalens.py and scripts/screening/metalens_preset.py. Checking whether anything still invokes metalens_export.py and comparing it against fulltext_metalens.py would settle whether this script is obsolete.

**Fix:** Remove metalens_export.py if fulltext_metalens.py has replaced it.

## Quoted code not found in the file (50)

- `scripts/analysis/cx_expertise.py:73` (high) Mann-Whitney p-value is printed under the label 'rank-biserial'
- `scripts/dashboard/taxonomy_page.py:167` (high) Outcome and subgroup category study counts double-count studies
- `scripts/extraction/checks.py:131` (high) _renderings rounds numbers to fewer decimals, causing false matches and wrong decimal counts — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/extraction/checks.py:146` (high) number_in_quote matches integers against decimal and comma-separated numbers — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/extraction/dashboard.py:144` (high) Unescaped innerHTML injection causes XSS and corrupts HTML on < and quotes — checked: real, nothing stored is affected
- `scripts/extraction/merge.py:110` (high) Substring check against PREPRINT_VENUES misclassifies peer-reviewed 'Organization' journals as preprints — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/analysis/meta.py:412` (high) one_per_study fits an unidentified two-component CHE model to size-1 clusters and understates tau
- `dashboard/js/calc/complexity.js:48` (high) spearman breaks ties by input order instead of averaging ranks, producing order-dependent correlations
- `labeling/headline_plan/trial_plan.py:140` (high) Cache key for task_chunks omits tasks_arms_text(es) and title — checked: real, nothing stored is affected; fixed 30 Nov 2026
- `scripts/extraction/pairwise.py:221` (high) Bradley-Terry standard errors invert only the Hessian diagonal — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/extraction/ref_means.py:123` (high) ref_means cache key omits needs and PDF text, mis-mapping stale answers to new outcomes
- `scripts/extraction/split.py:931` (high) verify_parts overwrites reference-row mean_ref_quote with the treatment estimate's quote
- `scripts/extraction/subgroups.py:107` (high) Model-classified full_sample subgroups are overwritten with category other — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/screening/label_ui.py:123` (high) Keyboard shortcuts ignore modifier keys, so Ctrl+F/Cmd+F silently marks a criterion false — checked: cannot be told; fixed in the page's source 30 Nov 2026; the batch-3 pages built on 24 Nov carry the old handler until they are rebuilt
- `scripts/search/arxiv_search.py:227` (high) Partial arXiv end-of-day slices are permanently frozen as complete in cache — checked: real, a stored result is affected; fixed in the code; the cached slices of 17-20 Sept and 2-4 Oct 2026 are still short until the arXiv search is refreshed
- `dashboard/js/calc/who-benefits.js:18` (high) LOW_FIRST_VS regex flips the sign of common low-first and non-vs interaction contrasts
- `dashboard/js/charts/direction.js:192` (high) by_task_type[].estimates in window.__sections includes untested rows while top-level estimates excludes them
- `dashboard/js/charts/over-time.js:99` (high) Footer count double-counts studies reporting both time saved and output quality
- `dashboard/js/study.js:11` (high) sig() misparses p-values with prefixes, lower bounds, single asterisks, Unicode symbols, and zero CIs
- `dashboard/js/study.js:12` (high) sig() throws TypeError when d.p is null, undefined, or a number
- `dashboard/js/study.js:50` (high) Study result tables merge distinct vs_arm contrasts and label the header from unfiltered rows[0]
- `labeling/headline_plan/trial_plan.py:370` (high) Duplicate claim_id when a restatement sentence contains multiple numbers — checked: real, a stored result is affected; fixed 30 Nov 2026
- `labeling/headline_plan/trial_plan.py:490` (high) Direct numeric claim branches drop to empty main list and skip unit estimate validation — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/analysis/section_summary.py:339` (high) Number verification pool includes previous-release numbers and unverified summaries
- `scripts/dashboard/taxonomy_page.py:161` (high) Subgroup terms and row counts come from mutable subgroups.json instead of the release
- `scripts/extraction/checks.py:164` (high) number_on_page matches unanchored digit substrings in stripped text, suppressing failures for SE, CI, and p-value — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/extraction/relabel.py:67` (high) apply_to_split drops new proposed terms from wrapped cells and keeps stale ones — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/extraction/split.py:948` (high) is_ratio ignores effect_scale == 'ratio', negating ratios instead of inverting them
- `scripts/extraction/task_label.py:114` (high) key_of() includes task_label for non-single_task entries — checked: real, nothing stored is affected; fixed 30 Nov 2026
- `scripts/extraction/validation_draw.py:72` (high) Subsequent validation batches do not exclude papers already drawn in validation_draw.csv
- `scripts/extraction/validation_report.py:117` (high) Arms and outcomes collide across tasks when keyed only by first line — checked: real, nothing stored is affected; fixed 30 Nov 2026
- `scripts/extraction/validation_report.py:154` (high) Unit recall counts coder-rejected false-positive model rows as true positives — checked: real, nothing stored is affected; fixed 30 Nov 2026
- `labeling/headline_plan/trial_plan.py:493` (high) Restatement rule counts all number strings instead of distinct estimates, discarding valid headlines — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/extraction/validation_report.py:112` (high) Skipping blank design fields hides model hallucinations and one-sided coder disagreements — checked: real, nothing stored is affected; fixed 30 Nov 2026
- `scripts/screening/evaluate.py:136` (high) metrics() omits n_gate_applied, evaluating a different decision rule than record_decision() and pool_decisions() — checked: real, nothing stored is affected; fixed 30 Nov 2026
- `scripts/extraction/taxonomy.py:1191` (high) ai_alone_arm() does not check ai_role == 'ai_only' — checked: real, a stored result is affected; fixed 30 Nov 2026
- `scripts/extraction/pass_checks.py:95` (medium) first_number turns thousands-separator commas into decimal points
- `scripts/extraction/pass_checks.py:80` (medium) exhibit_of substring fallback resolves Table 10/12/1A to Table 1
- `scripts/screening/fetch_pdfs.py:255` (medium) --dry-run appends dry-run rows to fetch_log.csv and never prints routes
- `labeling/headline_plan/trial_plan.py:511` (medium) Estimate-ID tie-breaker sorts lexicographically, picking E10 before E2
- `scripts/screening/fetch_pdfs.py:142` (medium) landing_pdf() requests blocked hosts via doi.org redirects before checking BLOCKED
- `labeling/headline_plan/trial_plan.py:481` (medium) in_appendix() regex with re.I misclassifies main-text exhibit labels as appendix
- `scripts/dashboard/paper_pages.py:369` (medium) Non-estimate numbers (verified is None) are mislabeled as failing reproduction in Section 3
- `scripts/screening/fetch_pdfs.py:148` (medium) landing_pdf() fails to HTML-unescape citation_pdf_url and misses single-quoted meta tags
- `scripts/extraction/split.py:1355` (medium) load_primary misses a run's own halved estimates and older design_hash, mixing primary files into runs/<tag>
- `scripts/screening/calibration_review.py:680` (medium) read_exports may not populate review-page answers expected by answers_for and with_answers
- `dashboard/js/study.js:68` (medium) Strict equality against DOM dataset strings drops all rows if rec.id or arm_id is numeric
- `scripts/extraction/checks.py:135` (low) No-op comprehension with 'and False' in _renderings
- `scripts/screening/fetch_pdfs.py:244` (low) Dead broken rows initializer (and stale docstring log path) in fetch_pdfs.py
- `scripts/screening/calibration_review.py:57` (low) HEDGE regex puts question mark after \b, missing non-word-preceded question marks
