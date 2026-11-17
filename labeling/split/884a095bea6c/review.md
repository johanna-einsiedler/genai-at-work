# Split extraction, a trial — Empowering Inclusive Work (884a095bea6c)

Four passes run 2026-11-17 23:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 179,735 input and 126,395 output tokens, about $1.88. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Food delivery work | Workers deliver food orders from restaurants to customers using the Platform app, under either a gig or team model. | Newly registered DHH workers and a random sample of newly registered non-disabled workers | p. 4 ✓ “covering all newly registered DHH workers and a random sample of newly registered non-disabled workers over three years (2021–2023)” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Non-disabled workers | Standard food delivery work without disability-focused tools | Random sample of newly registered non-disabled workers | 39321 | p. 53 ✓ “Number of workers 4,284 39,321” | p. 13 ✓ “nearly 40,000 non-disabled workers randomly sampled from the same population.” |
| C2 | T1 | yes | no_ai_prior | DHH workers (Pre-TTS) | Standard food delivery work without the TTS tool | Newly registered DHH workers prior to the tool's rollout | 4284 | p. 13 ✓ “all 4,284 team or gig workers who report DHH as their only disability” | p. 4 ✓ “Prior to the new tool, DHH workers are slightly slower than non-disabled workers” |
| T1 | T1 |  |  | DHH workers | Access to the Intelligent Outbound Calling (IOC) TTS tool for customer communication | Newly registered workers who are deaf or hard of hearing (DHH) | 4284 | p. 13 ✓ “all 4,284 team or gig workers who report DHH as their only disability” | p. 4 ✓ “the Platform introduces a modern TTS feature called “Intelligent Outbound Calling” (IOC) to help DHH workers communicate with customers.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_OAT | Order Acceptance Time | minutes | down | performance | duration | productivity_time | worker | time from customer payment to order acceptance | p. 54 ✓ “Order Acceptance Time: minutes from customer payment to order acceptance” |
| O_PT | Pickup Time | minutes | down | performance | duration | productivity_time | worker | time from order acceptance to restaurant pickup | p. 54 ✓ “Pickup Time: minutes from order acceptance to restaurant pickup” |
| O_DT | Delivery Time | minutes | down | performance | duration | productivity_time | worker | time from restaurant pickup to customer delivery | p. 54 ✓ “Delivery Time: minutes from restaurant pickup to customer delivery” |
| O_LD | Late Deliveries | per 10k orders | down | performance | error_count | productivity_quality | worker | count of late deliveries per 10,000 orders | p. 54 ✓ “Late Deliveries per 10k orders” |
| O_BR | Bad Ratings | per week | down | performance | error_count | productivity_quality | output | count of bad customer ratings per week | p. 54 ✓ “Bad Ratings per Week” |
| O_OSH | Orders per Service Hour | orders per hour | up | performance | throughput | productivity_time | worker | calculated as 60 divided by the sum of average minutes in order stages | p. 44 ✓ “Orders per Service Hour measures orders completed per service hour” |
| O_HO | Hours Online | hours per week | neutral | behaviour |  | other | worker | total hours the worker was online and available for orders | p. 54 ✓ “Hours Online, in hours per week” |
| O_WD | Work Days | days per week | neutral | behaviour |  | other | worker | number of days the worker was active in that week | p. 54 ✓ “Work Days per week” |
| O_ATT | Attrition | indicator (0 or 1) | down | labour_market |  | employment_hiring | worker | dummy for exiting the Platform based on having 0 orders for 8 weeks | p. 54 ✓ “Driver attrites from the Platform, 0 or 1” |
| O_ORD | Total Orders | orders per week | up | performance | output_count | productivity_time | worker | total number of delivery orders completed by a worker in a given week | p. 54 ✓ “Total Orders” |
| O_INC | Driver Income | CNY per week | up | labour_market |  | wages_earnings | worker | gross earnings per week | p. 54 ✓ “Driver Income, in CNY per week” |
| O_INCH | Driver Income (hours data sample) | CNY per week | up | labour_market |  | wages_earnings | worker | gross earnings restricted to weeks with hours data | p. 54 ✓ “Driver Income, restrict to weeks with hours data, in CNY per week” |
| O_HW | Hourly Wage | CNY per hour | up | labour_market |  | wages_earnings | worker | income divided by hours | p. 54 ✓ “Hourly Wage, in CNY per hour” |
| O_HWP | Hourly Wage excluding penalties | CNY per hour | up | labour_market |  | wages_earnings | worker | income excluding bad rating penalties divided by hours | p. 54 ✓ “Hourly Wage, excluding any bad rating penalties from income, in CNY per hour” |
| O_PROF | Platform Profits | CNY per week | up | performance |  | other | worker | profit for the Platform calculated from orders, onboarding costs, and bad ratings penalties | p. 54 ✓ “Platform Profits from a driver, in CNY per week” |
| O_ENT | DHH Worker Entry | count | up | labour_market |  | employment_hiring | worker | group-by-week entry of DHH workers onto the Platform | p. 28 ✓ “E.3 shows that the tool increases entry of DHH workers by 27.5” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_OAT | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Order Acceptance Time, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E2 | T1 | T1 vs C | O_PT | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Pickup Time, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E3 | T1 | T1 vs C | O_DT | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E4 | T1 | T1 vs C | O_LD | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E5 | T1 | T1 vs C | O_BR | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E6 | T1 | T1 vs C | O_OSH | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E7 | T1 | T1 vs C | O_HO | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E8 | T1 | T1 vs C | O_WD | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E9 | T1 | T1 vs C | O_ATT | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E10 | T1 | T1 vs C | O_ORD | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E11 | T1 | T1 vs C | O_INC | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E12 | T1 | T1 vs C | O_INCH | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income (hours data sample), for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E13 | T1 | T1 vs C | O_HW | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E14 | T1 | T1 vs C | O_HWP | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage excluding penalties, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E15 | T1 | T1 vs C | O_PROF | full sample | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for full sample, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E16 | T1 | T1 vs C | O_ORD | Team workers | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Team workers, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E17 | T1 | T1 vs C | O_ORD | Gig workers | Pre-TTS | ai_vs_no_ai |  | Figure 1 | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Gig workers, at Pre-TTS | p. 44 ✓ “figure visually summarizes gaps between DHH and non-disabled workers during the pre-TTS period” |
| E18 | T1 | T1 vs C | O_OAT | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Order Acceptance Time, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E19 | T1 | T1 vs C | O_PT | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Pickup Time, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E20 | T1 | T1 vs C | O_DT | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E21 | T1 | T1 vs C | O_LD | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E22 | T1 | T1 vs C | O_BR | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E23 | T1 | T1 vs C | O_OSH | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E24 | T1 | T1 vs C | O_HO | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E25 | T1 | T1 vs C | O_WD | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E26 | T1 | T1 vs C | O_ATT | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E27 | T1 | T1 vs C | O_ORD | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E28 | T1 | T1 vs C | O_INC | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E29 | T1 | T1 vs C | O_INCH | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income (hours data sample), for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E30 | T1 | T1 vs C | O_HW | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E31 | T1 | T1 vs C | O_HWP | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage excluding penalties, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E32 | T1 | T1 vs C | O_PROF | full sample | DiD (post vs pre) | ai_vs_no_ai |  | Figure 3 | In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for full sample, at DiD (post vs pre) | p. 46 ✓ “This figure shows DiD estimates of the impact of the TTS tool on DHH workers.” |
| E33 | T1 | T1 vs C | O_ORD | full sample | event months -6 to +10 | ai_vs_no_ai |  | Figure 4 | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at event months -6 to +10 | p. 47 ✗ “This figure presents an event study analysis of the introduction of the TTS tool on productivity variables.” |
| E34 | T1 | T1 vs C | O_DT | full sample | event months -6 to +10 | ai_vs_no_ai |  | Figure 4 | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at event months -6 to +10 | p. 47 ✗ “This figure presents an event study analysis of the introduction of the TTS tool on productivity variables.” |
| E35 | T1 | T1 vs C | O_BR | full sample | event months -6 to +10 | ai_vs_no_ai |  | Figure 4 | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at event months -6 to +10 | p. 47 ✗ “This figure presents an event study analysis of the introduction of the TTS tool on productivity variables.” |
| E36 | T1 | T1 vs C | O_LD | full sample | event months -6 to +10 | ai_vs_no_ai |  | Figure 4 | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for full sample, at event months -6 to +10 | p. 47 ✗ “This figure presents an event study analysis of the introduction of the TTS tool on productivity variables.” |
| E37 | T1 | T1 vs C | O_HO | full sample | event months -6 to +10 | ai_vs_no_ai |  | Figure 5 | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for full sample, at event months -6 to +10 | p. 48 ✓ “to Figure 4, but examines the effects of the TTS tool on DHH workers’ hours online, income, wages, and on Platform profits from DHH workers. All these” |
| E38 | T1 | T1 vs C | O_INC | full sample | event months -6 to +10 | ai_vs_no_ai |  | Figure 5 | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for full sample, at event months -6 to +10 | p. 48 ✓ “to Figure 4, but examines the effects of the TTS tool on DHH workers’ hours online, income, wages, and on Platform profits from DHH workers. All these” |
| E39 | T1 | T1 vs C | O_HW | full sample | event months -6 to +10 | ai_vs_no_ai |  | Figure 5 | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for full sample, at event months -6 to +10 | p. 48 ✓ “to Figure 4, but examines the effects of the TTS tool on DHH workers’ hours online, income, wages, and on Platform profits from DHH workers. All these” |
| E40 | T1 | T1 vs C | O_PROF | full sample | event months -6 to +10 | ai_vs_no_ai |  | Figure 5 | In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for full sample, at event months -6 to +10 | p. 48 ✓ “to Figure 4, but examines the effects of the TTS tool on DHH workers’ hours online, income, wages, and on Platform profits from DHH workers. All these” |
| E41 | T1 | T1 vs C | O_OAT | full sample | tenure months 1 to 12 (pre-TTS) | ai_vs_no_ai |  | Figure 2 | In Food delivery work, DHH workers versus Non-disabled workers on Order Acceptance Time, for full sample, at tenure months 1 to 12 (pre-TTS) | p. 45 ✓ “This figure examines how mean worker speed at different stages of the delivery process varies with worker tenure on the Platform.” |
| E42 | T1 | T1 vs C | O_PT | full sample | tenure months 1 to 12 (pre-TTS) | ai_vs_no_ai |  | Figure 2 | In Food delivery work, DHH workers versus Non-disabled workers on Pickup Time, for full sample, at tenure months 1 to 12 (pre-TTS) | p. 45 ✓ “This figure examines how mean worker speed at different stages of the delivery process varies with worker tenure on the Platform.” |
| E43 | T1 | T1 vs C | O_DT | full sample | tenure months 1 to 12 (pre-TTS) | ai_vs_no_ai |  | Figure 2 | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at tenure months 1 to 12 (pre-TTS) | p. 45 ✓ “This figure examines how mean worker speed at different stages of the delivery process varies with worker tenure on the Platform.” |
| E44 | T1 | T1 vs C | O_ORD | full sample | tenure months 1 to 12 (pre-TTS) | ai_vs_no_ai |  | Figure 6 | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at tenure months 1 to 12 (pre-TTS) | p. 49 ✗ “This figure plots the average number of orders completed as a function of months of tenure before and after the introduction of the TTS tool.” |
| E45 | T1 | T1 vs C | O_ORD | full sample | tenure months 1 to 12 (post-TTS) | ai_vs_no_ai |  | Figure 6 | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at tenure months 1 to 12 (post-TTS) | p. 49 ✗ “This figure plots the average number of orders completed as a function of months of tenure before and after the introduction of the TTS tool.” |
| E46 | T1 | T1 vs C | O_BR | full sample | tenure months 1 to 12 (pre-TTS) | ai_vs_no_ai |  | Figure 7 | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at tenure months 1 to 12 (pre-TTS) | p. 18 ✓ “This figure plots the average bad ratings per 10,000 orders as a function of months of tenure before and after the TTS tool.” |
| E47 | T1 | T1 vs C | O_BR | full sample | tenure months 1 to 12 (post-TTS) | ai_vs_no_ai |  | Figure 7 | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at tenure months 1 to 12 (post-TTS) | p. 18 ✓ “This figure plots the average bad ratings per 10,000 orders as a function of months of tenure before and after the TTS tool.” |
| E48 | T1 | T1 vs C | O_ATT | full sample | weeks since registration (pre-TTS) | ai_vs_no_ai |  | Figure 8 | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at weeks since registration (pre-TTS) | p. 51 ✗ “This figure shows survival curves, measuring the fraction of workers remaining active on the Platform over time.” |
| E49 | T1 | T1 vs C | O_ATT | full sample | weeks since registration (post-TTS) | ai_vs_no_ai |  | Figure 8 | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at weeks since registration (post-TTS) | p. 51 ✗ “This figure shows survival curves, measuring the fraction of workers remaining active on the Platform over time.” |
| E50 | T1 | T1 vs C | O_ORD | Profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E51 | T1 | T1 vs C | O_BR | Profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E52 | T1 | T1 vs C | O_INC | Profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for Profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E53 | T1 | T1 vs C | O_HW | Profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E54 | T1 | T1 vs C | O_ATT | Profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for Profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E55 | T1 | T1 vs C | O_DT | Profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for Profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E56 | T1 | T1 vs C | O_OSH | Profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for Profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E57 | T1 | T1 vs C | O_ORD | Non-profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Non-profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E58 | T1 | T1 vs C | O_BR | Non-profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Non-profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E59 | T1 | T1 vs C | O_INC | Non-profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for Non-profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E60 | T1 | T1 vs C | O_HW | Non-profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Non-profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E61 | T1 | T1 vs C | O_ATT | Non-profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for Non-profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E62 | T1 | T1 vs C | O_DT | Non-profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for Non-profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E63 | T1 | T1 vs C | O_OSH | Non-profound HL | DiD (post vs pre) | ai_vs_no_ai |  | Figure 9 | In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for Non-profound HL, at DiD (post vs pre) | p. 52 ✗ “This figure examines how impacts of the TTS tool vary according to disability severity, specifically for profound HL vs. non-profound HL workers.” |
| E64 | T1 | T1 vs C | O_BR | Profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E65 | T1 | T1 vs C | O_LD | Profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for Profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E66 | T1 | T1 vs C | O_HO | Profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E67 | T1 | T1 vs C | O_ORD | Profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E68 | T1 | T1 vs C | O_INC | Profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for Profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E69 | T1 | T1 vs C | O_PROF | Profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for Profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E70 | T1 | T1 vs C | O_HW | Profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E71 | T1 | T1 vs C | O_BR | Non-profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Non-profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E72 | T1 | T1 vs C | O_LD | Non-profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for Non-profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E73 | T1 | T1 vs C | O_HO | Non-profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Non-profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E74 | T1 | T1 vs C | O_ORD | Non-profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Non-profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E75 | T1 | T1 vs C | O_INC | Non-profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for Non-profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E76 | T1 | T1 vs C | O_PROF | Non-profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for Non-profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E77 | T1 | T1 vs C | O_HW | Non-profound HL | Pre-TTS | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Non-profound HL, at Pre-TTS | p. 20 ✓ “Figure A.4 presents heterogeneity in pre-TTS outcome differences according to disability severity.” |
| E78 | T1 | T1 vs C | O_DT | Team workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for Team workers, at DiD (post vs pre) | p. 24 ✓ “reductions in delivery time are pronounced and economically similar for both gig workers and team workers.” |
| E79 | T1 | T1 vs C | O_DT | Gig workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for Gig workers, at DiD (post vs pre) | p. 24 ✓ “reductions in delivery time are pronounced and economically similar for both gig workers and team workers.” |
| E80 | T1 | T1 vs C | O_LD | Team workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for Team workers, at DiD (post vs pre) | p. 24 ✓ “Reductions in late deliveries are pronounced for team workers but not statistically significant for gig workers” |
| E81 | T1 | T1 vs C | O_LD | Gig workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for Gig workers, at DiD (post vs pre) | p. 24 ✓ “Reductions in late deliveries are pronounced for team workers but not statistically significant for gig workers” |
| E82 | T1 | T1 vs C | O_HO | Team workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Team workers, at DiD (post vs pre) | p. 25 ✓ “Effects on labor supply and retention are present in both gig and team workers, as seen in Figure A.5.” |
| E83 | T1 | T1 vs C | O_HO | Gig workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Gig workers, at DiD (post vs pre) | p. 25 ✓ “Effects on labor supply and retention are present in both gig and team workers, as seen in Figure A.5.” |
| E84 | T1 | T1 vs C | O_ATT | Team workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for Team workers, at DiD (post vs pre) | p. 25 ✓ “Effects on labor supply and retention are present in both gig and team workers, as seen in Figure A.5.” |
| E85 | T1 | T1 vs C | O_ATT | Gig workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for Gig workers, at DiD (post vs pre) | p. 25 ✓ “Effects on labor supply and retention are present in both gig and team workers, as seen in Figure A.5.” |
| E86 | T1 | T1 vs C | O_ORD | Team workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Team workers, at DiD (post vs pre) | p. 26 ✓ “Effects are present for team workers (+8%), but are especially large for gig workers (+15%)” |
| E87 | T1 | T1 vs C | O_ORD | Gig workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Gig workers, at DiD (post vs pre) | p. 26 ✓ “Effects are present for team workers (+8%), but are especially large for gig workers (+15%)” |
| E88 | T1 | T1 vs C | O_HW | Team workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Team workers, at DiD (post vs pre) | p. 26 ✓ “Wage gains tend to be concentrated among team workers; gig workers see smaller hourly wage gains” |
| E89 | T1 | T1 vs C | O_HW | Gig workers | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Gig workers, at DiD (post vs pre) | p. 26 ✓ “Wage gains tend to be concentrated among team workers; gig workers see smaller hourly wage gains” |
| E90 | T1 | T1 vs C | O_LD | high unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for high unemployment regions, at DiD (post vs pre) | p. 30 ✓ “The tool has no effect on late deliveries in high unemployment regions, while it reduces DHH late deliveries by 14% in low unemployment regions.” |
| E91 | T1 | T1 vs C | O_LD | low unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for low unemployment regions, at DiD (post vs pre) | p. 30 ✓ “The tool has no effect on late deliveries in high unemployment regions, while it reduces DHH late deliveries by 14% in low unemployment regions.” |
| E92 | T1 | T1 vs C | O_HO | high unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for high unemployment regions, at DiD (post vs pre) | p. 30 ✓ “there is no effect of the tool on DHH hours online, work days, or orders in high unemployment regions, but sizable improvements in all these dimensions in low unemployment regions.” |
| E93 | T1 | T1 vs C | O_HO | low unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for low unemployment regions, at DiD (post vs pre) | p. 30 ✓ “there is no effect of the tool on DHH hours online, work days, or orders in high unemployment regions, but sizable improvements in all these dimensions in low unemployment regions.” |
| E94 | T1 | T1 vs C | O_WD | high unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for high unemployment regions, at DiD (post vs pre) | p. 30 ✓ “there is no effect of the tool on DHH hours online, work days, or orders in high unemployment regions, but sizable improvements in all these dimensions in low unemployment regions.” |
| E95 | T1 | T1 vs C | O_WD | low unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for low unemployment regions, at DiD (post vs pre) | p. 30 ✓ “there is no effect of the tool on DHH hours online, work days, or orders in high unemployment regions, but sizable improvements in all these dimensions in low unemployment regions.” |
| E96 | T1 | T1 vs C | O_ORD | high unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for high unemployment regions, at DiD (post vs pre) | p. 30 ✓ “there is no effect of the tool on DHH hours online, work days, or orders in high unemployment regions, but sizable improvements in all these dimensions in low unemployment regions.” |
| E97 | T1 | T1 vs C | O_ORD | low unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for low unemployment regions, at DiD (post vs pre) | p. 30 ✓ “there is no effect of the tool on DHH hours online, work days, or orders in high unemployment regions, but sizable improvements in all these dimensions in low unemployment regions.” |
| E98 | T1 | T1 vs C | O_INC | high unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for high unemployment regions, at DiD (post vs pre) | p. 30 ✓ “DHH driver income increases by 17% in low unemployment regions, but is not significantly affected in high unemployment regions.” |
| E99 | T1 | T1 vs C | O_INC | low unemployment regions | DiD (post vs pre) | ai_vs_no_ai |  |  | In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for low unemployment regions, at DiD (post vs pre) | p. 30 ✓ “DHH driver income increases by 17% in low unemployment regions, but is not significantly affected in high unemployment regions.” |
| E100 | T1 | T1 vs C2 | O_ENT | full sample | post vs pre | pre_vs_post |  |  | In Food delivery work, DHH workers versus DHH workers (Pre-TTS) on DHH Worker Entry, for full sample, at post vs pre | p. 28 ✓ “E.3 shows that the tool increases entry of DHH workers by 27.5” |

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
- p. 20 ✓ “workers receive more bad ratings than non-disabled workers: 0.15 per week versus 0.10, a gap of 47% relative to the non-disabled mean” — DHH gap in bad rating weekly frequency
- p. 18 ✓ “Figure 1 shows that DHH workers work 4.9% more hours per week than non-disabled workers, conditional on controls, equivalent to an extra two hours per week.” — DHH gap in weekly hours online
- p. 18 ✓ “However, days worked per week—which does not suffer from missing data—points to the same conclusion: DHH workers work 4.3% more days per week (s.e. = 1.0%), equivalent to an extra 0.2 days per week.” — DHH gap in work days per week
- p. 18 ✓ “Beyond working more hours and days, Figure 1 shows that DHH workers are 41% less likely to quit the Platform than non-disabled workers, conditional on observables, in a linear probability model.” — DHH gap in attrition likelihood
- p. 18 ✓ “To benchmark magnitudes for retention, research across numerous firms shows that workers hired via employee referral are less likely to quit than workers hired through other means (Hoffman and Stanton, 2025), with differences around 10-15% for low-skill workers (Burks et al., 2015).” — comparison benchmark for retention rates
- p. 19 ✓ “DHH workers do 5.3% more orders than non-disabled workers, equivalent to an extra 8 orders per week.” — DHH gap in completed orders per week
- p. 19 ✓ “Among team workers, DHH workers complete 8.7% more orders per week than non-disabled workers, about 18 additional orders.” — DHH order gap among team workers
- p. 19 ✓ “Among gig drivers, the difference is 0.7% and statistically insignificant.” — DHH order gap among gig drivers
- p. 19 ✓ “Figure 1 shows that, in line with doing more orders per week, DHH workers earn 5.4% more in weekly gross income relative to non-disabled workers.” — DHH gap in weekly gross income
- p. 19 ✓ “Not accounting for bad rating penalties, disabled workers earn 9.4% lower hourly wages.” — DHH hourly wage gap without penalty
- p. 21 ✓ “When penalties from bad ratings are incorporated, the hourly wage gap widens slightly to 27Weekly” — DHH hourly wage gap with penalty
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
- p. 28 ✓ “E.3 shows that the tool increases entry of DHH workers by 27.5” — tool's impact on new DHH worker entry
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

### E1 — In Food delivery work, DHH workers versus Non-disabled workers on Order Acceptance Time, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | text | Regression with controls |  |  |  |  |  |  |  | 3.4% | 3.4 | percent_change | percent |  |  |  |  |  | worker | p. 16 ✓ “For the initial stage of order acceptance (i.e., from order initiation by the consumer to order assignment or acceptance by the worker), DHH workers take 3.4% longer than non-disabled workers.” |  |

*Why E1_main is the main estimate:* Main estimate cited in the text for this outcome

### E2 — In Food delivery work, DHH workers versus Non-disabled workers on Pickup Time, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | text | Regression with controls |  |  |  |  |  |  |  | 0.6% | -0.6 | percent_change | percent |  |  |  | highly statistically insignificant |  | worker | p. 16 ✓ “For the second stage of pickup (i.e., from order acceptance to picking up the order at the restaurant), there is no difference between DHH and non-disabled workers. DHH workers are actually 0.6% faster, but it is highly statistically insignificant.” |  |

*Why E2_main is the main estimate:* Main estimate cited in the text for this outcome

### E3 — In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | text | Regression with controls |  |  |  |  |  |  |  | 4.5% | 4.5 | percent_change | percent |  |  |  |  |  | worker | p. 17 ✓ “The largest gap occurs in the final stage, from leaving the restaurant to delivering the order to the customer: DHH workers take 4.5% longer, which is about 40 seconds more.” |  |

*Why E3_main is the main estimate:* Main estimate cited in the text for this outcome

### E4 — In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | text | Regression with controls |  |  |  |  |  |  |  | 9% | 9.0 | percent_change | percent |  |  |  |  |  | worker | p. 17 ✓ “Figure 1 shows that DHH workers have 9% more late deliveries, defined as deliveries beyond the expected window, than non-disabled workers.” |  |
| E4_supp | supporting | text | Levels |  |  |  |  |  |  |  | 33 | 33.0 | mean_difference | late deliveries |  |  |  |  |  |  | p. 17 ✓ “This works out to DHH workers having an extra 33 late deliveries per 10,000 orders.” |  |

*Why E4_main is the main estimate:* Main percent difference representing the exhibit

### E5 — In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | text | Regression with controls |  |  |  |  |  |  |  | 31% | 31.0 | percent_change | percent |  |  |  |  |  | worker | p. 24 ✓ “This closes roughly 2/3 of the pre-TTS gap of 31%.” |  |
| E5_supp | supporting | text | Raw comparison |  | 0.1 |  |  | 0.15 |  |  | 47% | 47.0 | percent_change | percent |  |  |  |  |  |  | p. 20 ✓ “workers receive more bad ratings than non-disabled workers: 0.15 per week versus 0.10, a gap of 47% relative to the non-disabled mean” |  |

*Why E5_main is the main estimate:* Main estimate represented in Figure 1

### E6 — In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | text | Regression with controls |  |  |  |  |  |  |  | 1.9% | -1.9 | percent_change | percent |  |  |  |  |  | worker | p. 17 ✓ “Overall, DHH workers do 1.9% fewer orders per service hour than non-disabled workers.” |  |

*Why E6_main is the main estimate:* Main estimate cited in the text

### E7 — In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | text | Regression with controls |  |  |  |  |  |  |  | 4.9% | 4.9 | percent_change | percent | 4.4 |  |  |  |  | worker | p. 18 ✓ “Figure 1 shows that DHH workers work 4.9% more hours per week than non-disabled workers, conditional on controls, equivalent to an extra two hours per week.” |  |

*Why E7_main is the main estimate:* Main percent difference describing the exhibit

### E8 — In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | text | Regression with controls |  |  |  |  |  |  |  | 4.3% | 4.3 | percent_change | percent | 1.0 |  |  |  |  | worker | p. 18 ✓ “DHH workers work 4.3% more days per week (s.e. = 1.0%), equivalent to an extra 0.2 days per week.” |  |

*Why E8_main is the main estimate:* Main percent difference from text

### E9 — In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | text | Linear probability model with controls |  |  |  |  |  |  |  | 41% | -41.0 | percent_change | percent |  |  |  |  |  | worker | p. 18 ✓ “Figure 1 shows that DHH workers are 41% less likely to quit the Platform than non-disabled workers, conditional on observables, in a linear probability model.” |  |

*Why E9_main is the main estimate:* Main estimate cited from Figure 1

### E10 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | text | Regression with controls |  |  |  |  |  |  |  | 5.3% | 5.3 | percent_change | percent |  |  |  |  |  | worker | p. 19 ✓ “DHH workers do 5.3% more orders than non-disabled workers, equivalent to an extra 8 orders per week.” |  |

*Why E10_main is the main estimate:* Main percentage estimate from text

### E11 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | text | Regression with controls |  |  |  |  |  |  |  | 5.4% | 5.4 | percent_change | percent |  |  |  |  |  | worker | p. 19 ✓ “Figure 1 shows that, in line with doing more orders per week, DHH workers earn 5.4% more in weekly gross income relative to non-disabled workers.” |  |

*Why E11_main is the main estimate:* Main estimate from text describing Figure 1

### E12 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income (hours data sample), for full sample, at Pre-TTS

*No estimate mapped.*

### E13 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | text | Regression with controls |  |  |  |  |  |  |  | 10% | -10.0 | percent_change | percent |  |  |  |  |  | worker | p. 5 ✓ “they earn 10% less per hour than non-disabled workers” |  |

*Why E13_main is the main estimate:* Main estimate from text describing Figure 1

### E14 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage excluding penalties, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | text | Regression with controls |  |  |  |  |  |  |  | 9.4% | -9.4 | percent_change | percent |  |  |  |  |  | worker | p. 19 ✓ “Not accounting for bad rating penalties, disabled workers earn 9.4% lower hourly wages.” |  |

*Why E14_main is the main estimate:* Main estimate from text

### E15 — In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for full sample, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | text | Regression with controls |  |  |  |  |  |  |  | 12% | 12.0 | percent_change | percent |  |  |  |  |  | worker | p. 20 ✓ “Turning last to Platform profits, DHH workers generate 12% more profit per week than non-disabled workers.” |  |

*Why E15_main is the main estimate:* Main estimate from text

### E16 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Team workers, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | text | Regression with controls for team workers |  |  |  |  |  |  |  | 8.7% | 8.7 | percent_change | percent |  |  |  |  |  | worker | p. 19 ✓ “Among team workers, DHH workers complete 8.7% more orders per week than non-disabled workers, about 18 additional orders.” |  |

*Why E16_main is the main estimate:* Main estimate from text for subgroup

### E17 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Gig workers, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | text | Regression with controls for gig workers |  |  |  |  |  |  |  | 0.7% | 0.7 | percent_change | percent |  |  |  | statistically insignificant |  | worker | p. 19 ✓ “Among gig drivers, the difference is 0.7% and statistically insignificant.” |  |

*Why E17_main is the main estimate:* Main estimate from text for subgroup

### E18 — In Food delivery work, DHH workers versus Non-disabled workers on Order Acceptance Time, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 0.8% | -0.8 | percent_change | percent |  |  |  |  |  | worker | p. 24 ✓ “There is also a small 0.8% reduction in order acceptance time” |  |

*Why E18_main is the main estimate:* Main difference-in-differences estimate

### E19 — In Food delivery work, DHH workers versus Non-disabled workers on Pickup Time, for full sample, at DiD (post vs pre)

*No estimate mapped.*

### E20 — In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 3.5% | -3.5 | percent_change | percent |  |  |  |  |  | worker | p. 24 ✓ “Delivery time decreases by 3.5% for DHH workers, closing roughly 3/4 of the pre-TTS gap of 4.5%.” |  |
| E20_rob1 | robustness | text | Difference-in-differences restricted to sample with hours data |  |  |  |  |  |  |  | 2 .6% | -2.6 | percent_change | percent |  |  |  |  |  | worker | p. 31 ✓ “and delivery time decreases by 2 .6%.” |  |

*Why E20_main is the main estimate:* Main difference-in-differences estimate

### E21 — In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 11% | -11.0 | percent_change | percent |  |  |  |  |  | worker | p. 24 ✓ “The impact of the tool on substantially late deliveries is even larger, with an 11% reduction for DHH workers.” |  |

*Why E21_main is the main estimate:* Main difference-in-differences estimate

### E22 — In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 22% | -22.0 | percent_change | percent |  |  |  |  |  | worker | p. 24 ✓ “Figure 3 shows the tool has a large effect on bad ratings, reducing them by 22%.” |  |
| E22_rob1 | robustness | text | Difference-in-differences in matched sample |  |  |  |  |  |  |  | 20% | -20.0 | percent_change | percent |  |  |  |  |  | worker | p. 32 ✓ “We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” |  |
| E22_rob2 | robustness | text | Difference-in-differences excluding the transition phase |  |  |  |  |  |  |  | 25% | -25.0 | percent_change | percent |  |  |  |  |  | worker | p. 34 ✓ “The reduction in bad ratings intensifies from 22% to 25%, the increase in output per hour grows from 1.6% to 2.1%, and the increases in weekly orders and income each grow from 11% to 13%.” |  |

*Why E22_main is the main estimate:* Main difference-in-differences estimate

### E23 — In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 1.6% | 1.6 | percent_change | percent |  |  |  |  |  | worker | p. 24 ✓ “orders per service hour increasing by 1.6%.” |  |
| E23_rob1 | robustness | text | Difference-in-differences excluding transition phase |  |  |  |  |  |  |  | 2.1% | 2.1 | percent_change | percent |  |  |  |  |  | worker | p. 34 ✓ “the increase in output per hour grows from 1.6% to 2.1%” |  |

*Why E23_main is the main estimate:* Main difference-in-differences estimate

### E24 — In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 10.6% | 10.6 | percent_change | percent |  |  |  |  |  | worker | p. 25 ✓ “The tool increases DHH weekly hours online by 10.6%, roughly tripling the pre-TTS hours gap of 4.9%.” |  |

*Why E24_main is the main estimate:* Main difference-in-differences estimate

### E25 — In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 3.5% | 3.5 | percent_change | percent |  |  |  | significant |  | worker | p. 25 ✓ “The tool increases work days per week by 3.5%, which is significant” |  |

*Why E25_main is the main estimate:* Main difference-in-differences estimate

### E26 — In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 21% | -21.0 | percent_change | percent |  |  |  |  |  |  | p. 25 ✓ “The tool further reduces DHH attrition from the Platform by 21%, further expanding the pre-TTS gap of 41% by half.” |  |

*Why E26_main is the main estimate:* Main difference-in-differences estimate

### E27 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 11% | 11.0 | percent_change | percent |  |  |  |  |  | worker | p. 26 ✓ “Figure 3 shows that the tool increases DHH weekly orders by 11%.” |  |
| E27_rob1 | robustness | text | Difference-in-differences in sample with hours data |  |  |  |  |  |  |  | 13% | 13.0 | percent_change | percent |  |  |  |  |  | worker | p. 31 ✓ “In the restricted sample, the tool drives significant improvements: orders per week increase by 13%, weekly income rises by 13%, and delivery time decreases by 2 .6%.” |  |
| E27_rob2 | robustness | text | Difference-in-differences in matched sample |  |  |  |  |  |  |  | 10% | 10.0 | percent_change | percent |  |  |  |  |  | worker | p. 32 ✓ “We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” |  |
| E27_rob3 | robustness | text | Difference-in-differences excluding transition phase |  |  |  |  |  |  |  | 13% | 13.0 | percent_change | percent |  |  |  |  |  | worker | p. 34 ✓ “and the increases in weekly orders and income each grow from 11% to 13%.” |  |

*Why E27_main is the main estimate:* Main difference-in-differences estimate

### E28 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 11% | 11.0 | percent_change | percent |  |  |  |  |  | worker | p. 26 ✓ “Following the introduction of IOC, weekly gross income earned by DHH workers increases by 11% relative to non-disabled workers.” |  |
| E28_rob1 | robustness | text | Difference-in-differences in sample with hours data |  |  |  |  |  |  |  | 13% | 13.0 | percent_change | percent |  |  |  |  |  | worker | p. 31 ✓ “In the restricted sample, the tool drives significant improvements: orders per week increase by 13%, weekly income rises by 13%, and delivery time decreases by 2 .6%.” |  |
| E28_rob2 | robustness | text | Difference-in-differences in matched sample |  |  |  |  |  |  |  | 10% | 10.0 | percent_change | percent |  |  |  |  |  | worker | p. 32 ✓ “We continue to observe significant improvements across key metrics: weekly orders and income rise by 10%, while bad ratings fall by 20%.” |  |
| E28_rob3 | robustness | text | Difference-in-differences excluding transition phase |  |  |  |  |  |  |  | 13% | 13.0 | percent_change | percent |  |  |  |  |  | worker | p. 34 ✓ “and the increases in weekly orders and income each grow from 11% to 13%.” |  |

*Why E28_main is the main estimate:* Main difference-in-differences estimate

### E29 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income (hours data sample), for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | text | Difference-in-differences in sample with hours data |  |  |  |  |  |  |  | 13% | 13.0 | percent_change | percent |  |  |  |  |  | worker | p. 31 ✓ “weekly income rises by 13%” |  |

*Why E29_main is the main estimate:* Estimate for restricted sample matching this specific estimand

### E30 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 3.6% | 3.6 | percent_change | percent |  |  |  |  |  | worker | p. 26 ✓ “Hourly wages also rise for DHH workers, though by a more modest magnitude of 3.6%.” |  |

*Why E30_main is the main estimate:* Main difference-in-differences estimate

### E31 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage excluding penalties, for full sample, at DiD (post vs pre)

*No estimate mapped.*

### E32 — In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for full sample, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | text | Difference-in-differences |  |  |  |  |  |  |  | 17% | 17.0 | percent_change | percent |  |  |  | statistically significant |  | worker | p. 26 ✓ “Net weekly profit generated per DHH worker increases by 17%, a sizable and statistically significant effect.” |  |

*Why E32_main is the main estimate:* Main difference-in-differences estimate

### E33 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at event months -6 to +10

*No estimate mapped.*

### E34 — In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at event months -6 to +10

*No estimate mapped.*

### E35 — In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at event months -6 to +10

*No estimate mapped.*

### E36 — In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for full sample, at event months -6 to +10

*No estimate mapped.*

### E37 — In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for full sample, at event months -6 to +10

*No estimate mapped.*

### E38 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for full sample, at event months -6 to +10

*No estimate mapped.*

### E39 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for full sample, at event months -6 to +10

*No estimate mapped.*

### E40 — In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for full sample, at event months -6 to +10

*No estimate mapped.*

### E41 — In Food delivery work, DHH workers versus Non-disabled workers on Order Acceptance Time, for full sample, at tenure months 1 to 12 (pre-TTS)

*No estimate mapped.*

### E42 — In Food delivery work, DHH workers versus Non-disabled workers on Pickup Time, for full sample, at tenure months 1 to 12 (pre-TTS)

*No estimate mapped.*

### E43 — In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for full sample, at tenure months 1 to 12 (pre-TTS)

*No estimate mapped.*

### E44 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at tenure months 1 to 12 (pre-TTS)

*No estimate mapped.*

### E45 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for full sample, at tenure months 1 to 12 (post-TTS)

*No estimate mapped.*

### E46 — In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at tenure months 1 to 12 (pre-TTS)

*No estimate mapped.*

### E47 — In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for full sample, at tenure months 1 to 12 (post-TTS)

*No estimate mapped.*

### E48 — In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at weeks since registration (pre-TTS)

*No estimate mapped.*

### E49 — In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for full sample, at weeks since registration (post-TTS)

*No estimate mapped.*

### E50 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Profound HL, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E50_main | main | text | Difference-in-differences for subgroup |  |  |  |  |  |  |  | 16% | 16.0 | percent_change | percent |  |  |  |  |  | worker | p. 29 ✓ “Orders per week increase by 6% for non-profound HL workers, but by 16% for profound HL workers” |  |

*Why E50_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E51 — In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Profound HL, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_main | main | text | Difference-in-differences for subgroup |  |  |  |  |  |  |  | 40% | -40.0 | percent_change | percent |  |  |  |  |  | worker | p. 29 ✓ “Bad ratings decrease by 7% for non-profound HL workers, but decrease by 40% for profound HL workers” |  |

*Why E51_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E52 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for Profound HL, at DiD (post vs pre)

*No estimate mapped.*

### E53 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Profound HL, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_main | main | text | Difference-in-differences for subgroup |  |  |  |  |  |  |  | 7% | 7.0 | percent_change | percent |  |  |  |  |  | worker | p. 29 ✓ “wages go up by around 1.3% for non-profound but by 7% for profound HL workers.” |  |

*Why E53_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E54 — In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for Profound HL, at DiD (post vs pre)

*No estimate mapped.*

### E55 — In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for Profound HL, at DiD (post vs pre)

*No estimate mapped.*

### E56 — In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for Profound HL, at DiD (post vs pre)

*No estimate mapped.*

### E57 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Non-profound HL, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_main | main | text | Difference-in-differences for subgroup |  |  |  |  |  |  |  | 6% | 6.0 | percent_change | percent |  |  |  |  |  | worker | p. 29 ✓ “Orders per week increase by 6% for non-profound HL workers” |  |

*Why E57_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E58 — In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Non-profound HL, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E58_main | main | text | Difference-in-differences for subgroup |  |  |  |  |  |  |  | 7% | -7.0 | percent_change | percent |  |  |  |  |  | worker | p. 29 ✓ “Bad ratings decrease by 7% for non-profound HL workers” |  |

*Why E58_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E59 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for Non-profound HL, at DiD (post vs pre)

*No estimate mapped.*

### E60 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Non-profound HL, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E60_main | main | text | Difference-in-differences for subgroup |  |  |  |  |  |  |  | 1.3% | 1.3 | percent_change | percent |  |  |  |  |  | worker | p. 29 ✓ “wages go up by around 1.3% for non-profound” |  |

*Why E60_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E61 — In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for Non-profound HL, at DiD (post vs pre)

*No estimate mapped.*

### E62 — In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for Non-profound HL, at DiD (post vs pre)

*No estimate mapped.*

### E63 — In Food delivery work, DHH workers versus Non-disabled workers on Orders per Service Hour, for Non-profound HL, at DiD (post vs pre)

*No estimate mapped.*

### E64 — In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Profound HL, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_main | main | text | Regression with controls for subgroup |  |  |  |  |  |  |  | 48% | 48.0 | percent_change | percent |  |  |  |  |  | worker | p. 20 ✓ “workers receive more bad ratings than non-disabled workers” |  |

*Why E64_main is the main estimate:* Main baseline difference for this subgroup

### E65 — In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for Profound HL, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_main | main | text | Regression with controls for subgroup |  |  |  |  |  |  |  | 16% | 16.0 | percent_change | percent |  |  |  |  |  | worker | p. 21 ✓ “profound HL workers have 16% more late deliveries.” |  |

*Why E65_main is the main estimate:* Main baseline difference for this subgroup

### E66 — In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Profound HL, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E66_main | main | text | Regression with controls for subgroup |  |  |  |  |  |  |  | 12% | -12.0 | percent_change | percent |  |  |  |  |  | worker | p. 21 ✓ “Profound HL workers work 12% fewer hours per week than non-disabled workers.” |  |

*Why E66_main is the main estimate:* Main baseline difference for this subgroup

### E67 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Profound HL, at Pre-TTS

*No estimate mapped.*

### E68 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for Profound HL, at Pre-TTS

*No estimate mapped.*

### E69 — In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for Profound HL, at Pre-TTS

*No estimate mapped.*

### E70 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Profound HL, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E70_main | main | text | Regression with controls for subgroup |  |  |  |  |  |  |  | 7% | -7.0 | percent_change | percent |  |  |  |  |  | worker | p. 21 ✓ “wage gap is larger for non-profound HL workers (a 13% gap vs. a 7% gap).” |  |

*Why E70_main is the main estimate:* Main baseline difference for this subgroup

### E71 — In Food delivery work, DHH workers versus Non-disabled workers on Bad Ratings, for Non-profound HL, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E71_main | main | text | Regression with controls for subgroup |  |  |  |  |  |  |  | 14% | 14.0 | percent_change | percent |  |  |  |  |  | worker | p. 20 ✓ “whereas non-profound HL DHH workers get 14% more bad ratings than non-disabled workers.” |  |

*Why E71_main is the main estimate:* Main baseline difference for this subgroup

### E72 — In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for Non-profound HL, at Pre-TTS

*No estimate mapped.*

### E73 — In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Non-profound HL, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_main | main | text | Regression with controls for subgroup |  |  |  |  |  |  |  | 17% | 17.0 | percent_change | percent |  |  |  |  |  | worker | p. 21 ✓ “driven by non-profound HL workers, who work 17% more hours per week than non-disabled workers.” |  |

*Why E73_main is the main estimate:* Main baseline difference for this subgroup

### E74 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Non-profound HL, at Pre-TTS

*No estimate mapped.*

### E75 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for Non-profound HL, at Pre-TTS

*No estimate mapped.*

### E76 — In Food delivery work, DHH workers versus Non-disabled workers on Platform Profits, for Non-profound HL, at Pre-TTS

*No estimate mapped.*

### E77 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Non-profound HL, at Pre-TTS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E77_main | main | text | Regression with controls for subgroup |  |  |  |  |  |  |  | 13% | -13.0 | percent_change | percent |  |  |  |  |  | worker | p. 21 ✓ “wage gap is larger for non-profound HL workers (a 13% gap vs. a 7% gap).” |  |

*Why E77_main is the main estimate:* Main baseline difference for this subgroup

### E78 — In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for Team workers, at DiD (post vs pre)

*No estimate mapped.*

### E79 — In Food delivery work, DHH workers versus Non-disabled workers on Delivery Time, for Gig workers, at DiD (post vs pre)

*No estimate mapped.*

### E80 — In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for Team workers, at DiD (post vs pre)

*No estimate mapped.*

### E81 — In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for Gig workers, at DiD (post vs pre)

*No estimate mapped.*

### E82 — In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Team workers, at DiD (post vs pre)

*No estimate mapped.*

### E83 — In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for Gig workers, at DiD (post vs pre)

*No estimate mapped.*

### E84 — In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for Team workers, at DiD (post vs pre)

*No estimate mapped.*

### E85 — In Food delivery work, DHH workers versus Non-disabled workers on Attrition, for Gig workers, at DiD (post vs pre)

*No estimate mapped.*

### E86 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Team workers, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_main | main | text | Difference-in-differences for team workers |  |  |  |  |  |  |  | 8% | 8.0 | percent_change | percent |  |  |  |  |  | worker | p. 26 ✓ “Effects are present for team workers (+8%), but are especially large for gig workers (+15%)” |  |

*Why E86_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E87 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for Gig workers, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_main | main | text | Difference-in-differences for gig workers |  |  |  |  |  |  |  | 15% | 15.0 | percent_change | percent |  |  |  |  |  | worker | p. 26 ✓ “especially large for gig workers (+15%)” |  |

*Why E87_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E88 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Team workers, at DiD (post vs pre)

*No estimate mapped.*

### E89 — In Food delivery work, DHH workers versus Non-disabled workers on Hourly Wage, for Gig workers, at DiD (post vs pre)

*No estimate mapped.*

### E90 — In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for high unemployment regions, at DiD (post vs pre)

*No estimate mapped.*

### E91 — In Food delivery work, DHH workers versus Non-disabled workers on Late Deliveries, for low unemployment regions, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_main | main | text | Difference-in-differences for subgroup |  |  |  |  |  |  |  | 14% | -14.0 | percent_change | percent |  |  |  |  |  | region | p. 30 ✓ “reduces DHH late deliveries by 14% in low unemployment regions.” |  |

*Why E91_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E92 — In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for high unemployment regions, at DiD (post vs pre)

*No estimate mapped.*

### E93 — In Food delivery work, DHH workers versus Non-disabled workers on Hours Online, for low unemployment regions, at DiD (post vs pre)

*No estimate mapped.*

### E94 — In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for high unemployment regions, at DiD (post vs pre)

*No estimate mapped.*

### E95 — In Food delivery work, DHH workers versus Non-disabled workers on Work Days, for low unemployment regions, at DiD (post vs pre)

*No estimate mapped.*

### E96 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for high unemployment regions, at DiD (post vs pre)

*No estimate mapped.*

### E97 — In Food delivery work, DHH workers versus Non-disabled workers on Total Orders, for low unemployment regions, at DiD (post vs pre)

*No estimate mapped.*

### E98 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for high unemployment regions, at DiD (post vs pre)

*No estimate mapped.*

### E99 — In Food delivery work, DHH workers versus Non-disabled workers on Driver Income, for low unemployment regions, at DiD (post vs pre)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E99_main | main | text | Difference-in-differences for subgroup |  |  |  |  |  |  |  | 17% | 17.0 | percent_change | percent |  |  |  |  |  | region | p. 30 ✓ “DHH driver income increases by 17% in low unemployment regions” |  |

*Why E99_main is the main estimate:* Main difference-in-differences estimate for this subgroup

### E100 — In Food delivery work, DHH workers versus DHH workers (Pre-TTS) on DHH Worker Entry, for full sample, at post vs pre

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E100_main | main | text | Group-by-week difference-in-differences on entry |  |  |  |  |  |  |  | 27.5 | 27.5 | percent_change | percent |  |  |  |  |  |  | p. 28 ✓ “E.3 shows that the tool increases entry of DHH workers by 27.5” |  |

*Why E100_main is the main estimate:* Main estimate from group-by-week design

### Estimands without a number

- E12: The exhibit visually plots it without numeric labels, and the text has no numeric estimate.
- E19: The text mentions 'no meaningful effect' without printing a number, and the figure prints no numbers.
- E31: The exhibit visually plots it without numeric labels, and the text provides no numeric estimate.
- E33: Figure 4 presents an event study graphically without printing specific point estimates.
- E34: Figure 4 presents an event study graphically without printing specific point estimates.
- E35: Figure 4 presents an event study graphically without printing specific point estimates.
- E36: Figure 4 presents an event study graphically without printing specific point estimates.
- E37: Figure 5 presents an event study graphically without printing specific point estimates.
- E38: Figure 5 presents an event study graphically without printing specific point estimates.
- E39: Figure 5 presents an event study graphically without printing specific point estimates.
- E40: Figure 5 presents an event study graphically without printing specific point estimates.
- E41: Figure 2 graphs outcome-tenure curves without printing numbers.
- E42: Figure 2 graphs outcome-tenure curves without printing numbers.
- E43: Figure 2 graphs outcome-tenure curves without printing numbers.
- E44: Figure 6 graphs outcome-tenure curves without printing numbers.
- E45: Figure 6 graphs outcome-tenure curves without printing numbers.
- E46: Figure 7 graphs outcome-tenure curves without printing numbers.
- E47: Figure 7 graphs outcome-tenure curves without printing numbers.
- E48: Figure 8 graphs survival curves without printing numbers.
- E49: Figure 8 graphs survival curves without printing numbers.
- E52: The text states substantially greater gains in income but does not print the numerical estimate.
- E54: The text mentions similar effects for attrition without printing the numbers.
- E55: The text mentions larger improvements without giving a numeric estimate.
- E56: The text mentions larger improvements without giving a numeric estimate.
- E59: Figure 9 plots the DiD without numerical labels, and the text omits a specific estimate.
- E61: The text mentions similar effects for attrition without printing the numerical point estimates.
- E62: Plotted in Figure 9 but no number is printed in the text.
- E63: Plotted in Figure 9 but no number is printed in the text.
- E67: The text states the estimate relative to non-profound workers but not to non-disabled workers.
- E68: No specific baseline estimate is printed for this subgroup in the text.
- E69: No specific baseline estimate is printed for this subgroup in the text.
- E72: The text states 'no difference' but prints no numerical point estimate.
- E74: No specific baseline estimate is printed for this subgroup in the text.
- E75: No specific baseline estimate is printed for this subgroup in the text.
- E76: No specific baseline estimate is printed for this subgroup in the text.
- E78: The text describes effects as pronounced and similar without printing the estimate.
- E79: No specific estimate is printed in the text for this subgroup.
- E80: The text says 'pronounced for team workers' without printing the exact number.
- E81: The text says effects were not statistically significant without printing the number.
- E82: The text says effects are present without printing a specific number.
- E83: The text says effects are present without printing a specific number.
- E84: No specific estimate is printed in the text for this subgroup.
- E85: No specific estimate is printed in the text for this subgroup.
- E88: The text says wage gains tend to be concentrated among team workers without a specific number.
- E89: No specific estimate is printed in the text for this subgroup.
- E90: The text says 'no effect' without printing the numerical point estimate.
- E92: The text mentions 'no effect' without a number.
- E93: The text describes sizable improvements without a specific number.
- E94: The text mentions 'no effect' without a number.
- E95: The text describes sizable improvements without a specific number.
- E96: The text mentions 'no effect' without a number.
- E97: The text describes sizable improvements without a specific number.
- E98: The text says 'not significantly affected' without printing the point estimate.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, Panel A, row 1, column 1: Worker surplus as a percent of pre-TTS earnings, excluding amenity changes
- Table 3, Panel A, Component Share column: The percentage contribution of specific components to pre-TTS profit differences
- Table 3, Panel B, Component Share column: The percentage contribution of specific components to the profit impact of the TTS tool

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 5 ✓) |
| identification_strategy | "difference_in_differences" (p. 5 ✓) |
| experimental_design | "within_person" (p. 11 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["private_admin_data"] (p. 4 ✓) |
| period_start_year | 2021 (p. 4 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 4 ✓) |
| period_end_month | null |
| sample_size | 43605 (p. 13 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 12 ✓) |
| focus_topic | "inequality" (p. 3 ✓) |
| focus_topic_secondary | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper uses administrative data from a large Chinese food-delivery platform to examine the DiD effects of an AI-based Text-to-Speech (TTS) tool naturally rolled out exclusively to deaf and hard of hearing (DHH) workers." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Food delivery work" |
| task_label | "physical_manual_tasks" (p. 7 ✓) |
| soc_major_group | "53" (p. 7 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "physical" (p. 7 ✓) |
| task_notes | "This refers to the primary activity measured throughout the paper (accepting, picking up, and dropping off food orders)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-disabled workers" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "a random sample of newly registered non-disabled workers" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 39321 (p. 53 ✓) |
| arm_description | "Standard food delivery work without disability-focused tools" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 23 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "DHH workers (Pre-TTS)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "newly registered DHH workers" (p. 11 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 4284 (p. 13 ✓) |
| arm_description | "Standard food delivery work without the TTS tool" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 21 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "DHH workers" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "newly registered DHH workers" (p. 11 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 3 ✓) |
| n_arm | 4284 (p. 13 ✓) |
| arm_description | "Access to the Intelligent Outbound Calling (IOC) TTS tool for customer communication" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Intelligent Outbound Calling (IOC)" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 21 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "adoption" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 106 result row(s) (47 reference-arm rows, 94 marked main). Quotes found: 216/216.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Order Acceptance Time | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Order Acceptance Time | full sample | Pre-TTS | main | ✓ |  |  |  | 3.4% |  |  | text |
| T1 | C |  | Pickup Time | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Pickup Time | full sample | Pre-TTS | main | ✓ |  |  |  | 0.6% |  | highly statistically insignificant | text |
| T1 | C |  | Delivery Time | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Delivery Time | full sample | Pre-TTS | main | ✓ |  |  |  | 4.5% |  |  | text |
| T1 | C |  | Late Deliveries | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Late Deliveries | full sample | Pre-TTS | main | ✓ |  |  |  | 9% |  |  | text |
| T1 | T1 | C | Late Deliveries | full sample | Pre-TTS | supporting |  |  |  |  | 33 |  |  | text |
| T1 | C |  | Bad Ratings | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | full sample | Pre-TTS | main | ✓ |  |  |  | 31% |  |  | text |
| T1 | T1 | C | Bad Ratings | full sample | Pre-TTS | supporting |  |  | 0.15 |  | 47% |  |  | text |
| T1 | C |  | Orders per Service Hour | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Orders per Service Hour | full sample | Pre-TTS | main | ✓ |  |  |  | 1.9% |  |  | text |
| T1 | C |  | Hours Online | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hours Online | full sample | Pre-TTS | main | ✓ |  |  |  | 4.9% | 4.4 |  | text |
| T1 | C |  | Work Days | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Work Days | full sample | Pre-TTS | main | ✓ |  |  |  | 4.3% | 1.0 |  | text |
| T1 | C |  | Attrition | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Attrition | full sample | Pre-TTS | main | ✓ |  |  |  | 41% |  |  | text |
| T1 | C |  | Total Orders | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | full sample | Pre-TTS | main | ✓ |  |  |  | 5.3% |  |  | text |
| T1 | C |  | Driver Income | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Driver Income | full sample | Pre-TTS | main | ✓ |  |  |  | 5.4% |  |  | text |
| T1 | C |  | Hourly Wage | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | full sample | Pre-TTS | main | ✓ |  |  |  | 10% |  |  | text |
| T1 | C |  | Hourly Wage excluding penalties | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage excluding penalties | full sample | Pre-TTS | main | ✓ |  |  |  | 9.4% |  |  | text |
| T1 | C |  | Platform Profits | full sample | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Platform Profits | full sample | Pre-TTS | main | ✓ |  |  |  | 12% |  |  | text |
| T1 | C |  | Total Orders | Team workers | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Team workers | Pre-TTS | main | ✓ |  |  |  | 8.7% |  |  | text |
| T1 | C |  | Total Orders | Gig workers | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Gig workers | Pre-TTS | main | ✓ |  |  |  | 0.7% |  | statistically insignificant | text |
| T1 | C |  | Order Acceptance Time | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Order Acceptance Time | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 0.8% |  |  | text |
| T1 | C |  | Delivery Time | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Delivery Time | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 3.5% |  |  | text |
| T1 | T1 | C | Delivery Time | full sample | DiD (post vs pre) | robustness |  |  |  |  | 2 .6% |  |  | text |
| T1 | C |  | Late Deliveries | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Late Deliveries | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 11% |  |  | text |
| T1 | C |  | Bad Ratings | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 22% |  |  | text |
| T1 | T1 | C | Bad Ratings | full sample | DiD (post vs pre) | robustness |  |  |  |  | 20% |  |  | text |
| T1 | T1 | C | Bad Ratings | full sample | DiD (post vs pre) | robustness |  |  |  |  | 25% |  |  | text |
| T1 | C |  | Orders per Service Hour | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Orders per Service Hour | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 1.6% |  |  | text |
| T1 | T1 | C | Orders per Service Hour | full sample | DiD (post vs pre) | robustness |  |  |  |  | 2.1% |  |  | text |
| T1 | C |  | Hours Online | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hours Online | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 10.6% |  |  | text |
| T1 | C |  | Work Days | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Work Days | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 3.5% |  | significant | text |
| T1 | C |  | Attrition | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Attrition | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 21% |  |  | text |
| T1 | C |  | Total Orders | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 11% |  |  | text |
| T1 | T1 | C | Total Orders | full sample | DiD (post vs pre) | robustness |  |  |  |  | 13% |  |  | text |
| T1 | T1 | C | Total Orders | full sample | DiD (post vs pre) | robustness |  |  |  |  | 10% |  |  | text |
| T1 | T1 | C | Total Orders | full sample | DiD (post vs pre) | robustness |  |  |  |  | 13% |  |  | text |
| T1 | C |  | Driver Income | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Driver Income | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 11% |  |  | text |
| T1 | T1 | C | Driver Income | full sample | DiD (post vs pre) | robustness |  |  |  |  | 13% |  |  | text |
| T1 | T1 | C | Driver Income | full sample | DiD (post vs pre) | robustness |  |  |  |  | 10% |  |  | text |
| T1 | T1 | C | Driver Income | full sample | DiD (post vs pre) | robustness |  |  |  |  | 13% |  |  | text |
| T1 | C |  | Driver Income (hours data sample) | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Driver Income (hours data sample) | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 13% |  |  | text |
| T1 | C |  | Hourly Wage | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 3.6% |  |  | text |
| T1 | C |  | Platform Profits | full sample | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Platform Profits | full sample | DiD (post vs pre) | main | ✓ |  |  |  | 17% |  | statistically significant | text |
| T1 | C |  | Total Orders | Profound HL | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Profound HL | DiD (post vs pre) | main | ✓ |  |  |  | 16% |  |  | text |
| T1 | C |  | Bad Ratings | Profound HL | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | Profound HL | DiD (post vs pre) | main | ✓ |  |  |  | 40% |  |  | text |
| T1 | C |  | Hourly Wage | Profound HL | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | Profound HL | DiD (post vs pre) | main | ✓ |  |  |  | 7% |  |  | text |
| T1 | C |  | Total Orders | Non-profound HL | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Non-profound HL | DiD (post vs pre) | main | ✓ |  |  |  | 6% |  |  | text |
| T1 | C |  | Bad Ratings | Non-profound HL | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | Non-profound HL | DiD (post vs pre) | main | ✓ |  |  |  | 7% |  |  | text |
| T1 | C |  | Hourly Wage | Non-profound HL | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | Non-profound HL | DiD (post vs pre) | main | ✓ |  |  |  | 1.3% |  |  | text |
| T1 | C |  | Bad Ratings | Profound HL | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | Profound HL | Pre-TTS | main | ✓ |  |  |  | 48% |  |  | text |
| T1 | C |  | Late Deliveries | Profound HL | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Late Deliveries | Profound HL | Pre-TTS | main | ✓ |  |  |  | 16% |  |  | text |
| T1 | C |  | Hours Online | Profound HL | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hours Online | Profound HL | Pre-TTS | main | ✓ |  |  |  | 12% |  |  | text |
| T1 | C |  | Hourly Wage | Profound HL | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | Profound HL | Pre-TTS | main | ✓ |  |  |  | 7% |  |  | text |
| T1 | C |  | Bad Ratings | Non-profound HL | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Bad Ratings | Non-profound HL | Pre-TTS | main | ✓ |  |  |  | 14% |  |  | text |
| T1 | C |  | Hours Online | Non-profound HL | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hours Online | Non-profound HL | Pre-TTS | main | ✓ |  |  |  | 17% |  |  | text |
| T1 | C |  | Hourly Wage | Non-profound HL | Pre-TTS | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Hourly Wage | Non-profound HL | Pre-TTS | main | ✓ |  |  |  | 13% |  |  | text |
| T1 | C |  | Total Orders | Team workers | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Team workers | DiD (post vs pre) | main | ✓ |  |  |  | 8% |  |  | text |
| T1 | C |  | Total Orders | Gig workers | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total Orders | Gig workers | DiD (post vs pre) | main | ✓ |  |  |  | 15% |  |  | text |
| T1 | C |  | Late Deliveries | low unemployment regions | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Late Deliveries | low unemployment regions | DiD (post vs pre) | main | ✓ |  |  |  | 14% |  |  | text |
| T1 | C |  | Driver Income | low unemployment regions | DiD (post vs pre) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Driver Income | low unemployment regions | DiD (post vs pre) | main | ✓ |  |  |  | 17% |  |  | text |
| T1 | C2 |  | DHH Worker Entry | full sample | post vs pre | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | DHH Worker Entry | full sample | post vs pre | main | ✓ |  |  |  | 27.5 |  |  | text |

### Checks: 4 failing, 18 warnings

- **fail** `tasks[0].results[15].effect:se` number_not_in_quote: se = 4.4 does not appear in its quote
- **fail** `tasks[0].results[38].effect:effect_value` number_not_in_quote: effect_value = -2.6 does not appear in its quote
- **fail** `tasks[0].results[83].effect:effect_value` number_not_in_quote: effect_value = 48.0 does not appear in its quote
- **fail** `estimates[E20_rob1]` effect_reported_mismatch: effect_value -2.6 is not in effect_reported “2 .6%”
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_ENT
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_OAT
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_ORD
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_INCH
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_HO
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_BR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_WD
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_PROF
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_LD
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_DT
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_PT
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_ATT
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_INC
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_HW
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_OSH
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_HWP
- **warn** `estimates[E27_rob3]` duplicate_estimate: same numbers as E27_rob1 under estimand E27
- **warn** `estimates[E28_rob3]` duplicate_estimate: same numbers as E28_rob1 under estimand E28

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 16 of 16
- estimands: 100 in both runs, 0 only here, 0 only in r2
- estimates: 59 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 15/24
- design cells over 0 runs and the primary: 28 agree, 12 settled by a majority (uncertainty marker), 2 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.focus_topic`: 'inequality' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[0].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[0].sample_representativeness`: 'representative_sample' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[1].sample_representativeness`: 3 readings, no majority: non_representative_sample (1), population_wide (1), representative_sample (1)
- `tasks[0].arms[2].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[2].sample_expertise`: 'expert' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[2].sample_representativeness`: 3 readings, no majority: non_representative_sample (1), population_wide (1), representative_sample (1)
- `tasks[0].arms[2].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
