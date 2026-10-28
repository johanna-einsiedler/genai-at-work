# The evidence dashboard

A static page over a **Metalens release** of the extraction dataset: `index.html`, `css/`, `js/`
(D3 v7 and the Metalens dev kit `lib/metalens-dash.js`), and the release it reads in
`data/<release>/` (`release.json`, `tables/<unit>.json`, `evidence.json`), named in
`data/config.json`. Every mark is a row of the release; hovering shows the paper, the
verification status and the quoted passage with the number highlighted; clicking pins it under
the figure. The page fetches, so it needs an http server:

    python3 -m http.server 8080 -d dashboard      # then http://127.0.0.1:8080

## What it shows

1. Overview tiles (papers, tasks, arms, outcomes, estimates, the verified share).
2. What the evidence covers: tasks × AI role, research design, reference arms, samples.
3. Effects on performance in two panels — % change against the reference arm and standardised
   differences — one dot per estimate by outcome kind; main estimates large, the rest small,
   unverified rows hollow. Nothing is pooled across units or papers.
4. Who benefits: the estimates reported for a part of the sample.
5. One card per paper with its design, tasks, arms and main estimates as reported.
6. Methods and status, the citation from `release.json`.

`js/derive.js` holds the only derivations (percent change from a mean difference and the
reference mean, Hedges' g from both arms' mean, SD and n, the sign flipped where lower is
better); `scripts/dashboard/check.py` recomputes them in Python and prints the counts.

## Rebuilding the data

While the coders' dataset is not yet released on metalens.tech, the release is cut from the
model's records on the local engine (every row unverified, tier "AI only"):

    python3 -m scripts.dashboard.build            # needs the local Metalens engine on :8775

It writes the assisted import files (`labeling/metalens/import_pilot/`), imports them into the
local dataset "dashboard pilot", creates a release, downloads it into `data/`, writes
`data/config.json`, `metalens.json` (the manifest Metalens reads to list an external dashboard)
and the sidecar `data/<release>/studies.json` (the paper-level fields a release does not carry).

When the verified dataset is released: download the release from its dataset page ("⬇ files"),
unzip it into `data/`, point `data/config.json` at the folder. No code changes.

## Publishing

`.github/workflows/pages.yml` deploys `dashboard/` to GitHub Pages on every push to `main` that
touches it. To be listed on metalens.tech/dashboards, register the page's URL on the dataset
page once the dataset is public.
