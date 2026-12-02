# The estimates the pooled models rest on

`pooled_rows.csv` lists every estimate that enters a pooled estimate on the Analysis page: one row per main full-sample
estimate with a variance, in a kind of measure that five or more studies cover. `scripts/analysis/meta.py` rewrites it each
time it builds `meta.json`; nothing reads it back.

It exists for verification by a person. The pooled numbers depend on a few hundred rows of a few dozen papers, far fewer
than the release holds, so checking these rows against the PDFs checks the pooled estimates directly.

| column | what it is |
|---|---|
| `kind`, `study`, `record`, `estimate`, `task`, `arm`, `vs_arm`, `measure`, `unit` | which estimate, as in the release |
| `effect_type`, `effect_value`, `effect_units`, `se`, `source` | what the record holds, and the table cell it cites |
| `read_as` | the rule of `scripts/dashboard/estimates.py` that put it on the ratio scale |
| `variance_from` | where its variance comes from |
| `pct_better` | the estimate as a percent change in the better direction |
| `reference_mean_from` | `record`, or `pass` where the targeted pass read the mean from the text |
| `pass_mean`, `pass_page`, `pass_quote` | that mean with its page and quote, for the rows that use one |
| `to_confirm` | what a reader should check for this row; empty when the row is a reported effect with a reported variance |

What `to_confirm` flags, and why:

- **The coefficient's units are not stated.** A coefficient is divided by the reference mean on the assumption that it is in
  the outcome's units. Where the record gives no unit, that is unverified; a standardised or per-unit-of-use coefficient
  would be mis-scaled.
- **The reference mean was read by the targeted pass.** The pass returns a quote from the page, but the mean can be a
  baseline value from a balance table or a regression constant rather than the reference arm's outcome mean.
- **Read as a log ratio.** A coefficient on a log outcome is taken as a log ratio; a log(1 + y) or another transform is
  only approximately one.
- **Variance recovered from a t, z or p.** An upper bound on the standard error where the p is a bound or stars.
- **More than one main estimate for an arm pair and outcome.** One of them may be a dose or interaction term.
- **More than a doubling or a halving.** Large, so worth a look.
