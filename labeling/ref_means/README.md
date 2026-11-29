# The reference arm's mean where the record has none (29 Nov 2026)

A contrast enters the pooled model (`scripts/analysis/meta.py`) and the percent strip as a log response ratio only on the
ratio scale, which for a mean difference, a regression coefficient or a difference-in-differences in the outcome's units needs
the reference arm's mean. The estimates pass records that mean only when it sits next to the contrast; papers print it in a
table note ("control mean"), a descriptive table or the text. `scripts/extraction/ref_means.py` lists, per record, every main
full-sample performance contrast of those kinds with no reference row carrying a mean, and reads the full text for the reference
arm's mean, SD and n on each, with page and quote checked on the page (gemini-4-neon live, prompt in the script, $11.97 for
53 papers and 370 outcomes). `<rid>.json` holds the outcomes asked for (`needs`) and the answers; a `sample_mean` is the full
sample's mean when only that is printed (not used).

Found: 107 reference means in 21 papers (215 of 215 quotes on their page); 108 outcomes with a full-sample mean only; the rest
unprinted. `scripts/dashboard/ref_means.py` writes them as the release sidecar `ref_means.json`; `meta.py` and `derive.js` use a
mean where the record has none and say so ("targeted pass"). With them, and with coefficients and differences-in-differences
read over the reference mean (a change of the same day), the studies in a pooled kind went from 16 to 33, the percent strip's
headline estimates from 71 (28 studies) to 114 (45 studies).
