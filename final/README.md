# Generative AI at work: the Work experiments pipeline

A self-contained copy of the screening pipeline for the Work experiments tier, built by `python3 -m scripts.final.build` from the live files of the repository. `src/` holds the scripts and prompts by stage with the human labels and the model's decisions; `data/` the records at every stage. Every file is keyed by `record_id`; records are JSON lines, tables CSV with a header, flags 0/1, dates ISO. Each folder has a README listing its files and fields.

| file | what it is | key fields |
|---|---|---|
| `src/literature_search/` | the searches and the pool |  |
| `src/abstract_screening/` | prompt t1v0, screener, human labels, decisions |  |
| `src/full_text_screening/retrieval/` | the PDFs and texts of the kept records |  |
| `src/full_text_screening/sample_size/` | the gate: prompt, results, human labels |  |
| `src/full_text_screening/criteria_screening/` | criteria 1, 2 and 4: prompt, judge, gold, audit |  |
| `data/search/` | search results per source |  |
| `data/abstracts/` | records and abstracts |  |
| `data/pdfs/` | the PDFs of the 675 kept records and pdfs.csv |  |
