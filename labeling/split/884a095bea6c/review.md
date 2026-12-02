# Split extraction, a trial — Empowering Inclusive Work (884a095bea6c)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 144,781 input and 73,940 output tokens, about $1.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Food delivery on the Platform | Workers transport food and groceries from restaurants to customers. The platform records administrative data on their work, including time spent at different order stages, customer ratings, hours worked, deliveries completed, attrition, and generated profits. The AI tool's impact is estimated by comparing DHH workers with the tool to non-disabled workers without it over time. | 43,605 newly registered delivery workers (4,284 deaf or hard of hearing and 39,321 non-disabled) | p. 7 ✓ “Delivery workers on the Platform use motorbikes or e-bikes to transport food, groceries, and other items from restaurants, convenience stores, and pharmacies to customers.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Non-disabled workers | Standard app interface without the AI text-to-speech calling feature. | Non-disabled food delivery workers | 39321 | p. 53 ✓ “39,321” | p. 23 ✓ “relative to changes over the same period for non-disabled workers, who do not receive access to the tool” |
| T1 | T1 |  |  | DHH workers with TTS tool | Access to the 'Intelligent Outbound Calling' (IOC) feature, an AI-based text-to-speech system that places automated, natural-sounding voice calls to customers. | Deaf or hard of hearing (DHH) workers | 4284 | p. 53 ✓ “4,284” | p. 21 ✓ “Under the IOC feature, DHH workers make natural-sounding, automated calls to customers. The IOC provides workers with a set of default messages, as well as the option to create and customize messages” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | Order Acceptance Time | minutes | down | performance | duration | productivity_time | worker | administrative timestamps from the app | p. 54 ✓ “Order Acceptance Time: minutes from customer payment to order acceptance” |
| o2 | Pickup Time | minutes | down | performance | duration | productivity_time | worker | administrative timestamps from the app | p. 54 ✓ “Pickup Time: minutes from order acceptance to restaurant pickup” |
| o3 | Delivery Time | minutes | down | performance | duration | productivity_time | worker | administrative timestamps from the app | p. 54 ✓ “Delivery Time: minutes from restaurant pickup to customer delivery” |
| o4 | Orders per Service Hour | orders per hour | up | performance | throughput | productivity_time | worker | calculated from the sum of average minutes spent in each stage | p. 42 ✓ “Orders per Service Hour measures orders completed per service hour, and is calculated as 60 /(t1 + t2 + t3)” |
| o5 | Late Deliveries | count per 10,000 orders | down | performance | error_count | productivity_quality | worker | administrative system flag for deliveries beyond the expected window | p. 54 ✓ “Late Deliveries per 10k orders” |
| o6 | Bad Ratings | count per week | down | performance | error_count | productivity_quality | worker | customer feedback button in the app | p. 54 ✓ “Bad Ratings per Week” |
| o7 | Hours Online | hours | neutral | behaviour |  | other | worker | time the worker is logged into the app | p. 54 ✓ “Hours Online, in hours per week” |
| o8 | Work Days | days | neutral | behaviour |  | other | worker | administrative count of active days per week | p. 54 ✓ “Work Days per week” |
| o9 | Attrition | indicator | down | labour_market |  | employment_hiring | worker | proxy based on having 0 orders for 8 weeks in a row | p. 54 ✓ “Driver attrites from the Platform, 0 or 1” |
| o10 | Total Orders | orders per week | up | performance | output_count | productivity_time | worker | administrative count of completed deliveries | p. 54 ✓ “Total Orders” |
| o11 | Driver Income | CNY per week | up | labour_market |  | wages_earnings | worker | estimated using piece rate and completed orders | p. 54 ✓ “Driver Income, in CNY per week” |
| o12 | Hourly Wage | CNY per hour | up | labour_market |  | wages_earnings | worker | total income divided by hours online | p. 54 ✓ “Hourly Wage, in CNY per hour” |
| o13 | Hourly Wage excluding penalties | CNY per hour | up | labour_market |  | wages_earnings | worker | wage constructed without bad rating monetary deductions | p. 54 ✓ “Hourly Wage, excluding any bad rating penalties from income, in CNY per hour” |
| o14 | Platform Profits | CNY per week | up | performance |  | other | worker | per-order profit times completed orders, minus onboarding and bad ratings cost | p. 54 ✓ “Platform Profits from a driver, in CNY per week” |
| o15 | DHH worker entry | percent change | up | labour_market |  | employment_hiring | worker | group-by-week design of new registrations | p. 25 ✓ “examine the impact of the tool on entry of DHH workers onto the Platform, using a group-by-week design” |
| o16 | Worker surplus | percent of pre-TTS earnings | up | labour_market |  | wages_earnings | worker | sufficient-statistic calculation based on changes in wages and hours | p. 55 ✓ “Worker surplus, % of pre-TTS earnings” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Order Acceptance Time | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e2 | T1 | T1 vs C | o2 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Pickup Time | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e3 | T1 | T1 vs C | o3 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Delivery Time | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e4 | T1 | T1 vs C | o4 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Orders per Service Hour | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e5 | T1 | T1 vs C | o5 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Late Deliveries | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e6 | T1 | T1 vs C | o6 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Bad Ratings | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e7 | T1 | T1 vs C | o7 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Hours Online | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e8 | T1 | T1 vs C | o8 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Work Days | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e9 | T1 | T1 vs C | o9 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Attrition | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e10 | T1 | T1 vs C | o10 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Total Orders | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e11 | T1 | T1 vs C | o11 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Driver Income | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e12 | T1 | T1 vs C | o12 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Hourly Wage | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e13 | T1 | T1 vs C | o13 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Hourly Wage excluding penalties | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e14 | T1 | T1 vs C | o14 | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, t1 versus c1 on Platform Profits | p. 44 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| e15 | T1 | T1 vs C | o15 | full sample |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on DHH worker entry | p. 26 ✓ “the tool increases entry of DHH workers by 27.5%” |
| e16 | T1 | T1 vs C | o16 | full sample |  | ai_vs_no_ai |  | Table 4 | In t1, t1 versus c1 on Worker surplus | p. 55 ✓ “The table reports the welfare gain to DHH workers from the TTS tool” |
| e17 | T1 | T1 vs C | o16 | Workers present pre- and post-TTS |  | ai_vs_no_ai |  | Table 4 | In t1, t1 versus c1 on Worker surplus, for Workers present pre- and post-TTS | p. 55 ✓ “The table reports the welfare gain to DHH workers from the TTS tool” |
| e18 | T1 | T1 vs C | o16 | Profound HL |  | ai_vs_no_ai |  | Table 4 | In t1, t1 versus c1 on Worker surplus, for Profound HL | p. 55 ✓ “The table reports the welfare gain to DHH workers from the TTS tool” |
| e19 | T1 | T1 vs C | o16 | Non-profound HL |  | ai_vs_no_ai |  | Table 4 | In t1, t1 versus c1 on Worker surplus, for Non-profound HL | p. 55 ✓ “The table reports the welfare gain to DHH workers from the TTS tool” |
| e20 | T1 | T1 vs C | o10 | Profound HL |  | ai_vs_no_ai |  | Figure 9 | In t1, t1 versus c1 on Total Orders, for Profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e21 | T1 | T1 vs C | o10 | Non-profound HL |  | ai_vs_no_ai |  | Figure 9 | In t1, t1 versus c1 on Total Orders, for Non-profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e22 | T1 | T1 vs C | o10 | Profound HL vs Non-profound HL |  | interaction |  | Figure 9 | In t1, t1 versus c1 on Total Orders, for Profound HL vs Non-profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e23 | T1 | T1 vs C | o6 | Profound HL |  | ai_vs_no_ai |  | Figure 9 | In t1, t1 versus c1 on Bad Ratings, for Profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e24 | T1 | T1 vs C | o6 | Non-profound HL |  | ai_vs_no_ai |  | Figure 9 | In t1, t1 versus c1 on Bad Ratings, for Non-profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e25 | T1 | T1 vs C | o6 | Profound HL vs Non-profound HL |  | interaction |  | Figure 9 | In t1, t1 versus c1 on Bad Ratings, for Profound HL vs Non-profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e26 | T1 | T1 vs C | o11 | Profound HL |  | ai_vs_no_ai |  | Figure 9 | In t1, t1 versus c1 on Driver Income, for Profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e27 | T1 | T1 vs C | o11 | Non-profound HL |  | ai_vs_no_ai |  | Figure 9 | In t1, t1 versus c1 on Driver Income, for Non-profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e28 | T1 | T1 vs C | o11 | Profound HL vs Non-profound HL |  | interaction |  | Figure 9 | In t1, t1 versus c1 on Driver Income, for Profound HL vs Non-profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e29 | T1 | T1 vs C | o12 | Profound HL |  | ai_vs_no_ai |  | Figure 9 | In t1, t1 versus c1 on Hourly Wage, for Profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e30 | T1 | T1 vs C | o12 | Non-profound HL |  | ai_vs_no_ai |  | Figure 9 | In t1, t1 versus c1 on Hourly Wage, for Non-profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e31 | T1 | T1 vs C | o12 | Profound HL vs Non-profound HL |  | interaction |  | Figure 9 | In t1, t1 versus c1 on Hourly Wage, for Profound HL vs Non-profound HL | p. 50 ✓ “This figure examines how impacts of the TTS tool vary according to disability severity.” |
| e32 | T1 | T1 vs C | o10 | Team worker |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on Total Orders, for Team worker | p. 26 ✓ “Effects are present for team workers (+8%), but are especially large for gig workers (+15%)” |
| e33 | T1 | T1 vs C | o10 | Gig worker |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on Total Orders, for Gig worker | p. 26 ✓ “Effects are present for team workers (+8%), but are especially large for gig workers (+15%)” |
| e34 | T1 | T1 vs C | o10 | Gig worker vs Team worker |  | interaction |  |  | In t1, t1 versus c1 on Total Orders, for Gig worker vs Team worker | p. 26 ✓ “though the difference by work model is not significant ( p = 0.29).” |
| e35 | T1 | T1 vs C | o3 | Team worker |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on Delivery Time, for Team worker | p. 24 ✓ “reductions in delivery time are pronounced and economically similar for both gig workers and team workers.” |
| e36 | T1 | T1 vs C | o3 | Gig worker |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on Delivery Time, for Gig worker | p. 24 ✓ “reductions in delivery time are pronounced and economically similar for both gig workers and team workers.” |
| e37 | T1 | T1 vs C | o5 | High unemployment region |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on Late Deliveries, for High unemployment region | p. 30 ✓ “The tool has no effect on late deliveries in high unemployment regions, while it reduces DHH late deliveries by 14% in low unemployment regions.” |
| e38 | T1 | T1 vs C | o5 | Low unemployment region |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on Late Deliveries, for Low unemployment region | p. 30 ✓ “The tool has no effect on late deliveries in high unemployment regions, while it reduces DHH late deliveries by 14% in low unemployment regions.” |
| e39 | T1 | T1 vs C | o5 | Low unemployment region vs High unemployment region |  | interaction |  |  | In t1, t1 versus c1 on Late Deliveries, for Low unemployment region vs High unemployment region | p. 30 ✓ “we observe a significantly more beneficial effect in low unemployment rate regions.” |
| e40 | T1 | T1 vs C | o10 | Workers present pre- and post-TTS |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on Total Orders, for Workers present pre- and post-TTS | p. 32 ✓ “we perform our DiD analysis restricting the sample to a panel of “stayer” workers... weekly orders and income rise by 10%, while bad ratings fall by 20%.” |
| e41 | T1 | T1 vs C | o11 | Workers present pre- and post-TTS |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on Driver Income, for Workers present pre- and post-TTS | p. 32 ✓ “we perform our DiD analysis restricting the sample to a panel of “stayer” workers... weekly orders and income rise by 10%, while bad ratings fall by 20%.” |
| e42 | T1 | T1 vs C | o6 | Workers present pre- and post-TTS |  | ai_vs_no_ai |  |  | In t1, t1 versus c1 on Bad Ratings, for Workers present pre- and post-TTS | p. 32 ✓ “we perform our DiD analysis restricting the sample to a panel of “stayer” workers... weekly orders and income rise by 10%, while bad ratings fall by 20%.” |
| e43 | T1 | T1 vs C | o10 | full sample | month 1 | ai_vs_no_ai |  | Figure 4 | In t1, t1 versus c1 on Total Orders, at month 1 | p. 45 ✓ “This figure presents an event study analysis of the introduction of the TTS tool” |
| e44 | T1 | T1 vs C | o7 | full sample | month 1 | ai_vs_no_ai |  | Figure 5 | In t1, t1 versus c1 on Hours Online, at month 1 | p. 46 ✓ “This figure is similar to Figure 4, but examines the effects of the TTS tool on DHH workers’ hours online” |
| e45 | T1 | T1 vs C | o11 | full sample | month 1 | ai_vs_no_ai |  | Figure 5 | In t1, t1 versus c1 on Driver Income, at month 1 | p. 46 ✓ “This figure is similar to Figure 4, but examines the effects of the TTS tool on DHH workers’ hours online” |

## b. The exhibits as printed

### Table 1 (p. 53) — Mean Characteristics of DHH and Non-disabled Workers

Cells found on the page: 54/54 (table_cells).

**Panel Panel A: Worker Demographics**

**Panel A: Worker Demographics**
|  | DHH Workers (1) | Non-Disabled Workers (2) | Full Sample (3) | P-Value of Difference (4) |
|---|---|---|---|---|
| Age | 32.8 | 30.3 | 30.5 | 0.00 |
| Male | 92.6% | 90.8% | 91.0% | 0.00 |

**Panel Panel B: Work Model**

**Panel B: Work Model**
|  | DHH Workers (1) | Non-Disabled Workers (2) | Full Sample (3) | P-Value of Difference (4) |
|---|---|---|---|---|
| Team worker | 35.4% | 36.4% | 36.3% | 0.18 |
| Gig worker | 64.6% | 63.6% | 63.7% | 0.18 |

**Panel Panel C: Disability Severity for DHH Workers**

**Panel C: Disability Severity for DHH Workers**
|  | DHH Workers (1) | Non-Disabled Workers (2) | Full Sample (3) | P-Value of Difference (4) |
|---|---|---|---|---|
| Level 1: Profound hearing loss | 53.6% |  |  |  |
| Level 2: Severe hearing loss | 16.5% |  |  |  |
| Level 3: Moderate-Severe hearing loss | 14.2% |  |  |  |
| Level 4: Moderate hearing loss | 15.7% |  |  |  |

**Panel Panel D: Distance & Geography Variables**

**Panel D: Distance & Geography Variables**
|  | DHH Workers (1) | Non-Disabled Workers (2) | Full Sample (3) | P-Value of Difference (4) |
|---|---|---|---|---|
| Driver is in a big city | 36.6% | 32.3% | 32.7% | 0.00 |
| Driver is in Shanghai | 7.27% | 5.58% | 5.75% | 0.00 |
| Driver is in Beijing | 3.60% | 3.36% | 3.38% | 0.40 |
| Driver is in Eastern China | 64.2% | 58.2% | 58.8% | 0.00 |
| Avg. distance bwn. restaurant and customer, in km | 2.24 | 2.16 | 2.17 | 0.00 |
| Unique restaurants served, per week | 73 | 65 | 66 | 0.00 |
| Number of workers | 4,284 | 39,321 | 43,605 |  |
| Number of worker-weeks | 70,301 | 409,769 | 480,070 |  |

*Notes:* Notes: This table provides summary statistics on food-delivery workers on the Platform, both deaf or hard of hearing (DHH) and non-disabled. We use data from the whole sample period of 2021-2023. Column (1) shows DHH worker averages; (2) shows non-disabled worker averages; (3) is the full sample average. Column (4) reports the p-value for the difference in means between DHH and non-disabled workers. The unit of observation is a worker for demographics. In Panel A, age is age upon joining the Platform. In Panel B, Team worker and Gig worker are dummies for a driver’s work model, also called their registration type. Panel C reports the distribution of disability severity among the DHH workers in column 1. Severity follows the official four-level classification (GB/T 26341-2010). Level 1 is profound hearing loss, meaning loss of greater than 90 decibels; Level 2 is severe hearing loss of 81-90 decibels; Level 3 is moderately severe hearing loss of 61-80 decibels; and Level 4 is moderate hearing loss of 41-60 decibels. Level 4 is the lowest level of severity to have a certificate of disability in China. Severity is based on government medical certificates of disability, which are provided by drivers to the Platform. Big cities cover the top 10 cities in China by population: Chongqing, Shanghai, Beijing, Chengdu, Guangzhou, Shenzhen, Wuhan, Tianjin, Xi’an, and Suzhou. Eastern China provinces include: Beijing, Tianjin, Hebei, Shanghai, Jiangsu, Zhejiang, Fujian, Shandong, Guangdong, and Hainan. Location information is missing for 2,904 workers in the full sample (about 7%).

### Table 2 (p. 54) — Descriptive Statistics for Key Outcome Variables, All at the Worker-Week Level

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Efficiency/productivity: Quantity and Quality**

**Panel A: Efficiency/productivity: Quantity and Quality**
|  | Mean (1) | Median (2) | Std. Dev. (3) | Obs. (4) | Workers (5) |
|---|---|---|---|---|---|
| Order Acceptance Time: minutes from customer payment to order acceptance | 3.37 | 2.48 | 9.20 | 464,717 | 42,281 |
| Pickup Time: minutes from order acceptance to restaurant pickup | 11.97 | 11.47 | 6.86 | 464,850 | 42,293 |
| Delivery Time: minutes from restaurant pickup to customer delivery | 14.18 | 13.44 | 5.10 | 465,546 | 42,367 |
| Late Deliveries per 10k orders | 416.44 | 134.23 | 816.42 | 480,070 | 43,605 |
| Bad Ratings per Week | 0.093 | 0.00 | 0.365 | 480,070 | 43,605 |
| Week where worker gets at least one Bad Rating, 0 or 1 | 0.076 | 0.00 | 0.265 | 480,070 | 43,605 |
| Good Ratings per Week | 9.32 | 6.00 | 12.30 | 480,070 | 43,605 |
| Week where worker gets at least one Good Rating, 0 or 1 | 0.816 | 1.00 | 0.387 | 480,070 | 43,605 |

**Panel Panel B: Labor Supply on the Platform**

**Panel B: Labor Supply on the Platform**
|  | Mean (1) | Median (2) | Std. Dev. (3) | Obs. (4) | Workers (5) |
|---|---|---|---|---|---|
| Hours Online, in hours per week | 40.42 | 37.85 | 29.19 | 343,733 | 34,965 |
| Work Days per week | 5.31 | 6.00 | 2.13 | 480,070 | 43,605 |
| Driver attrites from the Platform, 0 or 1 | 0.077 | 0.00 | 0.267 | 456,192 | 40,567 |

**Panel Panel C: Total Output**

**Panel C: Total Output**
|  | Mean (1) | Median (2) | Std. Dev. (3) | Obs. (4) | Workers (5) |
|---|---|---|---|---|---|
| Total Orders | 152.39 | 127.00 | 141.52 | 480,070 | 43,605 |
| Peak Hour Orders | 90.92 | 76.00 | 88.42 | 480,070 | 43,605 |
| Total Orders, restrict to Team drivers only | 212.35 | 205.00 | 146.18 | 272,986 | 15,828 |
| Total Orders, restrict to Gig drivers only | 73.35 | 42.00 | 85.28 | 207,084 | 27,777 |

**Panel Panel D: Income, Wages, and Profits**

**Panel D: Income, Wages, and Profits**
|  | Mean (1) | Median (2) | Std. Dev. (3) | Obs. (4) | Workers (5) |
|---|---|---|---|---|---|
| Driver Income, in CNY per week | Confid. | Confid. | Confid. | 480,070 | 43,605 |
| Driver Income, restrict to weeks with hours data, in CNY per week | Confid. | Confid. | Confid. | 343,733 | 34,965 |
| Hourly Wage, in CNY per hour | Confid. | Confid. | Confid. | 342,061 | 34,909 |
| Hourly Wage, excluding any bad rating penalties from income, in CNY per hour | Confid. | Confid. | Confid. | 342,061 | 34,909 |
| Platform Profits from a driver, in CNY per week | Confid. | Confid. | Confid. | 480,070 | 43,605 |

*Notes:* Notes: This table summarizes weekly work outcomes for workers on the Platform. We use data from the whole sample period of 2021-2023. The unit of observation is a worker-week. Outcome definitions and grouping into the four categories are the same as in Figure 1. The “Confid.” marking indicates that certain summary statistics cannot be shared due to confidentiality requirements. An observation in column 4 is a worker-week. The attrition outcome has fewer observations than other outcomes because it excludes the last 7 weeks of 2023: since attrition is defined as 8 consecutive weeks of no activity, the last week in which an attrition decision can be observed is the 8th-to-last week of the sample. Appendix Table A.2 presents summary statistics separately for DHH and non-disabled workers. Appendix Table A.3 presents summary statistics separately for gig and team workers.

### Table 3 (p. 55) — Sources of Pre-TTS Profit Differences and of Profit Impact of the TTS Tool

Cells found on the page: 6/6 (table_cells).

**Panel Panel A: Sources of Pre-TTS Profit Differences**

**Panel A: Sources of Pre-TTS Profit Differences**
|  | Component Share |
|---|---|
| Orders | 85% |
| Bad Ratings | -4% |
| Onboarding | 19% |

**Panel Panel B: Sources of Profit Impact**

**Panel B: Sources of Profit Impact**
|  | Component Share |
|---|---|
| Orders | 93% |
| Bad Ratings | 2% |
| Onboarding | 5% |

*Notes:* Notes: Profit has three components as in equation (1): profit from orders (order revenue minus wage payments), penalty from bad ratings, and onboarding cost. To assess the relative importance of each component, we convert all three to a common CNY scale. For each component j, we multiply the estimated percentage difference ˆβj—from Figure 1 for Panel A and from Figure 3 for Panel B—by the component’s signed average profit contribution ¯yj (negative for bad-rating penalties and onboarding costs) to obtain an implied CNY impact ∆yj = ˆβj · ¯yj. Each component’s share is its implied CNY impact divided by the sum across all three components.

### Table 4 (p. 55) — Worker Surplus from the TTS Tool: Sufficient-Statistic Calculations

Cells found on the page: 10/10 (table_cells).

**Panel Panel A: Excluding amenity changes**

**Panel A: Excluding amenity changes**
|  | Worker surplus, % of pre-TTS earnings |
|---|---|
| Baseline | 3.9 (1.5) |
| Workers present pre- and post-TTS | 3.6 (1.6) |

**Panel Panel B: Including amenity changes**

**Panel B: Including amenity changes**
|  | Worker surplus, % of pre-TTS earnings |
|---|---|
| η = 1 | 11.7 (4.1) |
| η = 1.5 | 7.7 (2.7) |
| η = 2 | 5.7 (2.0) |

**Panel Panel C: By disability severity, excluding amenity changes**

**Panel C: By disability severity, excluding amenity changes**
|  | Worker surplus, % of pre-TTS earnings |
|---|---|
| Profound HL | 7.4 (2.4) |
| Non-profound HL | 1.3 (1.8) |

*Notes:* Notes: The table reports the welfare gain to DHH workers from the TTS tool, expressed as a percent of their pre-TTS weekly earnings, with delta-method standard errors in parentheses. Each entry applies equation (4) to the effects of the TTS tool on hourly wages and on weekly hours online, estimated separately for each row; the overall effects are reported in Figure 3 and those by disability severity in Figure 9. The estimates for workers present pre- and post-TTS—i.e., restricting to workers with at least one week of data both before and after the tool—are from column 5 of Appendix Table A.6. Panels A and C assume the tool benefits workers only through the higher hourly wage—i.e., that it does not change the amenity value of Platform work—so that the entire increase in hours is movement along a fixed labor supply curve to the Platform; this makes these estimates lower bounds on the welfare gain. Panel B allows the tool to also raise the non-pecuniary value of Platform work, such as by reducing stress and difficult customer interactions. Here η denotes the elasticity of weekly hours on the Platform with respect to the hourly return to Platform work: our wage and hours estimates imply η ≈ 2.9, above existing estimates for ride-hail drivers and other workers with flexible hours, which mostly lie between about one and two (see Appendix E.4), and Panel B attributes the excess increase in hours to improved amenities.

### Figure 1 (p. 44) — Pre-TTS Differences in Workplace Outcomes Between DHH and Non-Disabled Workers

This figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period. Each bar represents a percentage difference associated with being a DHH worker.

### Figure 2 (p. 45) — Pre-TTS Tenure-Productivity Curves: Time Spent on Different Parts of the Order on Months of Tenure

This figure examines how mean worker speed at different stages of the delivery process varies with worker tenure on the Platform.

### Figure 3 (p. 46) — The Impact of the TTS Tool on the Outcomes of DHH Workers

This figure shows DiD estimates of the impact of the TTS tool on DHH workers.

### Figure 4 (p. 47) — Event Study Analysis: Effects of the TTS Tool on Productivity

This figure presents an event study analysis of the introduction of the TTS tool on productivity variables.

### Figure 5 (p. 48) — Event Study Analysis: Effects of the TTS Tool on Hours, Income, Wages, and Profits

This figure examines the effects of the TTS tool on DHH workers’ hours online, income, wages, and Platform profits using an event study.

### Figure 6 (p. 49) — Tenure-Productivity Curves on Number of Orders Completed, Before and After the TTS Tool

This figure plots the average number of orders completed as a function of months of tenure before and after the introduction of the TTS tool.

### Figure 7 (p. 50) — Tenure-Productivity Curves in Bad Ratings, Before and After the TTS Tool

This figure plots the average bad ratings per 10,000 orders as a function of months of tenure before and after the TTS tool.

### Figure 8 (p. 51) — Survival Curves: Before and After the TTS Tool

This figure shows survival curves, measuring the fraction of workers remaining active on the Platform over time.

### Figure 9 (p. 52) — Heterogeneous Treatment Effects of the TTS Tool by Disability Severity

This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.

### Numbers stated in the text

- p. 3 ✓ “About 1 in 6 people worldwide have a significant disability (World Health Organization, 2023).” — global prevalence of disability
- p. 4 ✓ “About 8% of Chinese adults have moderate to severe hearing loss (Wang et al., 2025).” — prevalence of hearing loss in China
- p. 4 ✓ “China’s rate is broadly in line with the World Health Organization (2025) global prevalence rate of 5% for disabling hearing loss (i.e., hearing loss of more than 35 decibels).” — global prevalence of disabling hearing loss
- p. 4 ✓ “Chen et al. (2024b) report that there are nearly 100,000 registered DHH couriers in China.” — number of registered DHH couriers in China
- p. 4 ✓ “Rates of US hearing impairment vary, from 3.7% of all Americans (Erickson et al., 2026) to 13% of US adults with some impairment (Madans et al., 2021).” — prevalence of US hearing impairment
- p. 4 ✓ “This gap is especially pronounced in the final stage of order fulfillment—delivery (i.e., leaving the restaurant to customer drop-off), which involves interaction with customers—where DHH workers are 5% slower.” — DHH delivery time gap
- p. 4 ✓ “DHH workers are substantially more likely to experience “left tail” outcomes, with 9% more late deliveries and 31% more bad customer ratings (though bad customer ratings are rare).” — pre-TTS differences in late deliveries and bad ratings
- p. 4 ✓ “Despite this, DHH workers have substantially higher labor supply: they work 5% more hours per week and are 41% less likely to quit.” — pre-TTS differences in labor supply and retention
- p. 5 ✓ “However, because DHH workers work slower, receive more bad ratings, and work more hours relative to income earned, they earn 10% less per hour than non-disabled workers, broadly similar to disability wage gaps in other settings.” — pre-TTS wage gap for DHH workers
- p. 5 ✓ “The tool draws more DHH workers to the Platform, and it narrows the disabled worker pay gap from 10% to under 7%, a decrease of one-third.” — tool's effect on narrowing pay gap
- p. 5 ✓ “Sufficient-statistic welfare calculations imply that DHH workers gain the equivalent of 4–12% of pre-TTS earnings, so the tool’s benefits are shared between the Platform and workers.” — estimated welfare gains from the tool
- p. 7 ✓ “Together, the two main Chinese platforms engage around 10 million delivery workers at a time (Lin, 2025).” — number of workers across platforms
- p. 7 ✓ “The overall Chinese gig economy engages around 200 million workers, larger than the entire US labor market (The Economist, 2025).” — total size of Chinese gig economy workforce
- p. 8 ✓ “For one of the two major platforms, it was publicly reported that, as of end-2025, 80% of its roughly 15,000 active disabled workers were DHH (Minsheng Weekly, 2026).” — proportion of disabled platform workers who are DHH
- p. 10 ✓ “On average, about 20% of gig workers’ orders come from the system, while the remaining 80% are manually selected by the workers themselves.” — proportion of gig orders assigned versus selected
- p. 10 ✓ “The max number of concurrent orders starts at a baseline of 3, with an upper limit of 13 for gig workers and 20 for team workers.” — order assignment limits based on work model
- p. 10 ✓ “Typically, experienced workers handle an average of six concurrent orders, while high-performing workers can manage even more, often reaching around ten concurrent orders.” — average concurrent order handling capabilities
- p. 11 ✓ “The panel covers workers who register on the Platform in 2021-2023 and complete at least one week of work, and includes all 4,284 team or gig workers who report DHH as their only disability, as well as nearly 40,000 non-disabled workers randomly sampled from the same population.” — sample size of panel data
- p. 11 ✓ “Beyond team and gig, a small share of workers on the Platform (we believe less than 5%) fall into a third work model called preferred gig.” — proportion of workers outside gig and team models
- p. 12 ✓ “Instead, we proxy whether someone exits the Platform based on having 0 orders for 8 weeks in a row.” — definition for classifying attrition
- p. 13 ✓ “Second, the recruiting and onboarding cost of a new worker, c, is assumed based on our discussions with the Platform to be 400 CNY (Chinese yuan; 7 CNY ≈ 1 USD during our data period).” — assumed cost of onboarding a worker
- p. 13 ✓ “Based on discussions with the Platform, we assign k to be 100 CNY, with k intending to capture the full costs of negative reviews, including effects on customer retention and reputational spillovers, net of the penalty paid by drivers to the Platform.” — estimated cost penalty of bad ratings to the platform
- p. 13 ✗ “Compared to non-disabled workers, DHH workers are slightly older (mean age 33 vs. 30 for non-disabled) and more likely to be male (93% vs. 91%), but are similar in work models: among both DHH and non-disabled workers, about 35% are team workers.” — demographic differences between DHH and non-disabled workers
- p. 14 ✓ “Panel C shows the distribution of disability severity among DHH workers, with 54% having profound hearing loss (Level 1 in the Chinese system).” — severity distribution of DHH workers
- p. 14 ✓ “The standard deviation is large at 142, indicating considerable variation in total deliveries.” — variation in weekly delivery volume
- p. 14 ✓ “Peak-hour orders, which occur during high-demand times, account for 91 deliveries per worker-week, indicating that a substantial share of total orders happens during peak times.” — average peak-hour deliveries per week
- p. 14 ✓ “Team-based workers complete significantly more deliveries on average (212) compared to gig workers (73), reflecting the full-time nature of team-based work.” — delivery volume differences between work models
- p. 14 ✓ “Average order duration in our data is about half an hour, with mean times of 3.4 minutes for order acceptance, 12 minutes for pickup, and 14 minutes for delivery.” — average time split for fulfilling an order
- p. 14 ✓ “Per 10,000 orders, the late delivery rate is 416, meaning 4% of orders are substantially delayed.” — average rate of late deliveries
- p. 14 ✓ “The bad rating rate per 10,000 orders is 9.6, meaning only about 1 in 1,000 orders yields a bad rating.” — average rate of bad customer ratings
- p. 14 ✓ “Workers spend an average of 40 hours online per week.” — average hours available per week
- p. 14 ✓ “The high standard deviation of 29 hours reflects wide dispersion across drivers.” — dispersion of work hours
- p. 14 ✓ “The median number of workdays per week is 6, though the average is lower at 5.3, suggesting that while many workers work full weeks, others participate part-time or intermittently.” — number of days worked per week
- p. 14 ✓ “Average hours are 58 for team workers and 23 for gig workers, as seen in Appendix Table A.3.” — average weekly hours based on registration type
- p. 14 ✓ “The weekly attrition rate on the Platform is 8% for the new drivers we study, with a high share quitting in the first few months.” — average weekly quit rate for new drivers
- p. 16 ✓ “For the initial stage of order acceptance (i.e., from order initiation by the consumer to order assignment or acceptance by the worker), DHH workers take 3.4% longer than non-disabled workers.” — DHH gap in order acceptance time
- p. 16 ✓ “For the second stage of pickup (i.e., from order acceptance to picking up the order at the restaurant), there is no difference between DHH and non-disabled workers.” — DHH gap in pickup time
- p. 16 ✓ “DHH workers are actually 0.6% faster, but it is highly statistically insignificant.” — DHH difference in pickup speed
- p. 17 ✓ “The largest gap occurs in the final stage, from leaving the restaurant to delivering the order to the customer: DHH workers take 4.5% longer, which is about 40 seconds more.” — DHH gap in customer delivery time
- p. 17 ✓ “Overall, DHH workers do 1.9% fewer orders per service hour than non-disabled workers.” — overall efficiency gap for DHH workers
- p. 17 ✓ “Figure 1 shows that DHH workers have 9% more late deliveries, defined as deliveries beyond the expected window, than non-disabled workers.” — DHH gap in late deliveries
- p. 17 ✓ “This works out to DHH workers having an extra 33 late deliveries per 10,000 orders.” — absolute difference in late deliveries for DHH
- p. 17 ✓ “DHH workers receive more bad ratings than non-disabled workers: 0.15 per week versus 0.10, a gap of 47% relative to the non-disabled mean.” — DHH gap in bad rating weekly frequency
- p. 18 ✓ “Figure 1 shows that DHH workers work 4.9% more hours per week than non-disabled workers, conditional on controls, equivalent to an extra two hours per week.” — DHH gap in weekly hours online
- p. 18 ✓ “However, days worked per week—which does not suffer from missing data—points to the same conclusion: DHH workers work 4.3% more days per week (s.e. = 1.0%), equivalent to an extra 0.2 days per week.” — DHH gap in work days per week
- p. 18 ✓ “Beyond working more hours and days, Figure 1 shows that DHH workers are 41% less likely to quit the Platform than non-disabled workers, conditional on observables, in a linear probability model.” — DHH gap in attrition likelihood
- p. 18 ✓ “To benchmark magnitudes for retention, research across numerous firms shows that workers hired via employee referral are less likely to quit than workers hired through other means (Hoffman and Stanton, 2025), with differences around 10-15% for low-skill workers (Burks et al., 2015).” — comparison benchmark for retention rates
- p. 19 ✓ “DHH workers do 5.3% more orders than non-disabled workers, equivalent to an extra 8 orders per week.” — DHH gap in completed orders per week
- p. 19 ✓ “Among team workers, DHH workers complete 8.7% more orders per week than non-disabled workers, about 18 additional orders.” — DHH order gap among team workers
- p. 19 ✓ “Among gig drivers, the difference is 0.7% and statistically insignificant.” — DHH order gap among gig drivers
- p. 19 ✓ “Figure 1 shows that, in line with doing more orders per week, DHH workers earn 5.4% more in weekly gross income relative to non-disabled workers.” — DHH gap in weekly gross income
- p. 19 ✓ “Not accounting for bad rating penalties, disabled workers earn 9.4% lower hourly wages.” — DHH hourly wage gap without penalty
- p. 19 ✓ “When penalties from bad ratings are incorporated, the hourly wage gap widens slightly to 10.2%.” — DHH hourly wage gap with penalty
- p. 20 ✓ “These estimates are broadly in line with those in Forth and Jones (2025), who estimate a disability hourly pay gap of 6.8% within firm for a representative sample of firms in England and Wales.” — benchmark disability pay gap
- p. 20 ✓ “Overall, that DHH workers have more bad ratings only accounts for about one-tenth of the 10% wage gap.” — impact of bad ratings on wage gap
- p. 20 ✓ “Estimated hourly wage gaps range from 2.4% to 3.9%, with the lower end from column (3), which controls for occupation and industry fixed effects and is thus most analogous to our within-Platform analyses.” — benchmark US disability wage gaps
- p. 20 ✓ “DHH workers also face an employment gap of 8–9 percentage points (pp) relative to non-disabled workers (Panel A).” — US disability employment gap benchmark
- p. 20 ✓ “Turning last to Platform profits, DHH workers generate 12% more profit per week than non-disabled workers.” — DHH gap in platform profits generated
- p. 20 ✓ “The main source of DHH profitability is they do more orders per week, accounting for 85% of the profit gap.” — order volume contribution to profit difference
- p. 20 ✓ “We split by DHH workers with profound HL (Level 1 in Chinese system; 54% of the sample) and DHH workers with non-profound HL (Levels 2-4).” — sample composition based on hearing loss severity
- p. 20 ✗ “Starting with efficiency, profound HL workers get 48% more bad ratings than non-disabled workers, whereas non-profound HL DHH workers get 14% more bad ratings than non-disabled workers.” — bad rating gap variations by severity
- p. 21 ✓ “There is no difference between non-profound HL workers and non-disabled workers in late deliveries, whereas profound HL workers have 16% more late deliveries.” — late delivery variations by severity
- p. 21 ✓ “Turning to labor supply, the overall DHH hours advantage is driven by non-profound HL workers, who work 17% more hours per week than non-disabled workers.” — hours worked gap by non-profound HL workers
- p. 21 ✓ “Profound HL workers work 12% fewer hours per week than non-disabled workers.” — hours worked gap by profound HL workers
- p. 21 ✓ “Both groups earn lower hourly wages than non-disabled workers, but, interestingly, the wage gap is larger for non-profound HL workers (a 13% gap vs. a 7% gap).” — wage gap variations by severity
- p. 21 ✓ “The tool was developed in-house at the Platform by around 3 software engineers during off time over several months.” — engineering cost to develop the TTS tool
- p. 24 ✓ “Figure 3 shows that the tool led to an improvement in DHH worker speed, with orders per service hour increasing by 1.6%.” — tool's impact on orders per service hour
- p. 24 ✓ “Delivery time decreases by 3.5% for DHH workers, closing roughly 3/4 of the pre-TTS gap of 4.5%.” — tool's impact on delivery time
- p. 24 ✓ “There is also a small 0.8% reduction in order acceptance time and no meaningful effect on pickup time.” — tool's impact on order acceptance and pickup
- p. 24 ✓ “The impact of the tool on substantially late deliveries is even larger, with an 11% reduction for DHH workers.” — tool's impact on late deliveries
- p. 24 ✓ “Figure 3 shows the tool has a large effect on bad ratings, reducing them by 22%.” — tool's impact on bad customer ratings
- p. 24 ✓ “This closes roughly 2/3 of the pre-TTS gap of 31%.” — closure proportion of the bad ratings gap
- p. 24 ✓ “For example, the tool reduces the chance of receiving any bad ratings in a week by around 20%.” — tool's impact on the likelihood of bad ratings
- p. 25 ✓ “The tool increases DHH weekly hours online by 10.6%, roughly tripling the pre-TTS hours gap of 4.9%.” — tool's impact on weekly hours online
- p. 25 ✓ “The tool increases work days per week by 3.5%, which is significant, but most of the increase in hours comes from an increase in hours per day.” — tool's impact on work days per week
- p. 25 ✓ “The tool further reduces DHH attrition from the Platform by 21%, further expanding the pre-TTS gap of 41% by half.” — tool's impact on reducing attrition
- p. 25 ✓ “Appendix E.3 shows that the tool increases entry of DHH workers by 27.5%.” — tool's impact on new DHH worker entry
- p. 26 ✓ “Figure 3 shows that the tool increases DHH weekly orders by 11%.” — tool's impact on completed orders
- p. 26 ✓ “Pre-TTS, DHH workers do 5% more orders than non-disabled workers, so the tool extends this initial advantage.” — baseline order advantage vs total impact
- p. 26 ✓ “Effects are present for team workers (+8%), but are especially large for gig workers (+15%), though the difference by work model is not significant ( p = 0.29).” — differential order volume effects by work model
- p. 26 ✓ “Following the introduction of IOC, weekly gross income earned by DHH workers increases by 11% relative to non-disabled workers.” — tool's impact on weekly gross income
- p. 26 ✓ “Hourly wages also rise for DHH workers, though by a more modest magnitude of 3.6%.” — tool's impact on hourly wages
- p. 26 ✓ “Net weekly profit generated per DHH worker increases by 17%, a sizable and statistically significant effect.” — tool's impact on per-worker profitability
- p. 26 ✓ “Order volume alone accounts for 93% of the profit impact, with reduced attrition and fewer bad ratings contributing only 5% and 2%, respectively.” — drivers behind the profit increase
- p. 27 ✓ “Under this assumption, the 17% improvement in DHH worker profitability implies roughly $163k USD per month in additional platform profit.” — dollar value estimate of the total profit gain
- p. 27 ✓ “We conservatively assume that each engineer spent 10 hours per week for three months, implying a total time investment of 390 hours—less than 0.2 annual FTE—and thus no more than about $20,000 USD in labor cost.” — development cost and hours spent on tool
- p. 27 ✓ “Under a simple comparison of benefits and costs, the tool pays for itself in less than a month: specifically, in 20/163 months, or about 4 days.” — tool's implied payback period
- p. 27 ✓ “Even under substantial displacement—e.g., δ = 0.5, implying that half of additional DHH orders come at the expense of non-DHH workers—the tool would still generate roughly $82k USD per month in additional profits and pay for itself in about 1 week.” — adjusted return assuming order displacement
- p. 27 ✓ “Even with δ = 0.75, the tool would still pay for itself in about 2 weeks.” — payback period with high order displacement assumption
- p. 28 ✓ “Under this calculation, DHH welfare increases by 3.9% relative to pre-TTS Platform earnings, primarily driven by (i), as shown in Panel A of Table 4.” — baseline worker welfare gain estimate
- p. 28 ✓ “We estimate the tool increases DHH welfare by 5.7% to 11.7% of pre-TTS Platform earnings (Panel B of Table 4).” — adjusted welfare gain considering amenity value changes
- p. 28 ✓ “Excluding pickup time, the outcome where there was no effect of the tool, there is significant heterogeneity by pre-TTS tenure or pre-TTS productivity for only 3 of 26 outcomes.” — lack of heterogeneity along tenure or prior productivity
- p. 29 ✓ “Profound HL workers, who are 54% of DHH workers in our sample, cannot hear even shouted speech.” — proportion of sample with profound hearing loss
- p. 29 ✓ “Orders per week increase by 6% for non-profound HL workers, but by 16% for profound HL workers, with a p-value of 0 .08 on the difference.” — differential impact on orders by disability severity
- p. 29 ✓ “Bad ratings decrease by 7% for non-profound HL workers, but decrease by 40% for profound HL workers ( p = 0 .02).” — differential impact on bad ratings by disability severity
- p. 29 ✓ “While statistical significance is sometimes borderline on differences, the differences are economically quite sizable, e.g., wages go up by around 1.3% for non-profound but by 7% for profound HL workers.” — differential impact on hourly wages by severity
- p. 30 ✓ “Exploiting that our Platform operates nationwide, we split China’s 31 provincial-level administrative regions into high and low unemployment regions, where the 2021 average unemployment rates were 3.6% and 2.5%, respectively.” — split by local unemployment characteristics
- p. 30 ✓ “On the 13 variables where we detect significant positive effects of the tool (i.e., excluding pickup time), in 6 of 13 variables, we observe a significantly more beneficial effect in low unemployment rate regions.” — favorable impacts linked to local labor markets
- p. 30 ✓ “The tool has no effect on late deliveries in high unemployment regions, while it reduces DHH late deliveries by 14% in low unemployment regions.” — impact variation on late deliveries based on region
- p. 30 ✓ “DHH driver income increases by 17% in low unemployment regions, but is not significantly affected in high unemployment regions.” — regional difference in income gain
- p. 31 ✓ “This is unlikely to be quantitatively important for non-disabled worker outcomes because the share of DHH workers on the Platform is small (i.e., less than 1% of workers on the Platform).” — size of DHH segment overall relative to potential displacement
- p. 31 ✓ “In the restricted sample, the tool drives significant improvements: orders per week increase by 13%, weekly income rises by 13%, and delivery time decreases by 2 .6%.” — effects estimated within sample containing hours data
- p. 32 ✓ “Using the resulting sample of 2,354 DHH and 2,354 non-disabled workers, we re-do our DiD in the matched sample.” — sample size in matched robustness test
- p. 32 ✓ “We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” — robust estimates under matching
- p. 34 ✓ “The reduction in bad ratings intensifies from 22% to 25%, the increase in output per hour grows from 1.6% to 2.1%, and the increases in weekly orders and income each grow from 11% to 13%.” — strengthened impact size excluding transition phase
- p. 36 ✓ “By 2050, roughly 10% of the world’s population will have disabling hearing loss (World Health Organization, 2025).” — future global demographic prevalence of hearing loss

## c. The estimates mapped to the estimands

### e1 — In t1, t1 versus c1 on Order Acceptance Time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1_1 | main | text | DiD regression |  | 3.37 |  |  |  |  |  | -0.8% | -0.8 | regression_coefficient | percent |  |  |  |  |  | worker | p. 24 ✓ “There is also a small 0.8% reduction in order acceptance time and no meaningful effect on pickup time.” |  |

*Why est_e1_1 is the main estimate:* Main result quoted in text

### e2 — In t1, t1 versus c1 on Pickup Time

*No estimate mapped.*

### e3 — In t1, t1 versus c1 on Delivery Time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3_1 | main | text | DiD regression |  | 14.18 |  |  |  |  |  | -3.5% | -3.5 | regression_coefficient | percent |  |  |  |  |  | worker | p. 24 ✓ “Delivery time decreases by 3.5% for DHH workers, closing roughly 3/4 of the pre-TTS gap of 4.5%.” |  |
| est_e3_2 | robustness | text | DiD restricted to sample with hours data |  |  |  |  |  |  |  | -2.6% | -2.6 | regression_coefficient | percent |  |  |  |  |  | worker | p. 31 ✓ “In the restricted sample, the tool drives significant improvements: orders per week increase by 13%, weekly income rises by 13%, and delivery time decreases by 2 .6%.” |  |

*Why est_e3_1 is the main estimate:* Main result quoted in text

### e4 — In t1, t1 versus c1 on Orders per Service Hour

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e4_1 | main | text | DiD regression |  |  |  |  |  |  |  | 1.6% | 1.6 | regression_coefficient | percent |  |  |  |  |  | worker | p. 24 ✓ “Figure 3 shows that the tool led to an improvement in DHH worker speed, with orders per service hour increasing by 1.6%.” |  |
| est_e4_2 | robustness | text | DiD excluding transition period |  |  |  |  |  |  |  | 2.1% | 2.1 | regression_coefficient | percent |  |  |  |  |  | worker | p. 34 ✓ “The reduction in bad ratings intensifies from 22% to 25%, the increase in output per hour grows from 1.6% to 2.1%, and the increases in weekly orders and income each grow from 11% to 13%.” |  |

*Why est_e4_1 is the main estimate:* Main result quoted in text

### e5 — In t1, t1 versus c1 on Late Deliveries

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5_1 | main | text | DiD regression |  | 416.44 |  |  |  |  |  | -11% | -11 | regression_coefficient | percent |  |  |  |  |  | worker | p. 24 ✓ “The impact of the tool on substantially late deliveries is even larger, with an 11% reduction for DHH workers.” |  |

*Why est_e5_1 is the main estimate:* Main result quoted in text

### e6 — In t1, t1 versus c1 on Bad Ratings

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e6_1 | main | text | DiD regression |  | 0.093 |  |  |  |  |  | -22% | -22 | regression_coefficient | percent |  |  |  |  |  | worker | p. 24 ✓ “Figure 3 shows the tool has a large effect on bad ratings, reducing them by 22%.” |  |
| est_e6_2 | robustness | text | DiD in matched sample |  |  |  |  |  |  |  | -20% | -20 | regression_coefficient | percent |  |  |  |  |  | worker | p. 32 ✓ “Using the resulting sample of 2,354 DHH and 2,354 non-disabled workers, we re-do our DiD in the matched sample. ... We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” |  |
| est_e6_3 | robustness | text | DiD excluding transition period |  |  |  |  |  |  |  | -25% | -25 | regression_coefficient | percent |  |  |  |  |  | worker | p. 34 ✓ “The reduction in bad ratings intensifies from 22% to 25%, the increase in output per hour grows from 1.6% to 2.1%, and the increases in weekly orders and income each grow from 11% to 13%.” |  |

*Why est_e6_1 is the main estimate:* Main result quoted in text

### e7 — In t1, t1 versus c1 on Hours Online

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e7_1 | main | text | DiD regression |  | 40.42 |  |  |  |  |  | 10.6% | 10.6 | regression_coefficient | percent |  |  |  |  |  | worker | p. 25 ✓ “The tool increases DHH weekly hours online by 10.6%, roughly tripling the pre-TTS hours gap of 4.9%.” |  |

*Why est_e7_1 is the main estimate:* Main result quoted in text

### e8 — In t1, t1 versus c1 on Work Days

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e8_1 | main | text | DiD regression |  | 5.31 |  |  |  |  |  | 3.5% | 3.5 | regression_coefficient | percent |  |  |  |  |  | worker | p. 25 ✓ “The tool increases work days per week by 3.5%, which is significant, but most of the increase in hours comes from an increase in hours per day.” |  |

*Why est_e8_1 is the main estimate:* Main result quoted in text

### e9 — In t1, t1 versus c1 on Attrition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9_1 | main | text | Linear probability model |  | 0.077 |  |  |  |  |  | -21% | -21 | regression_coefficient | percent |  |  |  |  |  | worker | p. 25 ✓ “The tool further reduces DHH attrition from the Platform by 21%, further expanding the pre-TTS gap of 41% by half.” |  |

*Why est_e9_1 is the main estimate:* Main result quoted in text

### e10 — In t1, t1 versus c1 on Total Orders

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e10_1 | main | text | DiD regression |  | 152.39 |  |  |  |  |  | 11% | 11 | regression_coefficient | percent |  |  |  |  |  | worker | p. 26 ✓ “Figure 3 shows that the tool increases DHH weekly orders by 11%.” |  |
| est_e10_2 | robustness | text | DiD restricted to sample with hours data |  |  |  |  |  |  |  | 13% | 13 | regression_coefficient | percent |  |  |  |  |  | worker | p. 31 ✓ “In the restricted sample, the tool drives significant improvements: orders per week increase by 13%, weekly income rises by 13%, and delivery time decreases by 2 .6%.” |  |
| est_e10_3 | robustness | text | DiD in matched sample |  |  |  |  |  |  |  | 10% | 10 | regression_coefficient | percent |  |  |  |  |  | worker | p. 32 ✓ “Using the resulting sample of 2,354 DHH and 2,354 non-disabled workers, we re-do our DiD in the matched sample. ... We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” |  |
| est_e10_4 | robustness | text | DiD excluding transition period |  |  |  |  |  |  |  | 13% | 13 | regression_coefficient | percent |  |  |  |  |  | worker | p. 34 ✓ “The reduction in bad ratings intensifies from 22% to 25%, the increase in output per hour grows from 1.6% to 2.1%, and the increases in weekly orders and income each grow from 11% to 13%.” |  |

*Why est_e10_1 is the main estimate:* Main result quoted in text

### e11 — In t1, t1 versus c1 on Driver Income

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11_1 | main | text | DiD regression |  |  |  |  |  |  |  | 11% | 11 | regression_coefficient | percent |  |  |  |  |  | worker | p. 26 ✓ “Following the introduction of IOC, weekly gross income earned by DHH workers increases by 11% relative to non-disabled workers.” |  |
| est_e11_2 | robustness | text | DiD restricted to sample with hours data |  |  |  |  |  |  |  | 13% | 13 | regression_coefficient | percent |  |  |  |  |  | worker | p. 31 ✓ “In the restricted sample, the tool drives significant improvements: orders per week increase by 13%, weekly income rises by 13%, and delivery time decreases by 2 .6%.” |  |
| est_e11_3 | robustness | text | DiD in matched sample |  |  |  |  |  |  |  | 10% | 10 | regression_coefficient | percent |  |  |  |  |  | worker | p. 32 ✓ “Using the resulting sample of 2,354 DHH and 2,354 non-disabled workers, we re-do our DiD in the matched sample. ... We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” |  |
| est_e11_4 | robustness | text | DiD excluding transition period |  |  |  |  |  |  |  | 13% | 13 | regression_coefficient | percent |  |  |  |  |  | worker | p. 34 ✓ “The reduction in bad ratings intensifies from 22% to 25%, the increase in output per hour grows from 1.6% to 2.1%, and the increases in weekly orders and income each grow from 11% to 13%.” |  |

*Why est_e11_1 is the main estimate:* Main result quoted in text

### e12 — In t1, t1 versus c1 on Hourly Wage

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e12_1 | main | text | DiD regression |  |  |  |  |  |  |  | 3.6% | 3.6 | regression_coefficient | percent |  |  |  |  |  | worker | p. 26 ✓ “Hourly wages also rise for DHH workers, though by a more modest magnitude of 3.6%.” |  |

*Why est_e12_1 is the main estimate:* Main result quoted in text

### e13 — In t1, t1 versus c1 on Hourly Wage excluding penalties

*No estimate mapped.*

### e14 — In t1, t1 versus c1 on Platform Profits

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e14_1 | main | text | DiD regression |  |  |  |  |  |  |  | 17% | 17 | regression_coefficient | percent |  |  |  |  |  | worker | p. 26 ✓ “Net weekly profit generated per DHH worker increases by 17%, a sizable and statistically significant effect.” |  |

*Why est_e14_1 is the main estimate:* Main result quoted in text

### e15 — In t1, t1 versus c1 on DHH worker entry

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e15_1 | main | text | Group-by-week DiD regression |  |  |  |  |  |  |  | 27.5% | 27.5 | regression_coefficient | percent |  |  |  |  |  | worker | p. 25 ✓ “Appendix E.3 shows that the tool increases entry of DHH workers by 27.5%.” |  |

*Why est_e15_1 is the main estimate:* Main result quoted in text

### e16 — In t1, t1 versus c1 on Worker surplus

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e16_1 | main | Table 4, panel Panel A: Excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Baseline | Sufficient-statistic welfare calculation |  |  |  |  |  |  |  | 3.9 | 3.9 | other | percent | 1.5 |  |  |  |  |  | p. 55 ✓ “Baseline \| 3.9 (1.5)” |  |

*Why est_e16_1 is the main estimate:* Main table cell

### e17 — In t1, t1 versus c1 on Worker surplus, for Workers present pre- and post-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e17_1 | main | Table 4, panel Panel A: Excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Workers present pre- and post-TTS | Sufficient-statistic welfare calculation |  |  |  |  |  |  |  | 3.6 | 3.6 | other | percent | 1.6 |  |  |  |  |  | p. 55 ✓ “Workers present pre- and post-TTS \| 3.6 (1.6)” |  |

*Why est_e17_1 is the main estimate:* Main table cell

### e18 — In t1, t1 versus c1 on Worker surplus, for Profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e18_1 | main | Table 4, panel Panel C: By disability severity, excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Profound HL | Sufficient-statistic welfare calculation |  |  |  |  |  |  |  | 7.4 | 7.4 | other | percent | 2.4 |  |  |  |  |  | p. 55 ✓ “Profound HL \| 7.4 (2.4)” |  |

*Why est_e18_1 is the main estimate:* Main table cell

### e19 — In t1, t1 versus c1 on Worker surplus, for Non-profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e19_1 | main | Table 4, panel Panel C: By disability severity, excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Non-profound HL | Sufficient-statistic welfare calculation |  |  |  |  |  |  |  | 1.3 | 1.3 | other | percent | 1.8 |  |  |  |  |  | p. 55 ✓ “Non-profound HL \| 1.3 (1.8)” |  |

*Why est_e19_1 is the main estimate:* Main table cell

### e20 — In t1, t1 versus c1 on Total Orders, for Profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e20_1 | main | text | DiD regression for subgroup |  |  |  |  |  |  |  | 16% | 16 | regression_coefficient | percent |  |  |  |  |  | worker | p. 29 ✓ “Orders per week increase by 6% for non-profound HL workers, but by 16% for profound HL workers, with a p-value of 0 .08 on the difference.” |  |

*Why est_e20_1 is the main estimate:* Main result quoted in text

### e21 — In t1, t1 versus c1 on Total Orders, for Non-profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e21_1 | main | text | DiD regression for subgroup |  |  |  |  |  |  |  | 6% | 6 | regression_coefficient | percent |  |  |  |  |  | worker | p. 29 ✓ “Orders per week increase by 6% for non-profound HL workers, but by 16% for profound HL workers, with a p-value of 0 .08 on the difference.” |  |

*Why est_e21_1 is the main estimate:* Main result quoted in text

### e22 — In t1, t1 versus c1 on Total Orders, for Profound HL vs Non-profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e22_1 | main | text | DiD regression interaction test |  |  |  |  |  |  |  |  |  | regression_coefficient | percent |  |  | 0.08 | 0 .08 |  | worker | p. 29 ✓ “Orders per week increase by 6% for non-profound HL workers, but by 16% for profound HL workers, with a p-value of 0 .08 on the difference.” |  |

*Why est_e22_1 is the main estimate:* Main result quoted in text

### e23 — In t1, t1 versus c1 on Bad Ratings, for Profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e23_1 | main | text | DiD regression for subgroup |  |  |  |  |  |  |  | -40% | -40 | regression_coefficient | percent |  |  |  |  |  | worker | p. 29 ✓ “Bad ratings decrease by 7% for non-profound HL workers, but decrease by 40% for profound HL workers ( p = 0 .02).” |  |

*Why est_e23_1 is the main estimate:* Main result quoted in text

### e24 — In t1, t1 versus c1 on Bad Ratings, for Non-profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e24_1 | main | text | DiD regression for subgroup |  |  |  |  |  |  |  | -7% | -7 | regression_coefficient | percent |  |  |  |  |  | worker | p. 29 ✓ “Bad ratings decrease by 7% for non-profound HL workers, but decrease by 40% for profound HL workers ( p = 0 .02).” |  |

*Why est_e24_1 is the main estimate:* Main result quoted in text

### e25 — In t1, t1 versus c1 on Bad Ratings, for Profound HL vs Non-profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e25_1 | main | text | DiD regression interaction test |  |  |  |  |  |  |  |  |  | regression_coefficient | percent |  |  | 0.02 | 0 .02 |  | worker | p. 29 ✓ “Bad ratings decrease by 7% for non-profound HL workers, but decrease by 40% for profound HL workers ( p = 0 .02).” |  |

*Why est_e25_1 is the main estimate:* Main result quoted in text

### e26 — In t1, t1 versus c1 on Driver Income, for Profound HL

*No estimate mapped.*

### e27 — In t1, t1 versus c1 on Driver Income, for Non-profound HL

*No estimate mapped.*

### e28 — In t1, t1 versus c1 on Driver Income, for Profound HL vs Non-profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e28_1 | main | text | DiD regression interaction test |  |  |  |  |  |  |  |  |  | regression_coefficient | percent |  |  | 0.08 | 0.08 |  | worker | p. 29 ✓ “Relative to non-profound HL workers, profound HL workers also see substantially greater gains in income ( p = 0.08) and wages ( p = 0.03).” |  |

*Why est_e28_1 is the main estimate:* Main result quoted in text

### e29 — In t1, t1 versus c1 on Hourly Wage, for Profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e29_1 | main | text | DiD regression for subgroup |  |  |  |  |  |  |  | 7% | 7 | regression_coefficient | percent |  |  |  |  |  | worker | p. 29 ✓ “While statistical significance is sometimes borderline on differences, the differences are economically quite sizable, e.g., wages go up by around 1.3% for non-profound but by 7% for profound HL workers.” |  |

*Why est_e29_1 is the main estimate:* Main result quoted in text

### e30 — In t1, t1 versus c1 on Hourly Wage, for Non-profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e30_1 | main | text | DiD regression for subgroup |  |  |  |  |  |  |  | 1.3% | 1.3 | regression_coefficient | percent |  |  |  |  |  | worker | p. 29 ✓ “While statistical significance is sometimes borderline on differences, the differences are economically quite sizable, e.g., wages go up by around 1.3% for non-profound but by 7% for profound HL workers.” |  |

*Why est_e30_1 is the main estimate:* Main result quoted in text

### e31 — In t1, t1 versus c1 on Hourly Wage, for Profound HL vs Non-profound HL

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e31_1 | main | text | DiD regression interaction test |  |  |  |  |  |  |  |  |  | regression_coefficient | percent |  |  | 0.03 | 0.03 |  | worker | p. 29 ✓ “Relative to non-profound HL workers, profound HL workers also see substantially greater gains in income ( p = 0.08) and wages ( p = 0.03).” |  |

*Why est_e31_1 is the main estimate:* Main result quoted in text

### e32 — In t1, t1 versus c1 on Total Orders, for Team worker

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e32_1 | main | text | DiD regression for subgroup |  | 212.35 |  |  |  |  |  | 8% | 8 | regression_coefficient | percent |  |  |  |  |  | worker | p. 26 ✓ “Effects are present for team workers (+8%), but are especially large for gig workers (+15%), though the difference by work model is not significant ( p = 0.29).” |  |

*Why est_e32_1 is the main estimate:* Main result quoted in text

### e33 — In t1, t1 versus c1 on Total Orders, for Gig worker

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e33_1 | main | text | DiD regression for subgroup |  | 73.35 |  |  |  |  |  | 15% | 15 | regression_coefficient | percent |  |  |  |  |  | worker | p. 26 ✓ “Effects are present for team workers (+8%), but are especially large for gig workers (+15%), though the difference by work model is not significant ( p = 0.29).” |  |

*Why est_e33_1 is the main estimate:* Main result quoted in text

### e34 — In t1, t1 versus c1 on Total Orders, for Gig worker vs Team worker

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e34_1 | main | text | DiD regression interaction test |  |  |  |  |  |  |  |  |  | regression_coefficient | percent |  |  | 0.29 | 0.29 |  | worker | p. 26 ✓ “Effects are present for team workers (+8%), but are especially large for gig workers (+15%), though the difference by work model is not significant ( p = 0.29).” |  |

*Why est_e34_1 is the main estimate:* Main result quoted in text

### e35 — In t1, t1 versus c1 on Delivery Time, for Team worker

*No estimate mapped.*

### e36 — In t1, t1 versus c1 on Delivery Time, for Gig worker

*No estimate mapped.*

### e37 — In t1, t1 versus c1 on Late Deliveries, for High unemployment region

*No estimate mapped.*

### e38 — In t1, t1 versus c1 on Late Deliveries, for Low unemployment region

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e38_1 | main | text | DiD regression for subgroup |  |  |  |  |  |  |  | -14% | -14 | regression_coefficient | percent |  |  |  |  |  | region | p. 30 ✓ “The tool has no effect on late deliveries in high unemployment regions, while it reduces DHH late deliveries by 14% in low unemployment regions.” |  |

*Why est_e38_1 is the main estimate:* Main result quoted in text

### e39 — In t1, t1 versus c1 on Late Deliveries, for Low unemployment region vs High unemployment region

*No estimate mapped.*

### e40 — In t1, t1 versus c1 on Total Orders, for Workers present pre- and post-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e40_1 | main | text | DiD regression on stayer sample |  |  |  |  |  |  |  | 10% | 10 | regression_coefficient | percent |  |  |  |  |  | worker | p. 34 ✓ “we perform our DiD analysis restricting the sample to a panel of “stayer” workers, who are observed working at least one week both before and after the introduction of the tool... We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” |  |

*Why est_e40_1 is the main estimate:* Main result quoted in text

### e41 — In t1, t1 versus c1 on Driver Income, for Workers present pre- and post-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e41_1 | main | text | DiD regression on stayer sample |  |  |  |  |  |  |  | 10% | 10 | regression_coefficient | percent |  |  |  |  |  | worker | p. 34 ✓ “we perform our DiD analysis restricting the sample to a panel of “stayer” workers, who are observed working at least one week both before and after the introduction of the tool... We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” |  |

*Why est_e41_1 is the main estimate:* Main result quoted in text

### e42 — In t1, t1 versus c1 on Bad Ratings, for Workers present pre- and post-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e42_1 | main | text | DiD regression on stayer sample |  |  |  |  |  |  |  | -20% | -20 | regression_coefficient | percent |  |  |  |  |  | worker | p. 34 ✓ “we perform our DiD analysis restricting the sample to a panel of “stayer” workers, who are observed working at least one week both before and after the introduction of the tool... We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” |  |

*Why est_e42_1 is the main estimate:* Main result quoted in text

### e43 — In t1, t1 versus c1 on Total Orders, at month 1

*No estimate mapped.*

### e44 — In t1, t1 versus c1 on Hours Online, at month 1

*No estimate mapped.*

### e45 — In t1, t1 versus c1 on Driver Income, at month 1

*No estimate mapped.*

### Estimands without a number

- e2: Text says 'no meaningful effect on pickup time' but gives no numeric estimate.
- e13: Figure 3 plots a bar but prints no numbers, and the text does not state the estimate.
- e26: Text says 'substantially greater gains in income (p = 0.08)' but provides no estimate size for profound HL.
- e27: Text states comparison for income between profound and non-profound HL workers but provides no exact number for non-profound.
- e35: Text states effects are economically similar for gig and team workers but prints no specific number.
- e36: Text states effects are economically similar for gig and team workers but prints no specific number.
- e37: Text states 'no effect' on late deliveries in high unemployment regions but provides no specific point estimate or zero.
- e39: Text states effects are more beneficial in low unemployment regions but gives no interaction point estimate or p-value.
- e43: Event study figure prints no numbers.
- e44: Event study figure prints no numbers.
- e45: Event study figure prints no numbers.

### Effect estimates in the exhibits that belong to no estimand

- text, page 24, 'chance of receiving any bad ratings in a week by around 20%': Impact of TTS tool on probability of any bad ratings
- Table 4, Panel B, row η = 1: Worker surplus including amenity changes under eta = 1
- Table 4, Panel B, row η = 1.5: Worker surplus including amenity changes under eta = 1.5
- Table 4, Panel B, row η = 2: Worker surplus including amenity changes under eta = 2
- text, page 30, 'DHH driver income increases by 17% in low unemployment regions': Impact of TTS tool on Driver Income in low unemployment regions
- Table 3, Panel B, row Orders: Contribution of orders to profit impact
- Table 3, Panel B, row Bad Ratings: Contribution of bad ratings to profit impact
- Table 3, Panel B, row Onboarding: Contribution of onboarding to profit impact

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "natural_experiment" (p. 5 ✓) |
| identification_strategy | "difference_in_differences" (p. 5 ✓) |
| experimental_design | "within_person" (p. 23 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["private_admin_data"] (p. 4 ✓) |
| period_start_year | 2021 (p. 4 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 4 ✓) |
| period_end_month | null |
| sample_size | 43605 (p. 15 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 14 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "" |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "transport food, groceries, and other items from restaurants to customers" |
| task_label | "physical_manual_tasks" (p. 7 ✓) |
| soc_major_group | "53" (p. 7 ✓) |
| task_structure | "open_ended" (p. 14 ✓) |
| task_embodiment | "physical" (p. 7 ✓) |
| task_notes | "" |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-disabled workers" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 23 ✓) |
| sample_population | "newly registered non-disabled workers" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 4 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 39321 (p. 53 ✓) |
| arm_description | "Standard app interface without the AI text-to-speech calling feature." (p. 23 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 23 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "DHH workers with TTS tool" |
| is_baseline | false |
| control_type | null (p. 21 ✓) |
| sample_population | "newly registered DHH workers" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 4 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 4284 (p. 53 ✓) |
| arm_description | "Access to the 'Intelligent Outbound Calling' (IOC) feature, an AI-based text-to-speech system that places automated, natural-sounding voice calls to customers." (p. 21 ✓) |
| arm_notes | "" |
| ai_model | "Intelligent Outbound Calling (IOC)" (p. 21 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 21 ✗) |
| ai_use_required | "optional" (p. 21 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "adoption" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 78 result row(s) (34 reference-arm rows, 68 marked main). Quotes found: 164/165.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Order Acceptance Time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Order Acceptance Time | full sample |  | main | ✓ |  |  |  | -0.8% |  |  | text |
| T1 | C |  | Delivery Time | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Delivery Time | full sample |  | main | ✓ |  |  |  | -3.5% |  |  | text |
| T1 | T1 | C | Delivery Time | full sample |  | robustness |  |  |  |  | -2.6% |  |  | text |
| T1 | C |  | Orders per Service Hour | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Orders per Service Hour | full sample |  | main | ✓ |  |  |  | 1.6% |  |  | text |
| T1 | T1 | C | Orders per Service Hour | full sample |  | robustness |  |  |  |  | 2.1% |  |  | text |
| T1 | C |  | Late Deliveries | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Late Deliveries | full sample |  | main | ✓ |  |  |  | -11% |  |  | text |
| T1 | C |  | Bad Ratings | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | full sample |  | main | ✓ |  |  |  | -22% |  |  | text |
| T1 | T1 | C | Bad Ratings | full sample |  | robustness |  |  |  |  | -20% |  |  | text |
| T1 | T1 | C | Bad Ratings | full sample |  | robustness |  |  |  |  | -25% |  |  | text |
| T1 | C |  | Hours Online | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hours Online | full sample |  | main | ✓ |  |  |  | 10.6% |  |  | text |
| T1 | C |  | Work Days | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Work Days | full sample |  | main | ✓ |  |  |  | 3.5% |  |  | text |
| T1 | C |  | Attrition | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Attrition | full sample |  | main | ✓ |  |  |  | -21% |  |  | text |
| T1 | C |  | Total Orders | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | full sample |  | main | ✓ |  |  |  | 11% |  |  | text |
| T1 | T1 | C | Total Orders | full sample |  | robustness |  |  |  |  | 13% |  |  | text |
| T1 | T1 | C | Total Orders | full sample |  | robustness |  |  |  |  | 10% |  |  | text |
| T1 | T1 | C | Total Orders | full sample |  | robustness |  |  |  |  | 13% |  |  | text |
| T1 | C |  | Driver Income | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Driver Income | full sample |  | main | ✓ |  |  |  | 11% |  |  | text |
| T1 | T1 | C | Driver Income | full sample |  | robustness |  |  |  |  | 13% |  |  | text |
| T1 | T1 | C | Driver Income | full sample |  | robustness |  |  |  |  | 10% |  |  | text |
| T1 | T1 | C | Driver Income | full sample |  | robustness |  |  |  |  | 13% |  |  | text |
| T1 | C |  | Hourly Wage | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | full sample |  | main | ✓ |  |  |  | 3.6% |  |  | text |
| T1 | C |  | Platform Profits | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Platform Profits | full sample |  | main | ✓ |  |  |  | 17% |  |  | text |
| T1 | C |  | DHH worker entry | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | DHH worker entry | full sample |  | main | ✓ |  |  |  | 27.5% |  |  | text |
| T1 | C |  | Worker surplus | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Panel A: Excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Baseline |
| T1 | T1 | C | Worker surplus | full sample |  | main | ✓ |  |  |  | 3.9 | 1.5 |  | Table 4, panel Panel A: Excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Baseline |
| T1 | C |  | Worker surplus | Workers present pre- and post-TTS |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Panel A: Excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Workers present pre- and post-TTS |
| T1 | T1 | C | Worker surplus | Workers present pre- and post-TTS |  | main | ✓ |  |  |  | 3.6 | 1.6 |  | Table 4, panel Panel A: Excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Workers present pre- and post-TTS |
| T1 | C |  | Worker surplus | Profound HL |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Panel C: By disability severity, excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Profound HL |
| T1 | T1 | C | Worker surplus | Profound HL |  | main | ✓ |  |  |  | 7.4 | 2.4 |  | Table 4, panel Panel C: By disability severity, excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Profound HL |
| T1 | C |  | Worker surplus | Non-profound HL |  | reference | ✓ |  |  |  |  |  |  | Table 4, panel Panel C: By disability severity, excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Non-profound HL |
| T1 | T1 | C | Worker surplus | Non-profound HL |  | main | ✓ |  |  |  | 1.3 | 1.8 |  | Table 4, panel Panel C: By disability severity, excluding amenity changes, col Worker surplus, % of pre-TTS earnings, row Non-profound HL |
| T1 | C |  | Total Orders | Profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Profound HL |  | main | ✓ |  |  |  | 16% |  |  | text |
| T1 | C |  | Total Orders | Non-profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Non-profound HL |  | main | ✓ |  |  |  | 6% |  |  | text |
| T1 | C |  | Total Orders | Profound HL vs Non-profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Profound HL vs Non-profound HL |  | main | ✓ |  |  |  |  |  | 0.08 | text |
| T1 | C |  | Bad Ratings | Profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | Profound HL |  | main | ✓ |  |  |  | -40% |  |  | text |
| T1 | C |  | Bad Ratings | Non-profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | Non-profound HL |  | main | ✓ |  |  |  | -7% |  |  | text |
| T1 | C |  | Bad Ratings | Profound HL vs Non-profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | Profound HL vs Non-profound HL |  | main | ✓ |  |  |  |  |  | 0.02 | text |
| T1 | C |  | Driver Income | Profound HL vs Non-profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Driver Income | Profound HL vs Non-profound HL |  | main | ✓ |  |  |  |  |  | 0.08 | text |
| T1 | C |  | Hourly Wage | Profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | Profound HL |  | main | ✓ |  |  |  | 7% |  |  | text |
| T1 | C |  | Hourly Wage | Non-profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | Non-profound HL |  | main | ✓ |  |  |  | 1.3% |  |  | text |
| T1 | C |  | Hourly Wage | Profound HL vs Non-profound HL |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | Profound HL vs Non-profound HL |  | main | ✓ |  |  |  |  |  | 0.03 | text |
| T1 | C |  | Total Orders | Team worker |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Team worker |  | main | ✓ |  |  |  | 8% |  |  | text |
| T1 | C |  | Total Orders | Gig worker |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Gig worker |  | main | ✓ |  |  |  | 15% |  |  | text |
| T1 | C |  | Total Orders | Gig worker vs Team worker |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Gig worker vs Team worker |  | main | ✓ |  |  |  |  |  | 0.29 | text |
| T1 | C |  | Late Deliveries | Low unemployment region |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Late Deliveries | Low unemployment region |  | main | ✓ |  |  |  | -14% |  |  | text |
| T1 | C |  | Total Orders | Workers present pre- and post-TTS |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Workers present pre- and post-TTS |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Driver Income | Workers present pre- and post-TTS |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Driver Income | Workers present pre- and post-TTS |  | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Bad Ratings | Workers present pre- and post-TTS |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | Workers present pre- and post-TTS |  | main | ✓ |  |  |  | -20% |  |  | text |

### Checks: 2 failing, 36 warnings

- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 21): "After the DHH worker selects a message, the app initiates an automated voice call to the customer."
- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = -2.6 does not appear in its quote
- **warn** `estimates[est_e10_4]` duplicate_estimate: same numbers as est_e10_2 under estimand e10
- **warn** `estimates[est_e11_4]` duplicate_estimate: same numbers as est_e11_2 under estimand e11
- **info** `estimates[est_e1_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e3_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e5_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e6_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e7_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e8_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e9_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e10_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e17_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e18_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e19_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e20_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e21_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e22_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e23_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e24_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e25_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e28_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e29_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e30_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e31_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e32_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e32_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e33_1]` mean_ref_not_outcome_mean: the reference mean is a pooled mean
- **info** `estimates[est_e33_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e34_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e38_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e40_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e41_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_e42_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **warn** `estimates[23]` cell_text_mismatch: cell_as_printed '3.9' differs from the transcribed cell '3.9 (1.5)'
- **warn** `estimates[24]` cell_text_mismatch: cell_as_printed '3.6' differs from the transcribed cell '3.6 (1.6)'
- **warn** `estimates[25]` cell_text_mismatch: cell_as_printed '7.4' differs from the transcribed cell '7.4 (2.4)'
- **warn** `estimates[26]` cell_text_mismatch: cell_as_printed '1.3' differs from the transcribed cell '1.3 (1.8)'

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 16 of 16
- estimands: 45 in both runs, 0 only here, 0 only in r2
- estimates: 44 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 10/16
- design cells over 0 runs and the primary: 23 agree, 10 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.focus_topic`: 'inequality' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[0].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[0].sample_representativeness`: 3 readings, no majority: representative_sample (1), population_wide (1), non_representative_sample (1)
- `tasks[0].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[1].sample_representativeness`: 'population_wide' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].ai_role`: 'ai_acts_human_oversees' by 2 of 3 readings; also other (1)
