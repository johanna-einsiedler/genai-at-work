# Data

The Work experiments records at every stage, keyed by `record_id` (a 12-hex id derived from the record's DOI, arXiv id or title at pool building). Records are JSON lines, tables CSV with a header, flags 0/1, dates ISO.

| file | what it is | key fields |
|---|---|---|
| `search/` | the search results per source and the manual exports |  |
| `abstracts/` | the unique records with abstracts, missing abstracts, removals, and the screening decisions |  |
| `pdfs/` | the PDFs of the kept records and pdfs.csv |  |
