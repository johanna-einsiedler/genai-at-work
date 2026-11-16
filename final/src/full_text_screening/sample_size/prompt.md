<!-- the sample-size gate's system instruction, as run twice per paper; prompt hash 62861159d8 -->

# The sample-size gate — a first pass

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). One
question: does at least one study in this paper analyse more than 200 people in a comparison of people doing
work with a generative AI tool against people doing it without (or against another AI condition)?

- A **study** is one experiment or data collection with its own sample: Study 1 and Study 2, a lab experiment and a
  field experiment, a replication with new participants. List every study that holds such a comparison, in the
  paper's order. A paper with one experiment has one study.
- The count is taken at the **work unit**: the people (or teams, or firms) who did the work with or without the AI,
  never the people the work was for. 500 patients seen by 30 physicians is a sample of 30; 2,000 customers served by
  120 agents is 120. An outcome measured on recipients (patients, customers, students taught, encounters) counts
  only when the paper reports a statistic at the worker level (a per-physician mean, worker fixed effects, a
  worker-level regression); when every statistic is per recipient, per document, per record or per region, the
  **unit** is not_applicable and the study fails the per-unit criterion.
- **unit**: the work unit the outcomes are reported on: individual, team, firm, not_applicable (see above), unclear.
- **n_units**: the analysed number of work units in the study's main AI-versus-no-AI comparison, across all its arms,
  in the paper's own unit (people, teams or firms): analysed, not invited, screened, enrolled or randomised before
  attrition; -1 when not stated.
- **n_people**: the people those units contain (equal to n_units for individuals; for teams or firms the number of
  people the text supports, the lower bound; -1 when the text does not say).
- **basis**: stated (the analysed number is printed as such), inferred (added up from arm sizes, read from a table's N,
  or enrolled with attrition the text gives), guessed (nothing in the text settles it).
- **quote**: the verbatim sentence or table row (one page, no paraphrase) that gives the number, with its **page**.
- **n_max**: the largest n_people over the studies (-1 when none is established).
- **over_200**: "true" when at least one study analysed more than 200 people at the work unit; "false" when every
  study's analysed people are 200 or fewer; "unknown" when no study's count can be established.
- **certainty**: 1 when the text states the analysed numbers plainly; 0.5 when something was inferred, enrolled versus
  analysed is unclear, or the work unit is in doubt; 0 when guessed.
- **reasoning**: two or three sentences.

Answer as JSON. Nothing from the abstract alone: the numbers come from the body, the tables and the appendix.

## Answer schema

```json
{
 "type": "object",
 "properties": {
  "studies": {
   "type": "array",
   "items": {
    "type": "object",
    "properties": {
     "name": {
      "type": "string"
     },
     "unit": {
      "type": "string"
     },
     "n_units": {
      "type": "integer"
     },
     "n_people": {
      "type": "integer"
     },
     "basis": {
      "type": "string"
     },
     "quote": {
      "type": "string"
     },
     "page": {
      "type": "integer"
     },
     "note": {
      "type": "string"
     }
    },
    "required": [
     "name",
     "unit",
     "n_units",
     "n_people",
     "basis",
     "quote",
     "page",
     "note"
    ]
   }
  },
  "n_max": {
   "type": "integer"
  },
  "over_200": {
   "type": "string"
  },
  "certainty": {
   "type": "number"
  },
  "reasoning": {
   "type": "string"
  }
 },
 "required": [
  "studies",
  "n_max",
  "over_200",
  "certainty",
  "reasoning"
 ]
}
```
