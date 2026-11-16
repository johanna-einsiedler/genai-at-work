# Search results (Work experiments)

One result file per source for the primary T1 search (the run the pool was built from; window 1 January 2022 to 4 October 2026, searched 16 to 19 October 2026): `records` are the records that matched the search terms, `unverified` the ones the source returned without an abstract (verified once the abstract is filled in). The Scopus and Web of Science exports under `manual/` were searched by hand with the strings rendered from `search_terms.json`.

| file | what it is | key fields |
|---|---|---|
| `arxiv_T1.primary_2026-10-16.json` | arxiv: 247 records, 0 unverified | record_id, title, abstract, doi, url, venue, date |
| `bpea_T1.primary_2026-10-16.json` | bpea: 0 records, 0 unverified | record_id, title, abstract, doi, url, venue, date |
| `brookings_T1.primary_2026-10-16.json` | brookings: 0 records, 0 unverified | record_id, title, abstract, doi, url, venue, date |
| `cepr_T1.primary_2026-10-16.json` | cepr: 4 records, 0 unverified | record_id, title, abstract, doi, url, venue, date |
| `ilo_T1.primary_2026-10-16.json` | ilo: 1 records, 1 unverified | record_id, title, abstract, doi, url, venue, date |
| `imf_T1.primary_2026-10-16.json` | imf: 0 records, 0 unverified | record_id, title, abstract, doi, url, venue, date |
| `nber_T1.primary_2026-10-16.json` | nber: 7 records, 3 unverified | record_id, title, abstract, doi, url, venue, date |
| `openalex_T1.primary_2026-10-19.json` | openalex: 3056 records, 822 unverified | record_id, title, abstract, doi, url, venue, date |
| `s2_T1.primary_2026-10-16.json` | s2: 1770 records, 174 unverified | record_id, title, abstract, doi, url, venue, date |
| `scopus_T1.primary_2026-10-19.json` | scopus: 1404 records, 4 unverified | record_id, title, abstract, doi, url, venue, date |
| `ssrn_T1.primary_2026-10-19.json` | ssrn: 6 records, 317 unverified | record_id, title, abstract, doi, url, venue, date |
| `wos_T1.primary_2026-10-19.json` | wos: 1104 records, 0 unverified | record_id, title, abstract, doi, url, venue, date |
| `manual/scopus/, manual/wos/` | the manual exports as downloaded |  |
| `search_terms.json` | the search terms by block (blocks.json in the repository) |  |
