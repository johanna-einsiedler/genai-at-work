# The abstract's claims — Empowering Inclusive Work (884a095bea6c)

Two calls run 2026-11-17 12:50 with gemini-3.1-pro-preview, prompt version de773e57b5; 16,211 input and 8,582 output tokens, about $0.14. The abstract as printed in the PDF (p. 2, label); the introduction pp. 2–7 (14,581 characters, ending at heading: 1 Context, Conceptual Framework, and Dat), 95 sentences.

5 sentences, 3 results: 1 with a number, 2 without (2 given one by the introduction); 3 restated in the introduction. Against the record: 1 exact, 1 consistent, 1 partial, 0 none; 9/12 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | How do workers with disabilities perform in the same job as non-disabled workers, and can AIenabled technologies such as modern text-to-speech (TTS) narrow any gaps? |  |  |  |  |  |  |
| A2 | method | We examine the relative performance of deaf or hard-of-hearing (DHH) workers on a major Chinese food-delivery platform, providing the first large-scale productivity comparison of disabled and non-disabled workers, and we evaluate the effects of a TTS tool for DHH workers to call customers. |  |  |  |  |  |  |
| A3 | result | Prior to the tool, DHH workers are slower and receive worse customer ratings, but work more, quit less, and generate higher platform profits. |  | I36 (p. 4): “Prior to the new tool, DHH workers are slightly slower than non-disabled workers (Section 2).” I38 (p. 4): “DHH workers are substantially more likely to experience “left tail” outcomes, with 9% more late deliveries and 31% more bad customer ratings (though bad customer ratings are rare).” I39 (p. 4): “Despite this, DHH workers have substantially higher labor supply: they work 5% more hours per week and are 41% less likely to quit.” I40 (p. 4): “The higher labor supply of DHH workers more than offsets their small efficiency gap, with DHH workers completing more orders per week and generating higher weekly profits for the 2About 8% of Chinese adults have moderate to severe hearing loss (Wang et al., 2025).” I44 (p. 5): “Platform than non-disabled workers.” I81 (p. 6): “Pre-TTS, while DHH workers are less efficient than non-disabled workers, they are more profitable overall.” | E1_main, E3_main, E4_main, E5_main, E6_main, E7_main, E8_main, E9_main, E10_main, E15_main | exact | 2 (I36): exact in E5_main.quote; 9% (I38): exact in E4_main.effect_reported; 31% (I38): exact in E5_main.effect_reported; 5% (I39): rounded in E7_main.effect_reported; 41% (I39): exact in E9_main.effect_reported; 2 (I40): exact in E5_main.quote; 8% (I40): exact in E10_main.quote | 9% matches E4_main, 31% matches E5_main, and 41% matches E9_main |
| A4 | result | After the tool’s sudden introduction mid-sample, difference-indifferences estimates show faster deliveries; substantially fewer bad customer ratings; and higher labor supply, retention, and profits. |  | I52 (p. 5): “DHH work speed improves, driven by faster completion of the trip segment involving customer communication, where they lagged the most previously.” I53 (p. 5): “They also have far fewer late deliveries and bad ratings, with the tool fully eliminating the pre-TTS gap in late deliveries and cutting the gap in bad ratings by two-thirds.” I54 (p. 5): “Orders increase, and so do hours and retention.” I55 (p. 5): “These improvements translate into higher profitability of DHH workers, with Platform gains far larger than costs.” | E20_main, E21_main, E22_main, E23_main, E24_main, E25_main, E26_main, E27_main, E32_main | consistent | two (I53): rounded in E23_main.effect_reported |  ⚑ every stated number printed, but not called exact |
| A5 | result | The tool closes one-third of the disability hourly-pay gap. | one-third | I56 (p. 5): “The tool draws more DHH workers to the Platform, and it narrows the disabled worker pay gap from 10% to under 7%, a decrease of one-third.” | E13_main, E30_main | partial | one (abstract): not printed; 10% (I56): exact in E13_main.effect_reported; 7% (I56): not printed; one (I56): not printed | The 10% initial gap is printed in E13_main, but the claim's core numbers 'under 7%' and 'one-third' are computed quantities derived from the 3.6% effect in E30_main |

## Claims the record does not back in full

- **A5** (partial): “The tool closes one-third of the disability hourly-pay gap.” — The 10% initial gap is printed in E13_main, but the claim's core numbers 'under 7%' and 'one-third' are computed quantities derived from the 3.6% effect in E30_main

## Main estimates no claim rests on

- E2_main: In Food delivery work, DHH workers versus Non-disabled workers on Pickup Time, for full sample, at Pre-TTS — 0.6% (text)
- E11_main: In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for full sample, at Pre-TTS — 5.4% (text)
- E14_main: In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage excluding penalties, for full sample, at Pre-TTS — 9.4% (text)
- E16_main: In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Team workers, at Pre-TTS — 8.7% (text)
- E17_main: In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Gig workers, at Pre-TTS — 0.7% (text)
- E18_main: In Food delivery work, DHH workers versus Non-disabled workers on Order Acceptance Time, for full sample, at DiD (post vs pre) — 0.8% (text)
- E28_main: In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for full sample, at DiD (post vs pre) — 11% (text)
- E29_main: In Food delivery work, DHH workers versus Non-disabled workers on Driver Income (hours data sample), for full sample, at DiD (post vs pre) — 13% (text)
- E50_main: In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Profound HL, at DiD (post vs pre) — 16% (text)
- E51_main: In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Profound HL, at DiD (post vs pre) — 40% (text)
- E53_main: In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Profound HL, at DiD (post vs pre) — 7% (text)
- E57_main: In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Non-profound HL, at DiD (post vs pre) — 6% (text)
- E58_main: In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Non-profound HL, at DiD (post vs pre) — 7% (text)
- E60_main: In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Non-profound HL, at DiD (post vs pre) — 1.3% (text)
- E64_main: In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Profound HL, at Pre-TTS — 48% (text)
- E65_main: In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for Profound HL, at Pre-TTS — 16% (text)
- E66_main: In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Profound HL, at Pre-TTS — 12% (text)
- E70_main: In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Profound HL, at Pre-TTS — 7% (text)
- E71_main: In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Non-profound HL, at Pre-TTS — 14% (text)
- E73_main: In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Non-profound HL, at Pre-TTS — 17% (text)
- E77_main: In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Non-profound HL, at Pre-TTS — 13% (text)
- E86_main: In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Team workers, at DiD (post vs pre) — 8% (text)
- E87_main: In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Gig workers, at DiD (post vs pre) — 15% (text)
- E91_main: In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for low unemployment regions, at DiD (post vs pre) — 14% (text)
- E99_main: In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for low unemployment regions, at DiD (post vs pre) — 17% (text)
- E100_main: In Food delivery work, DHH workers versus DHH workers (Pre-TTS) on DHH Worker Entry, for full sample, at post vs pre — 27.5 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Order Acceptance Time, for full sample, at Pre-TTS | 3.4% | A3 |
| E3_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at Pre-TTS | 4.5% | A3 |
| E4_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for full sample, at Pre-TTS | 9% | A3 |
| E5_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at Pre-TTS | 31% | A3 |
| E6_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for full sample, at Pre-TTS | 1.9% | A3 |
| E7_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for full sample, at Pre-TTS | 4.9% | A3 |
| E8_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for full sample, at Pre-TTS | 4.3% | A3 |
| E9_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at Pre-TTS | 41% | A3 |
| E10_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at Pre-TTS | 5.3% | A3 |
| E15_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for full sample, at Pre-TTS | 12% | A3 |
| E20_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at DiD (post vs pre) | 3.5% | A4 |
| E21_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for full sample, at DiD (post vs pre) | 11% | A4 |
| E22_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at DiD (post vs pre) | 22% | A4 |
| E23_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for full sample, at DiD (post | 1.6% | A4 |
| E24_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for full sample, at DiD (post vs pre) | 10.6% | A4 |
| E25_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for full sample, at DiD (post vs pre) | 3.5% | A4 |
| E26_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at DiD (post vs pre) | 21% | A4 |
| E27_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at DiD (post vs pre) | 11% | A4 |
| E32_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for full sample, at DiD (post vs pre | 17% | A4 |
| E13_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for full sample, at Pre-TTS | 10% | A5 |
| E30_main | main | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for full sample, at DiD (post vs pre) | 3.6% | A5 |
