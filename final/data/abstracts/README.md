# Abstracts (Work experiments)

Every unique record the T1 search returned, after de-duplication: 3,405 with an abstract (screened), 49 without a retrievable abstract (set aside), 436 that failed the search terms once their abstract was filled in and 103 duplicates (removed). One JSON object per line, the same fields in every file; `status` says which file a record came from. `screening_decisions.csv` is the abstract screener's decision per screened record.

| file | what it is | key fields |
|---|---|---|
| `abstracts.jsonl` | the records screened, with their abstracts | record_id, title, abstract, abstract_source (search / backfilled source), date, doi, dois, arxiv_id, url, venue, authors, doc_types, sources, retrieved_by, predatory_list, status |
| `missing_abstracts.jsonl` | records without a retrievable abstract | record_id, title, abstract, abstract_source (search / backfilled source), date, doi, dois, arxiv_id, url, venue, authors, doc_types, sources, retrieved_by, predatory_list, status |
| `removed_after_backfill.jsonl` | records removed once the abstract was known, with `drop_reason` | record_id, title, abstract, abstract_source (search / backfilled source), date, doi, dois, arxiv_id, url, venue, authors, doc_types, sources, retrieved_by, predatory_list, status, drop_reason |
| `screening_decisions.csv` | the screener's decision per record | record_id, verdict (include / full_text / exclude), exclusion_criterion, unanimous_cells, runs |
