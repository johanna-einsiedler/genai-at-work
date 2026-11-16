# Literature search

One design decision runs through the folder: every engine stems and tokenises differently, so no engine is trusted to enforce the search terms. Each source downloads a superset of candidates (stemming only adds matches) and one local filter, `localfilter.py`, decides exactly, the same way for every source. `search_terms.json` (named `blocks.json` in the repository, which is how the scripts refer to it) holds the frozen terms: blocks (technology, population, outcome, design), variants (`T1.primary` is the main string; `sens_*` and `generic_only` are sensitivity variants that drop a block), the date window, and the terms kept out of engine queries because engines stem them into noise.

| file | what it is | key fields |
|---|---|---|
| `search_terms.json` | the frozen search terms: blocks, variants, window |  |
| `render.py` | turns a variant into each engine's query syntax: one nested Boolean for OpenAlex, Semantic Scholar and arXiv; separate unioned queries for Crossref and NBER, which have no Boolean. No network |  |
| `probe.py` | asks every source for its hit count only (one request each, nothing downloaded), so a candidate string is judged before anything is harvested: the string-iteration loop |  |
| `worksheet.py` | writes the inputs arXiv's advanced form and Semantic Scholar's bulk endpoint accept for checking a string by eye in a browser (their visible search boxes reject the Boolean) |  |
| `manual_kit.py, MANUAL_SEARCH.md` | the hand-search kit: ready-to-paste strings for Scopus and Web of Science (README_T1.md under data/search/manual), export folders, a log sheet, a CSV template |  |
| `sources/` | one adapter per API (arXiv, Semantic Scholar, OpenAlex, Crossref, NBER) on a common base: a uniform record, HTTP with backoff, count and harvest; each notes the quirk it works around |  |
| `run_search/arxiv_search.py` | arXiv: one query per technology term (a big OR-query times out), split by date where needed, cached, then the local filter | record_id, title, abstract, doi, url, date |
| `run_search/s2_search.py` | Semantic Scholar: downloads technology AND population once, serves every variant from it; records whose abstract the publisher withholds are kept as unverified | as above |
| `run_search/institutional_search.py` | NBER, IMF, Brookings and BPEA, ILO, CEPR: every paper since 2022 downloaded whole through the route that works for each, then the local filter | as above |
| `run_search/import_manual.py` | reads the Scopus and Web of Science exports (.ris, .bib, .csv) and gives them the same window and filter as a scripted source | as above |
| `localfilter.py` | the exact Boolean filter and the result files: case-insensitive, no embedding in a longer word, hyphen and space interchangeable, only a plural on the last word, * for O*NET spellings |  |
| `build_pool.py` | merges the latest result file of every source into the pool: de-duplication on DOI, arXiv id and normalised title, abstract backfill (cache, Crossref, landing page, a hand-filled sheet), the filter re-applied once the abstract is known, the predatory flag; writes the T1_pool*.jsonl files | record_id |
| `identity.py` | the second de-duplication after the abstracts are in: versions of one paper under a changed title or DOI, by title similarity and abstract overlap; borderline pairs kept apart and listed | record_id_a, record_id_b |
