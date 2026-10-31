#!/usr/bin/env python3
"""Write the Metalens preset for full-text screening from the review's own protocol.

    python3 -m scripts.screening.metalens_preset [--guidance v3] [--out screening/abstract/metalens_preset]

Metalens (the authors' review interface) runs a *preset* on each PDF: a format-2
JSON declaration of the fields to extract, their evidence and confidence rules,
and how the review UI lays them out, plus a sibling prompt file. This script
writes that pair for the full-text screening stage, so the preset's criteria are
criteria.md verbatim and its Guidance block is the prompt version the abstract
loop selected — the same text the paper reports.

Mapping to the screening design:
  * one entry per paper (cardinality "one") with the twelve criteria of the three
    tiers as true / false / unclear fields, each with a verbatim quote and page
    (Metalens's per-value evidence) and its own confidence group (Metalens's
    high / medium / low rating = our uncertainty label, inverted);
  * t1_n recorded as a number with its quote; the T2 measure and
    the T3 design and data source recorded as well; nothing decides a tier —
    verdicts are derived in code (common.decide) after the export is read back;
  * tabs per tier; records with a low rating are reviewed first.

Install: copy the two files into Metalens's preset directory (`<data>/presets/`
for the local app, `paperlens/presets/` in a checkout). Metalens then shows the
preset on its landing page.
"""

import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import CRITERIA_FILE  # noqa: E402
from .common import CRITERIA, SCREEN, TIERS  # noqa: E402
from .prompts import load_prompt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PRESET_ID = "genai-work-screening"
TRI = ["true", "false", "unclear"]

# (field name, label, help) per criterion, in criteria.md order
HELP = {
    "t1_ai_treatment": ("AI as the treatment",
                        "people use, receive or work alongside a generative AI tool and the study estimates the "
                        "effect of that; a multimodal LLM or chatbot counts, image-analysis, prediction, scoring or "
                        "feedback algorithms and other non-generative tools do not; the arms must contrast forms of AI use "
                        "(AI against no AI, or one form of AI against another: two tools, with and without a feature, "
                        "different roles); false when the arms differ only by training in the same AI, when AI is only "
                        "the researchers' method, or when it is evaluated on its own"),
    "t1_work_outcome": ("A work outcome",
                        "performance on a work task (productivity, time, quality, accuracy, creativity, errors); "
                        "writing and translation count, foreign-language learning does not; the AI must be used "
                        "while the measured output is produced (a tutor, feedback tool or training measured "
                        "afterwards on unaided work is a learning outcome, whoever the participants are; the activity "
                        "done with the AI being itself the work task counts); a worker's output measured only per "
                        "recipient is a work outcome (criterion 3 fails instead); false for learning outcomes, patient "
                        "or consumer outcomes, workload or strain, attitudes alone"),
    "t1_per_person_team": ("Measured per person, team or firm",
                           "the outcome is reported per unit that does the work: a worker (possibly over time, as "
                           "worker-weeks or worker-chats), a team (including a repository or project whose "
                           "contributors use the AI) or a firm; false when it is reported only per recipient "
                           "(patient, customer, encounter) or per community, occupation, industry, market or country"),
    "t1_design": ("Experimental or quasi-experimental design",
                  "RCT, lab or field experiment, randomized assignment, or a natural or quasi-experiment with "
                  "a comparison; a single group measured before and after using the AI counts; false for "
                  "surveys, qualitative, descriptive, reviews, theory"),
    "t2_construct": ("An exposure construct",
                     "an index, score, probability, rubric or labeling of how far tasks, occupations, skills or "
                     "jobs can be done, assisted or displaced by AI"),
    "t2_unit_work": ("Unit is work, not a person", "tasks, occupations, skills, jobs, industries"),
    "t2_measurement_contribution": ("Measurement is the contribution",
                                    "constructs, validates, compares or maps a measure; false when it only "
                                    "uses somebody else's index"),
    "t2_quantitative": ("Quantitative", "an essay arguing which jobs are at risk, with no measure, is false"),
    "t3_ai_treatment_exposure": ("AI as treatment or exposure (broad)",
                                 "generative AI, or AI and machine learning more generally, including adoption"),
    "t3_labour_outcome": ("A labour-market outcome",
                          "employment, hiring, vacancies or postings, wages or earnings, hours, separations, "
                          "entry-level hiring, freelance demand, skill demand, mobility, adoption rates; false "
                          "for firm value, revenue or growth alone"),
    "t3_data": ("Quantitative evidence from data",
                "administrative, payroll, platform, vacancy, survey, telemetry or census data; no experimental "
                "design required; false for simulations without data and commentary"),
    "t3_mapped_units": ("Mapped to work units",
                        "occupations, industries, firms, regions, platforms, or workers in aggregate"),
}
TIER_LABEL = {"T1": "T1 — experiments on work performance",
              "T2": "T2 — exposure measures",
              "T3": "T3 — labour-market measurement"}


def criterion_field(name):
    label, help_ = HELP[name]
    return {"name": name, "type": "enum", "required": True, "label": label, "help": help_,
            "options": TRI, "evidence": "value", "confidence": name}


def build_spec():
    fields = []
    for t in TIERS:
        fields += [criterion_field(c) for c in CRITERIA[t]]
    fields += [
        {"name": "t1_n", "type": "integer", "label": "Analytic sample (n)",
         "help": "the number of human participants in the analytic sample of the T1 experiment, as an "
                 "integer; -1 when the paper does not state it; do not apply any threshold",
         "evidence": "value", "confidence": "n"},
        {"name": "t2_measure_name", "type": "string", "label": "T2 measure",
         "help": "the exposure measure's name as the paper calls it; null unless the paper constructs or "
                 "applies one", "evidence": "value"},
        {"name": "t2_how_built", "type": "string", "label": "T2 measure built from",
         "help": "theory, task descriptions (O*NET, ISCO, SOC), expert judgement, patents, LLM labeling, "
                 "model capabilities; null unless t2_construct is true", "evidence": "value"},
        {"name": "t3_design", "type": "enum", "label": "T3 design",
         "help": "how the labour-market quantity is related to AI; not_assessed when the paper is not a "
                 "T3 paper",
         "options": ["rct", "quasi_experiment", "panel_fixed_effects", "cross_section", "descriptive",
                     "other", "not_assessed"], "evidence": "value"},
        {"name": "t3_data_source", "type": "string", "label": "T3 data source",
         "help": "the dataset(s): administrative registers, job postings, platform data, survey; null unless "
                 "t3_data is true", "evidence": "value"},
        {"name": "language", "type": "string", "label": "Language", "help": "of the full text",
         "evidence": "none"},
        {"name": "rationale", "type": "text", "label": "Rationale",
         "help": "two or three sentences on what the paper does and which criteria it meets or fails; "
                 "no verdict — that is derived in code", "evidence": "none"},
    ]
    groups = [{"id": c, "label": HELP[c][0], "scope": "entry",
               "help": f"{t}: {HELP[c][1]}"} for t in TIERS for c in CRITERIA[t]]
    groups.append({"id": "n", "label": "Sample size", "scope": "entry",
                   "help": "the analytic number of human participants"})
    tabs = [{"id": t.lower(), "label": TIER_LABEL[t],
             "fields": CRITERIA[t] + (["t1_n"] if t == "T1" else
                                      ["t2_measure_name", "t2_how_built"] if t == "T2" else
                                      ["t3_design", "t3_data_source"])} for t in TIERS]
    tabs.append({"id": "paper", "label": "Paper", "fields": ["language", "rationale"]})
    return {
        "format": 2,
        "id": PRESET_ID,
        "version": 1,
        "meta": {
            "title": "GenAI at work — full-text screening",
            "tagline": "Does the paper meet the inclusion criteria of the three tiers (experiments on work "
                       "performance, exposure measures, labour-market measurement)? Every answer with its "
                       "quote and page.",
            "description": "Full-text screening for the systematic review of generative AI at work "
                           "(extending del Rio-Chanona et al. 2025). One screening per paper: the twelve "
                           "criteria of the three tiers answered true / false / unclear, each anchored to "
                           "a verbatim passage with its page and rated for confidence; the analytic sample "
                           "size, who did the task, the exposure measure and the labour-market design "
                           "recorded. The preset never decides inclusion: verdicts are derived afterwards "
                           "in code by one fixed rule (all criteria of a tier true = include; any false = "
                           "exclude; otherwise uncertain), and the n >= 100 rule is applied there too.",
            "mode": "extraction",
            "hidden": False,
            "brands": ["metalens"],
        },
        "prompt": {
            "file": f"{PRESET_ID}.prompt.md",
            "params": {
                "guidance": {"type": "text", "label": "Guidance",
                             "help": "clarifications and examples from the prompt-improvement loop; "
                                     "the criteria themselves stay fixed",
                             "default": ""},
            },
        },
        "paper": {"fields": []},
        "entries": {
            "key": "screening",
            "label": "Screening",
            "help": "exactly one per paper: the criteria of all three tiers, answered from the full text",
            "cardinality": "one",
            "title": "Screening",
            "evidence": "none",
            "fields": fields,
            "children": [],
        },
        "confidence": {"levels": ["high", "medium", "low"], "notes": True, "groups": groups},
        "display": {"tabs": tabs, "entries": "cards", "grid_rows": "entries",
                    "triage": "low_confidence_first", "paper_panel": "open"},
    }


PROMPT_HEAD = """# TASK

Screen the full text of this paper against the inclusion criteria of a systematic review of
generative AI at work. Answer every criterion of every tier — a paper may fit more than one
tier, and a clear T1 experiment still gets T2 and T3 answers — as "true" (met), "false"
(clearly not met) or "unclear" (the paper does not settle it). Unclear keeps the paper in;
a wrong "false" removes it for good, so answer "false" only when the full text shows the
criterion is not met.

Do not decide whether the paper is included, and do not apply any sample-size threshold:
both are derived afterwards in code from your answers.

Quote the evidence for every answer: a verbatim passage from the paper, copied exactly
(no paraphrase, no ellipsis), with the page it appears on. For t1_n quote the sentence or
table cell that gives the analytic number of participants.

# CRITERIA

"""

PROMPT_TAIL = """

# GUIDANCE

${guidance}

# RECORDED, NOT JUDGED

- t1_n: the analytic sample of human participants, as an integer; -1 if not stated.
- For a T2 paper, the measure's name and what it was built from; for a T3 paper, the design
  and the data source. Leave these null when the tier's criteria are false.
- language: of the full text. rationale: two or three sentences, no verdict.

# CONFIDENCE CALIBRATION

Rate each criterion's answer: "high" when the quoted passage settles it; "medium" when it
took interpretation (the design is described loosely, the outcome is work-like but the
participants are students, the unit is implicit); "low" when the paper leaves it open or
contradicts itself — those are the papers a human reads first.
"""


def build_prompt(guidance_version=None):
    criteria = (CRITERIA_FILE).read_text(encoding="utf-8").strip()
    text = PROMPT_HEAD + criteria + PROMPT_TAIL
    default = ""
    if guidance_version:
        default = load_prompt(guidance_version)["guidance"].strip()
    return text, default


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--guidance", help="prompt version whose Guidance block becomes the default "
                                       "(e.g. the abstract loop's best version)")
    ap.add_argument("--out", default=str(SCREEN / "metalens_preset"))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    spec = build_spec()
    text, default = build_prompt(a.guidance)
    spec["prompt"]["params"]["guidance"]["default"] = default
    # inline the prompt: Metalens reads prompt.file only from its built-in presets folder
    spec["prompt"].pop("file", None)
    spec["prompt"]["text"] = text
    (out / f"{PRESET_ID}.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n",
                                           encoding="utf-8")
    (out / f"{PRESET_ID}.prompt.md").write_text(text, encoding="utf-8")
    print(f"wrote {out / (PRESET_ID + '.json')} and {PRESET_ID}.prompt.md "
          f"({len(spec['entries']['fields'])} fields, {len(spec['confidence']['groups'])} confidence groups"
          f"{', guidance from ' + a.guidance if a.guidance else ', empty guidance'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
