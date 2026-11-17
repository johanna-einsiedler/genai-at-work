# The abstract's claims — Beyond Code: The Multidimensional Impacts of Large Language Models in Software Development (51a593bef68f)

Two calls run 2026-11-17 12:43 with gemini-3.1-pro-preview, prompt version de773e57b5; 21,355 input and 8,435 output tokens, about $0.14. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–6 (9,070 characters, ending at heading: 2 Literature Review), 47 sentences.

9 sentences, 4 results: 1 with a number, 3 without (1 given one by the introduction); 4 restated in the introduction. Against the record: 1 exact, 3 consistent, 0 partial, 0 none; 1/8 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Large language models (LLMs) are poised to significantly impact software development, especially in the Open-Source Software (OSS) sector. |  |  |  |  |  |  |
| A2 | other | To understand this impact, we first outline the mechanisms through which LLMs may influence OSS through code development, collaborative knowledge transfer, and skill development. |  |  |  |  |  |  |
| A3 | method | We then empirically examine how LLMs affect OSS developers' work in these three key areas . | three |  |  |  |  |  |
| A4 | method | Leveraging a natural experiment from a temporary ChatGPT ban in Italy, we employ a Difference-in-Differences framework with two-way fixed effects to analyze data from all OSS developers on GitHub in three similar countries—Italy, France, and Portugal—totaling 88,022 users. | two, three, 88,022 |  |  |  |  |  |
| A5 | result | We find that access to ChatGPT increases developer productivity by 6.4%, knowledge sharing by 9.6%, and skill acquisition by 8.4%. | 6.4%, 9.6%, 8.4% | I28 (p. 4): “We find that compared to the pre-treatment period, losing access to ChatGPT leads to a substantial 6.4% decrease in code development productivity, highlighting the magnitude of immediate efficiency gains offered by LLMs.” I29 (p. 4): “We further identify an 8.4% decline in developers' skill acquisition, measured through their use of new programming languages, which is an aspect impacting productivity, often overlooked yet critical for sustained innovation and adaptability.” I30 (p. 4): “Furthermore, our analysis shows that restoring ChatGPT access boosts knowledge sharing activities by 9.6%, capturing the important indirect effects LLMs have in fac ilitating collaboration, peer feedback, and community engagement.” | est_1, est_4, est_5 | exact | 6.4% (abstract): not printed; 9.6% (abstract): not printed; 8.4% (abstract): not printed; 6.4% (I28): not printed; 8.4% (I29): not printed; 9.6% (I30): not printed | est_1 prints an incidence rate ratio of 0.936 (a 6.4% decrease), est_4 prints 1.096 (a 9.6% increase), and est_5 prints 0.916 (an 8.4% decrease) ⚑ exact, but no stated number is printed in the mapped estimates (note: The abstract frames the effects as increases from gaining access to ChatGPT, whereas the introduction (I28, I29) frames productivity and skill acquisition as decreases from losing access.) |
| A6 | result | These benefits vary significantly by user experience level: novice developers primarily experience productivity gains, whereas more experienced developers benefit more from improved knowledge sharing and accelerated skill acquisition. |  | I33 (p. 4): “We find productivity improvements from using LLMs are most pronounced for less experienced developers, narrowing the productivity gap between novice and experienced developers.” I34 (p. 4): “For more experienced developers, however, ChatGPT’s impacts are even more transformative, significantly enhancing their participation in knowledge sharing and accelerating their rate of skill acquisition.” | est_19, est_20, est_21, est_22, est_23, est_24, est_25, est_26, est_27, est_28, est_29, est_30, est_31, est_32, est_33, est_34, est_35, est_36 | consistent |  |  |
| A7 | result | In addition, we f ind that LLM -assisted learning is highly context dependent, with the greatest benefits observed in technically complex, fragmented, or rapidly evolving contexts. |  | I42 (p. 5): “Lastly, we extend the emerging literature on the context-dependent complementary role of LLM -assisted learning (Gao et al. 2023 ; Hemmer et al. 2024 ; Ye et al. 2023), by demonstrating that the benefits of LLMs for skill development are not evenly distributed across learning contexts.” I43 (p. 5): “We show that LLMs provide the greatest support in contexts where developers face steep learning curves—namely, when engaging with technically complex, poorly documented, or rapidly evolving programming languages.” | est_42, est_43, est_44, est_45, est_46, est_47, est_48, est_49, est_50, est_51, est_52, est_53, est_54, est_55, est_56, est_57, est_58, est_59, est_60, est_61, est_62, est_63, est_64, est_65, est_66, est_67, est_68, est_69 | consistent |  |  (note: The abstract mentions 'fragmented' contexts, whereas the introduction (I43) refers to them as 'poorly documented'.) |
| A8 | result | We show that the productivity effects of LLMs extend beyond direct code generation to include enhanced collaborative learning and knowledge exchange among developers—dynamics that are essential for gaining a holistic understanding of LLMs' impact in OSS. |  | I13 (p. 3): “Together, these three dimensions provide a more holistic, ecosystem -level understanding of how LLMs transform the software development landscape in practice.” I31 (p. 4): “These findings underscore the multidimensional nature of productivity improvements driven by generative AI and illustrates how traditional productivity metrics alone fail to capture the comprehensive value LLMs deliver in software development.” I36 (p. 5): “5 automate routine tasks; they substantially reshape the learning dynamics and collaborative structure of OSS communities, generating long -term value that prior studies focused on productivity have not fully captured.” I38 (p. 5): “First, unlike prior studies that predominantly focus on short -term impacts of LLMs on productivity metrics (e.g., Kreitmeir and Raschky 2024 ; Peng et al. 2023 ), we show that LLMs have the potential to deliver substantial long -term benefits through indirect pathways such as accelerated learning and enhanced collaborative knowledge exchange.” | est_1, est_2, est_3, est_4, est_5, est_6 | consistent | three (I13): exact in est_5.text_quote; 5 (I36): not printed |  |
| A9 | implication | Our findings offer critical managerial implications: strategically deploying LLMs can accelerate novice developers' onboarding and productivity, empower intermediate developers to foster knowledge sharing and collaboration, and support rapid skill acquisition —together enhancing long-term organizational productivity and agility. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_7: In T1, T1 versus C on Productivity, for GHC-covered repositories, at AfterBan (during the ban) — 0.948** (Table 6, col (1) GHC Repos Productivity, row Treatment × AfterBan)
- est_8: In T1, T1 versus C on Productivity, for GHC-covered repositories, at AfterLift (after the ban was lifted) — 0.999 (Table 6, col (1) GHC Repos Productivity, row Treatment × AfterLift)
- est_9: In T1, T1 versus C on Knowledge Sharing, for GHC-covered repositories, at AfterBan (during the ban) — 0.972 (Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterBan)
- est_10: In T1, T1 versus C on Knowledge Sharing, for GHC-covered repositories, at AfterLift (after the ban was lifted) — 1.058 (Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterLift)
- est_11: In T1, T1 versus C on Skill Acquisition, for GHC-covered repositories, at AfterBan (during the ban) — 0.838** (Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterBan)
- est_12: In T1, T1 versus C on Skill Acquisition, for GHC-covered repositories, at AfterLift (after the ban was lifted) — 0.942 (Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterLift)
- est_13: In T1, T1 versus C on Productivity, for Non-GHC-covered repositories, at AfterBan (during the ban) — 0.915** (Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterBan)
- est_14: In T1, T1 versus C on Productivity, for Non-GHC-covered repositories, at AfterLift (after the ban was lifted) — 0.988 (Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterLift)
- est_15: In T1, T1 versus C on Knowledge Sharing, for Non-GHC-covered repositories, at AfterBan (during the ban) — 0.982 (Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterBan)
- est_16: In T1, T1 versus C on Knowledge Sharing, for Non-GHC-covered repositories, at AfterLift (after the ban was lifted) — 1.235 (Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterLift)
- est_17: In T1, T1 versus C on Skill Acquisition, for Non-GHC-covered repositories, at AfterBan (during the ban) — 0.913 (Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterBan)
- est_18: In T1, T1 versus C on Skill Acquisition, for Non-GHC-covered repositories, at AfterLift (after the ban was lifted) — 1.069 (Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterLift)
- est_37: In T1, T1 versus C on Project Initiation, for full sample, at AfterBan (during the ban) — 1.021 (Table A1, col Project Initiation, row Treatment × AfterBan)
- est_38: In T1, T1 versus C on Project Initiation, for full sample, at AfterLift (after the ban was lifted) — 1.099*** (Table A1, col Project Initiation, row Treatment × AfterLift)
- est_39: In T1, T1 versus C on Productivity, for full sample, at Immediate Effect (first week of ban) — 0.913*** (Table A4, col (1) Immediate Effect Productivity, row Treatment × AfterBan)
- est_40: In T1, T1 versus C on Knowledge Sharing, for full sample, at Immediate Effect (first week of ban) — 0.880* (Table A4, col (3) Immediate Effect Knowledge Sharing, row Treatment × AfterBan)
- est_41: In T1, T1 versus C on Skill Acquisition, for full sample, at Immediate Effect (first week of ban) — 0.937 (Table A4, col (5) Immediate Effect Skill Acquisition, row Treatment × AfterBan)
- est_70: In T1, T1 versus C on Productivity, for full sample, at Relative Week (-8) — 1.060 (Table 5, col (1) Productivity, row Relative Week (-8))
- est_71: In T1, T1 versus C on Productivity, for full sample, at Relative Week (-7) — 1.066 (Table 5, col (1) Productivity, row Relative Week (-7))
- est_72: In T1, T1 versus C on Productivity, for full sample, at Relative Week (-6) — 1.013 (Table 5, col (1) Productivity, row Relative Week (-6))
- est_73: In T1, T1 versus C on Productivity, for full sample, at Relative Week (-5) — 1.030 (Table 5, col (1) Productivity, row Relative Week (-5))
- est_74: In T1, T1 versus C on Productivity, for full sample, at Relative Week (-4) — 0.994 (Table 5, col (1) Productivity, row Relative Week (-4))
- est_75: In T1, T1 versus C on Productivity, for full sample, at Relative Week (-3) — 0.986 (Table 5, col (1) Productivity, row Relative Week (-3))
- est_76: In T1, T1 versus C on Productivity, for full sample, at Relative Week (-2) — 0.992 (Table 5, col (1) Productivity, row Relative Week (-2))
- est_77: In T1, T1 versus C on Productivity, for full sample, at Relative Week (+1) — 0.921** (Table 5, col (1) Productivity, row Relative Week (+1))
- est_78: In T1, T1 versus C on Productivity, for full sample, at Relative Week (+2) — 0.971 (Table 5, col (1) Productivity, row Relative Week (+2))
- est_79: In T1, T1 versus C on Productivity, for full sample, at Relative Week (+3) — 0.993 (Table 5, col (1) Productivity, row Relative Week (+3))
- est_80: In T1, T1 versus C on Productivity, for full sample, at Relative Week (+4) — 0.926* (Table 5, col (1) Productivity, row Relative Week (+4))
- est_81: In T1, T1 versus C on Productivity, for full sample, at Relative Week (+5) — 0.987 (Table 5, col (1) Productivity, row Relative Week (+5))
- est_82: In T1, T1 versus C on Productivity, for full sample, at Relative Week (+6) — 0.980 (Table 5, col (1) Productivity, row Relative Week (+6))
- est_83: In T1, T1 versus C on Productivity, for full sample, at Relative Week (+7) — 1.006 (Table 5, col (1) Productivity, row Relative Week (+7))
- est_84: In T1, T1 versus C on Productivity, for full sample, at Relative Week (+8) — 1.058 (Table 5, col (1) Productivity, row Relative Week (+8))
- est_85: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-8) — 1.100 (Table 5, col (2) Knowledge Sharing, row Relative Week (-8))
- est_86: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-7) — 0.998 (Table 5, col (2) Knowledge Sharing, row Relative Week (-7))
- est_87: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-6) — 1.025 (Table 5, col (2) Knowledge Sharing, row Relative Week (-6))
- est_88: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-5) — 0.916 (Table 5, col (2) Knowledge Sharing, row Relative Week (-5))
- est_89: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-4) — 0.991 (Table 5, col (2) Knowledge Sharing, row Relative Week (-4))
- est_90: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-3) — 1.046 (Table 5, col (2) Knowledge Sharing, row Relative Week (-3))
- est_91: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-2) — 0.946 (Table 5, col (2) Knowledge Sharing, row Relative Week (-2))
- est_92: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+1) — 0.898 (Table 5, col (2) Knowledge Sharing, row Relative Week (+1))
- est_93: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+2) — 1.036 (Table 5, col (2) Knowledge Sharing, row Relative Week (+2))
- est_94: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+3) — 0.982 (Table 5, col (2) Knowledge Sharing, row Relative Week (+3))
- est_95: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+4) — 0.990 (Table 5, col (2) Knowledge Sharing, row Relative Week (+4))
- est_96: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+5) — 1.033 (Table 5, col (2) Knowledge Sharing, row Relative Week (+5))
- est_97: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+6) — 1.058 (Table 5, col (2) Knowledge Sharing, row Relative Week (+6))
- est_98: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+7) — 1.209*** (Table 5, col (2) Knowledge Sharing, row Relative Week (+7))
- est_99: In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+8) — 1.106 (Table 5, col (2) Knowledge Sharing, row Relative Week (+8))
- est_100: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-8) — 0.961 (Table 5, col (3) Skill Acquisition, row Relative Week (-8))
- est_101: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-7) — 0.877 (Table 5, col (3) Skill Acquisition, row Relative Week (-7))
- est_102: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-6) — 1.115 (Table 5, col (3) Skill Acquisition, row Relative Week (-6))
- est_103: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-5) — 1.000 (Table 5, col (3) Skill Acquisition, row Relative Week (-5))
- est_104: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-4) — 1.051 (Table 5, col (3) Skill Acquisition, row Relative Week (-4))
- est_105: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-3) — 0.908 (Table 5, col (3) Skill Acquisition, row Relative Week (-3))
- est_106: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-2) — 1.164 (Table 5, col (3) Skill Acquisition, row Relative Week (-2))
- est_107: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+1) — 0.938 (Table 5, col (3) Skill Acquisition, row Relative Week (+1))
- est_108: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+2) — 0.901 (Table 5, col (3) Skill Acquisition, row Relative Week (+2))
- est_109: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+3) — 0.965 (Table 5, col (3) Skill Acquisition, row Relative Week (+3))
- est_110: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+4) — 0.876 (Table 5, col (3) Skill Acquisition, row Relative Week (+4))
- est_111: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+5) — 0.998 (Table 5, col (3) Skill Acquisition, row Relative Week (+5))
- est_112: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+6) — 0.946 (Table 5, col (3) Skill Acquisition, row Relative Week (+6))
- est_113: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+7) — 1.098 (Table 5, col (3) Skill Acquisition, row Relative Week (+7))
- est_114: In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+8) — 1.077 (Table 5, col (3) Skill Acquisition, row Relative Week (+8))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_1 | main | In T1, T1 versus C on Productivity, for full sample, at AfterBan (during the ban) | 0.936*** | A5, A8 |
| est_4 | main | In T1, T1 versus C on Knowledge Sharing, for full sample, at AfterLift (after the ban was lifted) | 1.096** | A5, A8 |
| est_5 | main | In T1, T1 versus C on Skill Acquisition, for full sample, at AfterBan (during the ban) | 0.916* | A5, A8 |
| est_19 | main | In T1, T1 versus C on Productivity, for Novice users, at AfterBan (during the ban) | 0.848*** | A6 |
| est_20 | main | In T1, T1 versus C on Productivity, for Novice users, at AfterLift (after the ban was lifted) | 0.915* | A6 |
| est_21 | main | In T1, T1 versus C on Knowledge Sharing, for Novice users, at AfterBan (during the ban) | 0.852 | A6 |
| est_22 | main | In T1, T1 versus C on Knowledge Sharing, for Novice users, at AfterLift (after the ban was lifted) | 0.950 | A6 |
| est_23 | main | In T1, T1 versus C on Skill Acquisition, for Novice users, at AfterBan (during the ban) | 1.048 | A6 |
| est_24 | main | In T1, T1 versus C on Skill Acquisition, for Novice users, at AfterLift (after the ban was lifted) | 1.138 | A6 |
| est_25 | main | In T1, T1 versus C on Productivity, for Intermediate users, at AfterBan (during the ban) | 0.950 | A6 |
| est_26 | main | In T1, T1 versus C on Productivity, for Intermediate users, at AfterLift (after the ban was lifted) | 0.991 | A6 |
| est_27 | main | In T1, T1 versus C on Knowledge Sharing, for Intermediate users, at AfterBan (during the ban) | 1.033 | A6 |
| est_28 | main | In T1, T1 versus C on Knowledge Sharing, for Intermediate users, at AfterLift (after the ban was lifted) | 1.223** | A6 |
| est_29 | main | In T1, T1 versus C on Skill Acquisition, for Intermediate users, at AfterBan (during the ban) | 0.848** | A6 |
| est_30 | main | In T1, T1 versus C on Skill Acquisition, for Intermediate users, at AfterLift (after the ban was lifted) | 0.945 | A6 |
| est_31 | main | In T1, T1 versus C on Productivity, for Advanced users, at AfterBan (during the ban) | 1.004 | A6 |
| est_32 | main | In T1, T1 versus C on Productivity, for Advanced users, at AfterLift (after the ban was lifted) | 1.071 | A6 |
| est_33 | main | In T1, T1 versus C on Knowledge Sharing, for Advanced users, at AfterBan (during the ban) | 0.954 | A6 |
| est_34 | main | In T1, T1 versus C on Knowledge Sharing, for Advanced users, at AfterLift (after the ban was lifted) | 1.030 | A6 |
| est_35 | main | In T1, T1 versus C on Skill Acquisition, for Advanced users, at AfterBan (during the ban) | 0.891 | A6 |
| est_36 | main | In T1, T1 versus C on Skill Acquisition, for Advanced users, at AfterLift (after the ban was lifted) | 0.816 | A6 |
| est_42 | main | In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for Intermediate users, at AfterBan (during | 1.202 | A7 |
| est_43 | main | In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for Intermediate users, at AfterLift (after | 1.193 | A7 |
| est_44 | main | In T1, T1 versus C on New Programming Language Acquisition: Web Development, for Intermediate users, at AfterBan (during | 0.692* | A7 |
| est_45 | main | In T1, T1 versus C on New Programming Language Acquisition: Web Development, for Intermediate users, at AfterLift (after | 0.743 | A7 |
| est_46 | main | In T1, T1 versus C on New Programming Language Acquisition: System Programming, for Intermediate users, at AfterBan (dur | 0.499** | A7 |
| est_47 | main | In T1, T1 versus C on New Programming Language Acquisition: System Programming, for Intermediate users, at AfterLift (af | 0.593 | A7 |
| est_48 | main | In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for Intermediate users, at AfterBan (d | 2.215 | A7 |
| est_49 | main | In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for Intermediate users, at AfterLift ( | 1.229 | A7 |
| est_50 | main | In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for Intermediate users, at AfterBa | 0.867 | A7 |
| est_51 | main | In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for Intermediate users, at AfterLi | 0.949 | A7 |
| est_52 | main | In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for Intermediate users, at AfterBan ( | 1.664 | A7 |
| est_53 | main | In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for Intermediate users, at AfterLift  | 1.763 | A7 |
| est_54 | main | In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for Intermediate users, at AfterBan (during | 0.355** | A7 |
| est_55 | main | In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for Intermediate users, at AfterLift (after | 0.794 | A7 |
| est_56 | main | In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for full sample, at AfterBan (during the ba | 1.187 | A7 |
| est_57 | main | In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for full sample, at AfterLift (after the ba | 0.906 | A7 |
| est_58 | main | In T1, T1 versus C on New Programming Language Acquisition: Web Development, for full sample, at AfterBan (during the ba | 0.879 | A7 |
| est_59 | main | In T1, T1 versus C on New Programming Language Acquisition: Web Development, for full sample, at AfterLift (after the ba | 1.041 | A7 |
| est_60 | main | In T1, T1 versus C on New Programming Language Acquisition: System Programming, for full sample, at AfterBan (during the | 0.882 | A7 |
| est_61 | main | In T1, T1 versus C on New Programming Language Acquisition: System Programming, for full sample, at AfterLift (after the | 0.794 | A7 |
| est_62 | main | In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for full sample, at AfterBan (during t | 1.234 | A7 |
| est_63 | main | In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for full sample, at AfterLift (after t | 0.709 | A7 |
| est_64 | main | In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for full sample, at AfterBan (duri | 0.908 | A7 |
| est_65 | main | In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for full sample, at AfterLift (aft | 0.889 | A7 |
| est_66 | main | In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for full sample, at AfterBan (during  | 1.026 | A7 |
| est_67 | main | In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for full sample, at AfterLift (after  | 1.013 | A7 |
| est_68 | main | In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for full sample, at AfterBan (during the ba | 0.702* | A7 |
| est_69 | main | In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for full sample, at AfterLift (after the ba | 1.044 | A7 |
| est_2 | main | In T1, T1 versus C on Productivity, for full sample, at AfterLift (after the ban was lifted) | 0.993 | A8 |
| est_3 | main | In T1, T1 versus C on Knowledge Sharing, for full sample, at AfterBan (during the ban) | 0.972 | A8 |
| est_6 | main | In T1, T1 versus C on Skill Acquisition, for full sample, at AfterLift (after the ban was lifted) | 1.013 | A8 |
