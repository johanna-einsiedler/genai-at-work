# Source

Copies of the pipeline's scripts by stage. They are copies for reading: each runs from the repository root as `python3 -m scripts.search.<name>` or `python3 -m scripts.screening.<name>` (the module docstrings give the exact calls), with the Gemini key in `.env`. Shared modules: `scripts/paths.py` (where every file lives), `scripts/textnorm.py` (text normalisation for quote checks), `scripts/extraction/llm.py` (the cached model client); copies are under `common/`.

| file | what it is | key fields |
|---|---|---|
| `literature_search/` | the searches and the pool |  |
| `abstract_screening/` | prompt, screener, human labels, decisions |  |
| `full_text_screening/retrieval/` | the PDFs and texts |  |
| `full_text_screening/sample_size/` | the gate |  |
| `full_text_screening/criteria_screening/` | criteria 1, 2 and 4 |  |
| `common/` | shared modules |  |
