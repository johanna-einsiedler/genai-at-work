# Literature search

The API searches (arXiv, Semantic Scholar, OpenAlex, Crossref-indexed series, SSRN via OpenAlex), the manual-export kit for Scopus and Web of Science, the local term filter, and the pool builder that merges the sources, fills in missing abstracts and de-duplicates (identity.py). The term blocks are `blocks.json`; the full strings are rendered by `render.py`.

| file | what it is | key fields |
|---|---|---|
| `arxiv_search.py, s2_search.py, institutional_search.py` | the API searches, one result file per source and run under data/search/results | record_id, title, abstract, doi, url, venue, date, sources |
| `sources/` | one adapter per source |  |
| `blocks.json` | the search terms by block |  |
| `render.py` | the search strings from the blocks |  |
| `localfilter.py` | the exact term filter applied to every record once its abstract is known |  |
| `manual_kit.py, import_manual.py, worksheet.py` | Scopus and Web of Science: the strings to paste, the exports read back |  |
| `build_pool.py` | merges the sources into the pool, backfills abstracts, de-duplicates, writes data/abstracts/T1_pool*.jsonl | record_id |
| `identity.py` | the de-duplication rules (DOI, arXiv id, title, abstract similarity) and the borderline pairs | record_id_a, record_id_b |
