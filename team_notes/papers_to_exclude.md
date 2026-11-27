
## Applied (27 Nov 2026)

Recorded in `scripts/extraction/same_study.py` and shown on the dashboard through `dashboard/data/<release>/exclusions.json`
(the loader drops the papers before it builds the page; a release cut after this leaves them out by itself).

- **Other reports of an included study, left out:** rows 1 (Chavan → Brynjolfsson et al., QJE), 2 (Britten → Dell'Acqua et al.),
  3 (the Rounding preprint → npj Digital Medicine), 5 (Cui 2024 → Management Science 2026; the lines-of-code and build-count
  outcomes of the 2024 report are lost with it), 6 (the SSRN "Too Late to Prune" → the PsyArXiv version of June 2026, the later
  one; the SSRN report carried the richer extraction, 268 result rows against 104, so the pair is open to flip).
- **One trial, two reports, counted once:** rows 4 (Levels et al. under the Rounding trial) and 7 (Zhang & Yu 2025 under Zhang et
  al. 2026): both reports keep their estimates; the dashboard gives the second report the trial's study label and names the
  report in the tooltip. Whether the Zhang experiment (a traffic-management system with image recognition) meets criterion 1 at
  all is still open.
- **Section 2:** Lai et al. (2025), Benke et al. (2023) and Efendić & Van de Calseyde (2026) are excluded on review under
  criterion 1, which is not met when both arms use AI: their records have no arm without AI (audit rows added to
  `screening/fulltext/T1/other_criteria/audit/labels_reference.csv`). Das et al. (2025) stays: its 2022 cohort worked without
  generative AI, the routing flag came from a control type coded `other` instead of `no_ai_prior`.
- The Kreitmeir & Raschky, Dillon and Yu overlaps listed as possible are not touched.
