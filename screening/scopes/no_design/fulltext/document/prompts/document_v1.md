<!-- the document check, v1; hash e394fe57b7; gemini-3.8-flash; the first 26,000 and the last 8,000 characters of the text -->

# What kind of document is this file?

You are given the title of a record in a literature review, the number of pages of the PDF found for it, and the
start and the end of the PDF's text (each page starts with a line `=== PAGE n ===`; the middle is left out). The
review keeps full papers that report the results of a study, in English. Say what the file is. Do not judge the
study's quality or its topic.

- **language**: the main language of the document's body, as an English word ("English", "Chinese", "Russian"). A
  paper in another language with an English abstract is in that other language.
- **kind**:
  - `paper`: a journal article, a conference paper, a working paper or preprint, or a report that presents a study
    in full (methods and findings), whatever its length;
  - `abstract_only`: an abstract, an extended abstract or a meeting abstract standing alone, usually one or two
    pages, without the study's methods and results in full;
  - `poster_or_slides`: a poster or a slide deck;
  - `thesis`: a bachelor's, master's or doctoral thesis or dissertation;
  - `whole_volume`: a proceedings volume, a journal issue, a book or a report with several separate contributions
    of different authors, of which the record's paper is at most one part;
  - `registration_or_protocol`: a preregistration, a trial registration, a registered report before its results, a
    study protocol, a pre-analysis plan or a research proposal;
  - `other_document`: anything else: front matter, a table of contents, a policy, a data description, an editorial,
    or clearly a different paper from the one the title names.
- **reports_results**: `yes` when the document reports findings from data of a study that was carried out
  (experiments run, data analysed, results stated); `no` when it only plans or proposes a study, or presents no
  findings from data (a registration, a protocol, a conceptual essay, a call); `unclear` when the given text does
  not let you tell.
- **is_the_titled_paper**: `yes` when the file is the work the title names (another version of it counts, and so does
  a translation of the title); `no` when it is clearly another work; `unclear` otherwise.
- **reason**: one sentence naming what you saw (the thesis statement on the title page, "Study protocol", the list
  of contributions, the missing results section).
