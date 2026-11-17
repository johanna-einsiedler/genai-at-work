# Full-text retrieval

The records the abstract stage kept and how their full text was obtained: open-access PDFs fetched by DOI and URL (`fetch_pdfs.py`), the rest through Zotero (`zotero_import.py`), scanned PDFs OCRed (`ocr_scanned.py`); every PDF is turned into page-marked text. A record without a PDF after these steps is marked missing.

| file | what it is | key fields |
|---|---|---|
| `kept_records.csv` | the records the abstract stage kept, with the PDF and text status | record_id, abstract_verdict, pdf_file, has_text, marked_missing |
| `fetch_pdfs.py` | open-access PDFs by DOI and URL |  |
| `zotero_import.py` | the PDFs Zotero retrieved, with page-marked text |  |
| `ocr_scanned.py` | OCR for PDFs without a text layer |  |
