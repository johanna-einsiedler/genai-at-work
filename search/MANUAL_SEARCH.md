# Manual search worksheet

Generated from `scripts/search/blocks.json` v0.1.0-draft. Regenerate after any edit with `python3 -m scripts.search.worksheet --all --markdown search/MANUAL_SEARCH.md`. Window: from 2022-01-01.

## How to run each engine

**arXiv: use the ADVANCED form, not the search box.** <https://arxiv.org/search/advanced>.
The simple box returns `INVALID-QUERY` on parentheses and ignores `abs:` prefixes.
The advanced form works because each row's term box takes a whole OR-group and
rows are ANDed. Put one block in each row and set the field to Abstract.

**Semantic Scholar: use the BULK API URL, not the website.** The relevance endpoint
behind semanticscholar.org rejects `+ | ( )` with an HTTP error; only
`/paper/search/bulk` honours it. Open the link in a browser; with
`fields=title,year,venue` the JSON is a browsable title list. `limit` goes to 1000.

## Stemming and ambiguity: what these rows avoid

Both engines stem, and quoting does **not** suppress it: `"randomized"` returns
the same count as `randomized`. Measured on arXiv abstracts, 2022+:

| term | count | collapses to | count |
|---|---:|---|---:|
| `performance` | 334,278 | `perform` | 334,278 |
| `developer` | 198,005 | `develop` | 198,005 |
| `efficiency` | 192,845 | `efficient` | 192,845 |
| `quality` | 89,583 | `qualities` | 89,583 |
| `randomized` | 63,186 | `random` | 63,186 |
| `productivity` | 63,531 | `productive` | 63,531 |
| `participant` | 20,324 | `participate` | 20,324 |

Bare `randomized` matched "**random** access" and bare `developer` matched "we
**develop** a protocol". Stemming applies per word *inside* a phrase, so
`"random assignment"` is safe where bare `randomized` is not. `blocks.json ->
stem_unsafe` lists the dropped terms per source. The list differs by source:
Semantic Scholar keeps `developer` distinct from `develop` but stems `randomized`.

Ambiguous acronyms: bare `SOC` matches 2,526 arXiv abstracts, most of them about
spin-orbit coupling or system-on-chip, so only the phrases `"SOC code"` and
`"Standard Occupational Classification"` are used. `O*NET` is rendered as `"O NET"`
(58) plus `ONET` (12); stripping the `*` alone left 12.

## Record as you iterate

| date | variant | change | arXiv | S2 | judgement from titles |
|---|---|---|---:|---:|---|
|  |  |  |  |  |  |


---

## `T1.primary`

T1 primary — technology AND workers AND performance AND design

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
worker OR workers OR employee OR employees OR professional OR professionals OR freelancer OR freelancers OR consultant OR consultants OR lawyer OR physician OR clinician OR writer OR translator OR team OR teams OR workplace OR "software developer" OR "software developers" OR "professional developers" OR "knowledge worker" OR "knowledge workers" OR "study participants" OR "human participants" OR "experiment participants" OR occupation OR occupations OR job OR jobs OR "O NET" OR ONET OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

**Row 3**

```
"task completion" OR "completion time" OR "time to complete" OR "output quality" OR creativity OR novelty OR "error rate" OR "task performance" OR "work quality" OR "worker productivity" OR "labor productivity" OR "productivity gains" OR "time savings" OR "completion rate" OR "task accuracy"
```

**Row 4**

```
"randomized controlled trial" OR "randomised controlled trial" OR "randomized experiment" OR "field experiment" OR "laboratory experiment" OR "lab experiment" OR "pre-registered" OR preregistered OR "treatment group" OR "control group" OR "natural experiment" OR "quasi-experiment" OR "difference-in-differences" OR "random assignment" OR "randomly assigned" OR "randomized trial" OR "treatment effect" OR "treated group" OR "quasi-experimental" OR "staggered rollout" OR "staggered adoption" OR "staggered introduction"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=worker+OR+workers+OR+employee+OR+employees+OR+professional+OR+professionals+OR+freelancer+OR+freelancers+OR+consultant+OR+consultants+OR+lawyer+OR+physician+OR+clinician+OR+writer+OR+translator+OR+team+OR+teams+OR+workplace+OR+%22software+developer%22+OR+%22software+developers%22+OR+%22professional+developers%22+OR+%22knowledge+worker%22+OR+%22knowledge+workers%22+OR+%22study+participants%22+OR+%22human+participants%22+OR+%22experiment+participants%22+OR+occupation+OR+occupations+OR+job+OR+jobs+OR+%22O+NET%22+OR+ONET+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22task+completion%22+OR+%22completion+time%22+OR+%22time+to+complete%22+OR+%22output+quality%22+OR+creativity+OR+novelty+OR+%22error+rate%22+OR+%22task+performance%22+OR+%22work+quality%22+OR+%22worker+productivity%22+OR+%22labor+productivity%22+OR+%22productivity+gains%22+OR+%22time+savings%22+OR+%22completion+rate%22+OR+%22task+accuracy%22&terms-2-field=abstract&terms-3-operator=AND&terms-3-term=%22randomized+controlled+trial%22+OR+%22randomised+controlled+trial%22+OR+%22randomized+experiment%22+OR+%22field+experiment%22+OR+%22laboratory+experiment%22+OR+%22lab+experiment%22+OR+%22pre-registered%22+OR+preregistered+OR+%22treatment+group%22+OR+%22control+group%22+OR+%22natural+experiment%22+OR+%22quasi-experiment%22+OR+%22difference-in-differences%22+OR+%22random+assignment%22+OR+%22randomly+assigned%22+OR+%22randomized+trial%22+OR+%22treatment+effect%22+OR+%22treated+group%22+OR+%22quasi-experimental%22+OR+%22staggered+rollout%22+OR+%22staggered+adoption%22+OR+%22staggered+introduction%22&terms-3-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +(worker | workers | employee | employees | professional | professionals | participant | participants | freelancer | freelancers | developer | developers | consultant | consultants | lawyer | physician | clinician | writer | translator | team | teams | workplace | "software developer" | "software developers" | "professional developers" | "knowledge worker" | "knowledge workers" | "study participants" | "human participants" | "experiment participants" | occupation | occupations | job | jobs | "O NET" | ONET | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification") +(productivity | performance | efficiency | "task completion" | "completion time" | "time to complete" | "output quality" | quality | accuracy | throughput | creativity | novelty | "error rate" | "task performance" | "work quality" | "worker productivity" | "labor productivity" | "productivity gains" | "time savings" | "completion rate" | "task accuracy") +("randomized controlled trial" | "randomised controlled trial" | "randomized experiment" | "field experiment" | "laboratory experiment" | "lab experiment" | "pre-registered" | preregistered | "treatment group" | "control group" | "natural experiment" | "quasi-experiment" | "difference-in-differences" | "random assignment" | "randomly assigned" | "randomized trial" | "treatment effect" | "treated group" | "quasi-experimental" | "staggered rollout" | "staggered adoption" | "staggered introduction")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28worker+%7C+workers+%7C+employee+%7C+employees+%7C+professional+%7C+professionals+%7C+participant+%7C+participants+%7C+freelancer+%7C+freelancers+%7C+developer+%7C+developers+%7C+consultant+%7C+consultants+%7C+lawyer+%7C+physician+%7C+clinician+%7C+writer+%7C+translator+%7C+team+%7C+teams+%7C+workplace+%7C+%22software+developer%22+%7C+%22software+developers%22+%7C+%22professional+developers%22+%7C+%22knowledge+worker%22+%7C+%22knowledge+workers%22+%7C+%22study+participants%22+%7C+%22human+participants%22+%7C+%22experiment+participants%22+%7C+occupation+%7C+occupations+%7C+job+%7C+jobs+%7C+%22O+NET%22+%7C+ONET+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29+%2B%28productivity+%7C+performance+%7C+efficiency+%7C+%22task+completion%22+%7C+%22completion+time%22+%7C+%22time+to+complete%22+%7C+%22output+quality%22+%7C+quality+%7C+accuracy+%7C+throughput+%7C+creativity+%7C+novelty+%7C+%22error+rate%22+%7C+%22task+performance%22+%7C+%22work+quality%22+%7C+%22worker+productivity%22+%7C+%22labor+productivity%22+%7C+%22productivity+gains%22+%7C+%22time+savings%22+%7C+%22completion+rate%22+%7C+%22task+accuracy%22%29+%2B%28%22randomized+controlled+trial%22+%7C+%22randomised+controlled+trial%22+%7C+%22randomized+experiment%22+%7C+%22field+experiment%22+%7C+%22laboratory+experiment%22+%7C+%22lab+experiment%22+%7C+%22pre-registered%22+%7C+preregistered+%7C+%22treatment+group%22+%7C+%22control+group%22+%7C+%22natural+experiment%22+%7C+%22quasi-experiment%22+%7C+%22difference-in-differences%22+%7C+%22random+assignment%22+%7C+%22randomly+assigned%22+%7C+%22randomized+trial%22+%7C+%22treatment+effect%22+%7C+%22treated+group%22+%7C+%22quasi-experimental%22+%7C+%22staggered+rollout%22+%7C+%22staggered+adoption%22+%7C+%22staggered+introduction%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `T1.sens_noC`

T1 sensitivity — drop the outcome block (outcome vocabulary is idiosyncratic)

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
worker OR workers OR employee OR employees OR professional OR professionals OR freelancer OR freelancers OR consultant OR consultants OR lawyer OR physician OR clinician OR writer OR translator OR team OR teams OR workplace OR "software developer" OR "software developers" OR "professional developers" OR "knowledge worker" OR "knowledge workers" OR "study participants" OR "human participants" OR "experiment participants" OR occupation OR occupations OR job OR jobs OR "O NET" OR ONET OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

**Row 3**

```
"randomized controlled trial" OR "randomised controlled trial" OR "randomized experiment" OR "field experiment" OR "laboratory experiment" OR "lab experiment" OR "pre-registered" OR preregistered OR "treatment group" OR "control group" OR "natural experiment" OR "quasi-experiment" OR "difference-in-differences" OR "random assignment" OR "randomly assigned" OR "randomized trial" OR "treatment effect" OR "treated group" OR "quasi-experimental" OR "staggered rollout" OR "staggered adoption" OR "staggered introduction"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=worker+OR+workers+OR+employee+OR+employees+OR+professional+OR+professionals+OR+freelancer+OR+freelancers+OR+consultant+OR+consultants+OR+lawyer+OR+physician+OR+clinician+OR+writer+OR+translator+OR+team+OR+teams+OR+workplace+OR+%22software+developer%22+OR+%22software+developers%22+OR+%22professional+developers%22+OR+%22knowledge+worker%22+OR+%22knowledge+workers%22+OR+%22study+participants%22+OR+%22human+participants%22+OR+%22experiment+participants%22+OR+occupation+OR+occupations+OR+job+OR+jobs+OR+%22O+NET%22+OR+ONET+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22randomized+controlled+trial%22+OR+%22randomised+controlled+trial%22+OR+%22randomized+experiment%22+OR+%22field+experiment%22+OR+%22laboratory+experiment%22+OR+%22lab+experiment%22+OR+%22pre-registered%22+OR+preregistered+OR+%22treatment+group%22+OR+%22control+group%22+OR+%22natural+experiment%22+OR+%22quasi-experiment%22+OR+%22difference-in-differences%22+OR+%22random+assignment%22+OR+%22randomly+assigned%22+OR+%22randomized+trial%22+OR+%22treatment+effect%22+OR+%22treated+group%22+OR+%22quasi-experimental%22+OR+%22staggered+rollout%22+OR+%22staggered+adoption%22+OR+%22staggered+introduction%22&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +(worker | workers | employee | employees | professional | professionals | participant | participants | freelancer | freelancers | developer | developers | consultant | consultants | lawyer | physician | clinician | writer | translator | team | teams | workplace | "software developer" | "software developers" | "professional developers" | "knowledge worker" | "knowledge workers" | "study participants" | "human participants" | "experiment participants" | occupation | occupations | job | jobs | "O NET" | ONET | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification") +("randomized controlled trial" | "randomised controlled trial" | "randomized experiment" | "field experiment" | "laboratory experiment" | "lab experiment" | "pre-registered" | preregistered | "treatment group" | "control group" | "natural experiment" | "quasi-experiment" | "difference-in-differences" | "random assignment" | "randomly assigned" | "randomized trial" | "treatment effect" | "treated group" | "quasi-experimental" | "staggered rollout" | "staggered adoption" | "staggered introduction")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28worker+%7C+workers+%7C+employee+%7C+employees+%7C+professional+%7C+professionals+%7C+participant+%7C+participants+%7C+freelancer+%7C+freelancers+%7C+developer+%7C+developers+%7C+consultant+%7C+consultants+%7C+lawyer+%7C+physician+%7C+clinician+%7C+writer+%7C+translator+%7C+team+%7C+teams+%7C+workplace+%7C+%22software+developer%22+%7C+%22software+developers%22+%7C+%22professional+developers%22+%7C+%22knowledge+worker%22+%7C+%22knowledge+workers%22+%7C+%22study+participants%22+%7C+%22human+participants%22+%7C+%22experiment+participants%22+%7C+occupation+%7C+occupations+%7C+job+%7C+jobs+%7C+%22O+NET%22+%7C+ONET+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29+%2B%28%22randomized+controlled+trial%22+%7C+%22randomised+controlled+trial%22+%7C+%22randomized+experiment%22+%7C+%22field+experiment%22+%7C+%22laboratory+experiment%22+%7C+%22lab+experiment%22+%7C+%22pre-registered%22+%7C+preregistered+%7C+%22treatment+group%22+%7C+%22control+group%22+%7C+%22natural+experiment%22+%7C+%22quasi-experiment%22+%7C+%22difference-in-differences%22+%7C+%22random+assignment%22+%7C+%22randomly+assigned%22+%7C+%22randomized+trial%22+%7C+%22treatment+effect%22+%7C+%22treated+group%22+%7C+%22quasi-experimental%22+%7C+%22staggered+rollout%22+%7C+%22staggered+adoption%22+%7C+%22staggered+introduction%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `T1.sens_noD`

T1 sensitivity — drop the design block

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
worker OR workers OR employee OR employees OR professional OR professionals OR freelancer OR freelancers OR consultant OR consultants OR lawyer OR physician OR clinician OR writer OR translator OR team OR teams OR workplace OR "software developer" OR "software developers" OR "professional developers" OR "knowledge worker" OR "knowledge workers" OR "study participants" OR "human participants" OR "experiment participants" OR occupation OR occupations OR job OR jobs OR "O NET" OR ONET OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

**Row 3**

```
"task completion" OR "completion time" OR "time to complete" OR "output quality" OR creativity OR novelty OR "error rate" OR "task performance" OR "work quality" OR "worker productivity" OR "labor productivity" OR "productivity gains" OR "time savings" OR "completion rate" OR "task accuracy"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=worker+OR+workers+OR+employee+OR+employees+OR+professional+OR+professionals+OR+freelancer+OR+freelancers+OR+consultant+OR+consultants+OR+lawyer+OR+physician+OR+clinician+OR+writer+OR+translator+OR+team+OR+teams+OR+workplace+OR+%22software+developer%22+OR+%22software+developers%22+OR+%22professional+developers%22+OR+%22knowledge+worker%22+OR+%22knowledge+workers%22+OR+%22study+participants%22+OR+%22human+participants%22+OR+%22experiment+participants%22+OR+occupation+OR+occupations+OR+job+OR+jobs+OR+%22O+NET%22+OR+ONET+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22task+completion%22+OR+%22completion+time%22+OR+%22time+to+complete%22+OR+%22output+quality%22+OR+creativity+OR+novelty+OR+%22error+rate%22+OR+%22task+performance%22+OR+%22work+quality%22+OR+%22worker+productivity%22+OR+%22labor+productivity%22+OR+%22productivity+gains%22+OR+%22time+savings%22+OR+%22completion+rate%22+OR+%22task+accuracy%22&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +(worker | workers | employee | employees | professional | professionals | participant | participants | freelancer | freelancers | developer | developers | consultant | consultants | lawyer | physician | clinician | writer | translator | team | teams | workplace | "software developer" | "software developers" | "professional developers" | "knowledge worker" | "knowledge workers" | "study participants" | "human participants" | "experiment participants" | occupation | occupations | job | jobs | "O NET" | ONET | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification") +(productivity | performance | efficiency | "task completion" | "completion time" | "time to complete" | "output quality" | quality | accuracy | throughput | creativity | novelty | "error rate" | "task performance" | "work quality" | "worker productivity" | "labor productivity" | "productivity gains" | "time savings" | "completion rate" | "task accuracy")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28worker+%7C+workers+%7C+employee+%7C+employees+%7C+professional+%7C+professionals+%7C+participant+%7C+participants+%7C+freelancer+%7C+freelancers+%7C+developer+%7C+developers+%7C+consultant+%7C+consultants+%7C+lawyer+%7C+physician+%7C+clinician+%7C+writer+%7C+translator+%7C+team+%7C+teams+%7C+workplace+%7C+%22software+developer%22+%7C+%22software+developers%22+%7C+%22professional+developers%22+%7C+%22knowledge+worker%22+%7C+%22knowledge+workers%22+%7C+%22study+participants%22+%7C+%22human+participants%22+%7C+%22experiment+participants%22+%7C+occupation+%7C+occupations+%7C+job+%7C+jobs+%7C+%22O+NET%22+%7C+ONET+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29+%2B%28productivity+%7C+performance+%7C+efficiency+%7C+%22task+completion%22+%7C+%22completion+time%22+%7C+%22time+to+complete%22+%7C+%22output+quality%22+%7C+quality+%7C+accuracy+%7C+throughput+%7C+creativity+%7C+novelty+%7C+%22error+rate%22+%7C+%22task+performance%22+%7C+%22work+quality%22+%7C+%22worker+productivity%22+%7C+%22labor+productivity%22+%7C+%22productivity+gains%22+%7C+%22time+savings%22+%7C+%22completion+rate%22+%7C+%22task+accuracy%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `T1.generic_only`

T1 diagnostic — v1-style, no named systems (measures what A2 adds)

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot
```

**Row 2**

```
worker OR workers OR employee OR employees OR professional OR professionals OR freelancer OR freelancers OR consultant OR consultants OR lawyer OR physician OR clinician OR writer OR translator OR team OR teams OR workplace OR "software developer" OR "software developers" OR "professional developers" OR "knowledge worker" OR "knowledge workers" OR "study participants" OR "human participants" OR "experiment participants" OR occupation OR occupations OR job OR jobs OR "O NET" OR ONET OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

**Row 3**

```
"task completion" OR "completion time" OR "time to complete" OR "output quality" OR creativity OR novelty OR "error rate" OR "task performance" OR "work quality" OR "worker productivity" OR "labor productivity" OR "productivity gains" OR "time savings" OR "completion rate" OR "task accuracy"
```

**Row 4**

```
"randomized controlled trial" OR "randomised controlled trial" OR "randomized experiment" OR "field experiment" OR "laboratory experiment" OR "lab experiment" OR "pre-registered" OR preregistered OR "treatment group" OR "control group" OR "natural experiment" OR "quasi-experiment" OR "difference-in-differences" OR "random assignment" OR "randomly assigned" OR "randomized trial" OR "treatment effect" OR "treated group" OR "quasi-experimental" OR "staggered rollout" OR "staggered adoption" OR "staggered introduction"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=worker+OR+workers+OR+employee+OR+employees+OR+professional+OR+professionals+OR+freelancer+OR+freelancers+OR+consultant+OR+consultants+OR+lawyer+OR+physician+OR+clinician+OR+writer+OR+translator+OR+team+OR+teams+OR+workplace+OR+%22software+developer%22+OR+%22software+developers%22+OR+%22professional+developers%22+OR+%22knowledge+worker%22+OR+%22knowledge+workers%22+OR+%22study+participants%22+OR+%22human+participants%22+OR+%22experiment+participants%22+OR+occupation+OR+occupations+OR+job+OR+jobs+OR+%22O+NET%22+OR+ONET+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22task+completion%22+OR+%22completion+time%22+OR+%22time+to+complete%22+OR+%22output+quality%22+OR+creativity+OR+novelty+OR+%22error+rate%22+OR+%22task+performance%22+OR+%22work+quality%22+OR+%22worker+productivity%22+OR+%22labor+productivity%22+OR+%22productivity+gains%22+OR+%22time+savings%22+OR+%22completion+rate%22+OR+%22task+accuracy%22&terms-2-field=abstract&terms-3-operator=AND&terms-3-term=%22randomized+controlled+trial%22+OR+%22randomised+controlled+trial%22+OR+%22randomized+experiment%22+OR+%22field+experiment%22+OR+%22laboratory+experiment%22+OR+%22lab+experiment%22+OR+%22pre-registered%22+OR+preregistered+OR+%22treatment+group%22+OR+%22control+group%22+OR+%22natural+experiment%22+OR+%22quasi-experiment%22+OR+%22difference-in-differences%22+OR+%22random+assignment%22+OR+%22randomly+assigned%22+OR+%22randomized+trial%22+OR+%22treatment+effect%22+OR+%22treated+group%22+OR+%22quasi-experimental%22+OR+%22staggered+rollout%22+OR+%22staggered+adoption%22+OR+%22staggered+introduction%22&terms-3-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot) +(worker | workers | employee | employees | professional | professionals | participant | participants | freelancer | freelancers | developer | developers | consultant | consultants | lawyer | physician | clinician | writer | translator | team | teams | workplace | "software developer" | "software developers" | "professional developers" | "knowledge worker" | "knowledge workers" | "study participants" | "human participants" | "experiment participants" | occupation | occupations | job | jobs | "O NET" | ONET | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification") +(productivity | performance | efficiency | "task completion" | "completion time" | "time to complete" | "output quality" | quality | accuracy | throughput | creativity | novelty | "error rate" | "task performance" | "work quality" | "worker productivity" | "labor productivity" | "productivity gains" | "time savings" | "completion rate" | "task accuracy") +("randomized controlled trial" | "randomised controlled trial" | "randomized experiment" | "field experiment" | "laboratory experiment" | "lab experiment" | "pre-registered" | preregistered | "treatment group" | "control group" | "natural experiment" | "quasi-experiment" | "difference-in-differences" | "random assignment" | "randomly assigned" | "randomized trial" | "treatment effect" | "treated group" | "quasi-experimental" | "staggered rollout" | "staggered adoption" | "staggered introduction")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot%29+%2B%28worker+%7C+workers+%7C+employee+%7C+employees+%7C+professional+%7C+professionals+%7C+participant+%7C+participants+%7C+freelancer+%7C+freelancers+%7C+developer+%7C+developers+%7C+consultant+%7C+consultants+%7C+lawyer+%7C+physician+%7C+clinician+%7C+writer+%7C+translator+%7C+team+%7C+teams+%7C+workplace+%7C+%22software+developer%22+%7C+%22software+developers%22+%7C+%22professional+developers%22+%7C+%22knowledge+worker%22+%7C+%22knowledge+workers%22+%7C+%22study+participants%22+%7C+%22human+participants%22+%7C+%22experiment+participants%22+%7C+occupation+%7C+occupations+%7C+job+%7C+jobs+%7C+%22O+NET%22+%7C+ONET+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29+%2B%28productivity+%7C+performance+%7C+efficiency+%7C+%22task+completion%22+%7C+%22completion+time%22+%7C+%22time+to+complete%22+%7C+%22output+quality%22+%7C+quality+%7C+accuracy+%7C+throughput+%7C+creativity+%7C+novelty+%7C+%22error+rate%22+%7C+%22task+performance%22+%7C+%22work+quality%22+%7C+%22worker+productivity%22+%7C+%22labor+productivity%22+%7C+%22productivity+gains%22+%7C+%22time+savings%22+%7C+%22completion+rate%22+%7C+%22task+accuracy%22%29+%2B%28%22randomized+controlled+trial%22+%7C+%22randomised+controlled+trial%22+%7C+%22randomized+experiment%22+%7C+%22field+experiment%22+%7C+%22laboratory+experiment%22+%7C+%22lab+experiment%22+%7C+%22pre-registered%22+%7C+preregistered+%7C+%22treatment+group%22+%7C+%22control+group%22+%7C+%22natural+experiment%22+%7C+%22quasi-experiment%22+%7C+%22difference-in-differences%22+%7C+%22random+assignment%22+%7C+%22randomly+assigned%22+%7C+%22randomized+trial%22+%7C+%22treatment+effect%22+%7C+%22treated+group%22+%7C+%22quasi-experimental%22+%7C+%22staggered+rollout%22+%7C+%22staggered+adoption%22+%7C+%22staggered+introduction%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `T2.primary`

T2 primary — technology AND occupations AND exposure constructs

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
occupation OR occupations OR occupational OR task OR tasks OR job OR jobs OR skill OR skills OR "O NET" OR ONET OR ISCO OR "task content" OR "job content" OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

**Row 3**

```
exposure OR "AI exposure" OR "occupational exposure" OR automatability OR "automation potential" OR susceptibility OR "susceptible to automation" OR "displacement risk" OR complementarity OR substitutability OR "exposure index" OR "exposure measure" OR "exposure score" OR "task-based measure" OR "expert labeling" OR "expert labelling"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=occupation+OR+occupations+OR+occupational+OR+task+OR+tasks+OR+job+OR+jobs+OR+skill+OR+skills+OR+%22O+NET%22+OR+ONET+OR+ISCO+OR+%22task+content%22+OR+%22job+content%22+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=exposure+OR+%22AI+exposure%22+OR+%22occupational+exposure%22+OR+automatability+OR+%22automation+potential%22+OR+susceptibility+OR+%22susceptible+to+automation%22+OR+%22displacement+risk%22+OR+complementarity+OR+substitutability+OR+%22exposure+index%22+OR+%22exposure+measure%22+OR+%22exposure+score%22+OR+%22task-based+measure%22+OR+%22expert+labeling%22+OR+%22expert+labelling%22&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +(occupation | occupations | occupational | task | tasks | job | jobs | skill | skills | "O NET" | ONET | ISCO | "task content" | "job content" | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification") +(exposure | "AI exposure" | "occupational exposure" | automatability | "automation potential" | susceptibility | "susceptible to automation" | "displacement risk" | complementarity | substitutability | "exposure index" | "exposure measure" | "exposure score" | "task-based measure" | "expert labeling" | "expert labelling")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28occupation+%7C+occupations+%7C+occupational+%7C+task+%7C+tasks+%7C+job+%7C+jobs+%7C+skill+%7C+skills+%7C+%22O+NET%22+%7C+ONET+%7C+ISCO+%7C+%22task+content%22+%7C+%22job+content%22+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29+%2B%28exposure+%7C+%22AI+exposure%22+%7C+%22occupational+exposure%22+%7C+automatability+%7C+%22automation+potential%22+%7C+susceptibility+%7C+%22susceptible+to+automation%22+%7C+%22displacement+risk%22+%7C+complementarity+%7C+substitutability+%7C+%22exposure+index%22+%7C+%22exposure+measure%22+%7C+%22exposure+score%22+%7C+%22task-based+measure%22+%7C+%22expert+labeling%22+%7C+%22expert+labelling%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `T2.sens_broad`

T2 sensitivity — exposure constructs without the technology block

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
occupation OR occupations OR occupational OR task OR tasks OR job OR jobs OR skill OR skills OR "O NET" OR ONET OR ISCO OR "task content" OR "job content" OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

**Row 2**

```
exposure OR "AI exposure" OR "occupational exposure" OR automatability OR "automation potential" OR susceptibility OR "susceptible to automation" OR "displacement risk" OR complementarity OR substitutability OR "exposure index" OR "exposure measure" OR "exposure score" OR "task-based measure" OR "expert labeling" OR "expert labelling"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=occupation+OR+occupations+OR+occupational+OR+task+OR+tasks+OR+job+OR+jobs+OR+skill+OR+skills+OR+%22O+NET%22+OR+ONET+OR+ISCO+OR+%22task+content%22+OR+%22job+content%22+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=exposure+OR+%22AI+exposure%22+OR+%22occupational+exposure%22+OR+automatability+OR+%22automation+potential%22+OR+susceptibility+OR+%22susceptible+to+automation%22+OR+%22displacement+risk%22+OR+complementarity+OR+substitutability+OR+%22exposure+index%22+OR+%22exposure+measure%22+OR+%22exposure+score%22+OR+%22task-based+measure%22+OR+%22expert+labeling%22+OR+%22expert+labelling%22&terms-1-field=abstract)

### Semantic Scholar bulk query

```
(occupation | occupations | occupational | task | tasks | job | jobs | skill | skills | "O NET" | ONET | ISCO | "task content" | "job content" | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification") +(exposure | "AI exposure" | "occupational exposure" | automatability | "automation potential" | susceptibility | "susceptible to automation" | "displacement risk" | complementarity | substitutability | "exposure index" | "exposure measure" | "exposure score" | "task-based measure" | "expert labeling" | "expert labelling")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28occupation+%7C+occupations+%7C+occupational+%7C+task+%7C+tasks+%7C+job+%7C+jobs+%7C+skill+%7C+skills+%7C+%22O+NET%22+%7C+ONET+%7C+ISCO+%7C+%22task+content%22+%7C+%22job+content%22+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29+%2B%28exposure+%7C+%22AI+exposure%22+%7C+%22occupational+exposure%22+%7C+automatability+%7C+%22automation+potential%22+%7C+susceptibility+%7C+%22susceptible+to+automation%22+%7C+%22displacement+risk%22+%7C+complementarity+%7C+substitutability+%7C+%22exposure+index%22+%7C+%22exposure+measure%22+%7C+%22exposure+score%22+%7C+%22task-based+measure%22+%7C+%22expert+labeling%22+%7C+%22expert+labelling%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `T3.primary`

T3 primary — technology AND labour market AND outcomes (no design block)

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
"labor market" OR "labour market" OR employment OR vacancy OR vacancies OR "job posting" OR "job postings" OR "job advertisement" OR "job ads" OR "freelance platform" OR "online labor market" OR "online labour market" OR firm OR firms OR establishment OR industry OR workforce
```

**Row 3**

```
"labor demand" OR "labour demand" OR hiring OR recruitment OR earnings OR wages OR wage OR separations OR layoffs OR "entry-level" OR junior OR "job ladder" OR substitution OR complementarity OR displacement OR "employment effects" OR "skill demand"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=%22labor+market%22+OR+%22labour+market%22+OR+employment+OR+vacancy+OR+vacancies+OR+%22job+posting%22+OR+%22job+postings%22+OR+%22job+advertisement%22+OR+%22job+ads%22+OR+%22freelance+platform%22+OR+%22online+labor+market%22+OR+%22online+labour+market%22+OR+firm+OR+firms+OR+establishment+OR+industry+OR+workforce&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22labor+demand%22+OR+%22labour+demand%22+OR+hiring+OR+recruitment+OR+earnings+OR+wages+OR+wage+OR+separations+OR+layoffs+OR+%22entry-level%22+OR+junior+OR+%22job+ladder%22+OR+substitution+OR+complementarity+OR+displacement+OR+%22employment+effects%22+OR+%22skill+demand%22&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +("labor market" | "labour market" | employment | vacancy | vacancies | "job posting" | "job postings" | "job advertisement" | "job ads" | "freelance platform" | "online labor market" | "online labour market" | firm | firms | establishment | industry | workforce) +("labor demand" | "labour demand" | hiring | recruitment | earnings | wages | wage | separations | layoffs | "entry-level" | junior | "job ladder" | substitution | complementarity | displacement | "employment effects" | "skill demand")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28%22labor+market%22+%7C+%22labour+market%22+%7C+employment+%7C+vacancy+%7C+vacancies+%7C+%22job+posting%22+%7C+%22job+postings%22+%7C+%22job+advertisement%22+%7C+%22job+ads%22+%7C+%22freelance+platform%22+%7C+%22online+labor+market%22+%7C+%22online+labour+market%22+%7C+firm+%7C+firms+%7C+establishment+%7C+industry+%7C+workforce%29+%2B%28%22labor+demand%22+%7C+%22labour+demand%22+%7C+hiring+%7C+recruitment+%7C+earnings+%7C+wages+%7C+wage+%7C+separations+%7C+layoffs+%7C+%22entry-level%22+%7C+junior+%7C+%22job+ladder%22+%7C+substitution+%7C+complementarity+%7C+displacement+%7C+%22employment+effects%22+%7C+%22skill+demand%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `T3.highprec`

T3 high precision — adds the identification block (known to over-restrict)

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
"labor market" OR "labour market" OR employment OR vacancy OR vacancies OR "job posting" OR "job postings" OR "job advertisement" OR "job ads" OR "freelance platform" OR "online labor market" OR "online labour market" OR firm OR firms OR establishment OR industry OR workforce
```

**Row 3**

```
"labor demand" OR "labour demand" OR hiring OR recruitment OR earnings OR wages OR wage OR separations OR layoffs OR "entry-level" OR junior OR "job ladder" OR substitution OR complementarity OR displacement OR "employment effects" OR "skill demand"
```

**Row 4**

```
"difference-in-differences" OR "differences-in-differences" OR "event study" OR "synthetic control" OR "instrumental variable" OR "regression discontinuity" OR "staggered adoption" OR "staggered rollout" OR "natural experiment" OR "administrative data" OR "panel data" OR "shift-share" OR "causal effect" OR "treatment effect"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=%22labor+market%22+OR+%22labour+market%22+OR+employment+OR+vacancy+OR+vacancies+OR+%22job+posting%22+OR+%22job+postings%22+OR+%22job+advertisement%22+OR+%22job+ads%22+OR+%22freelance+platform%22+OR+%22online+labor+market%22+OR+%22online+labour+market%22+OR+firm+OR+firms+OR+establishment+OR+industry+OR+workforce&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22labor+demand%22+OR+%22labour+demand%22+OR+hiring+OR+recruitment+OR+earnings+OR+wages+OR+wage+OR+separations+OR+layoffs+OR+%22entry-level%22+OR+junior+OR+%22job+ladder%22+OR+substitution+OR+complementarity+OR+displacement+OR+%22employment+effects%22+OR+%22skill+demand%22&terms-2-field=abstract&terms-3-operator=AND&terms-3-term=%22difference-in-differences%22+OR+%22differences-in-differences%22+OR+%22event+study%22+OR+%22synthetic+control%22+OR+%22instrumental+variable%22+OR+%22regression+discontinuity%22+OR+%22staggered+adoption%22+OR+%22staggered+rollout%22+OR+%22natural+experiment%22+OR+%22administrative+data%22+OR+%22panel+data%22+OR+%22shift-share%22+OR+%22causal+effect%22+OR+%22treatment+effect%22&terms-3-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +("labor market" | "labour market" | employment | vacancy | vacancies | "job posting" | "job postings" | "job advertisement" | "job ads" | "freelance platform" | "online labor market" | "online labour market" | firm | firms | establishment | industry | workforce) +("labor demand" | "labour demand" | hiring | recruitment | earnings | wages | wage | separations | layoffs | "entry-level" | junior | "job ladder" | substitution | complementarity | displacement | "employment effects" | "skill demand") +("difference-in-differences" | "differences-in-differences" | "event study" | "synthetic control" | "instrumental variable" | "regression discontinuity" | "staggered adoption" | "staggered rollout" | "natural experiment" | "administrative data" | "panel data" | "shift-share" | "causal effect" | "treatment effect")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28%22labor+market%22+%7C+%22labour+market%22+%7C+employment+%7C+vacancy+%7C+vacancies+%7C+%22job+posting%22+%7C+%22job+postings%22+%7C+%22job+advertisement%22+%7C+%22job+ads%22+%7C+%22freelance+platform%22+%7C+%22online+labor+market%22+%7C+%22online+labour+market%22+%7C+firm+%7C+firms+%7C+establishment+%7C+industry+%7C+workforce%29+%2B%28%22labor+demand%22+%7C+%22labour+demand%22+%7C+hiring+%7C+recruitment+%7C+earnings+%7C+wages+%7C+wage+%7C+separations+%7C+layoffs+%7C+%22entry-level%22+%7C+junior+%7C+%22job+ladder%22+%7C+substitution+%7C+complementarity+%7C+displacement+%7C+%22employment+effects%22+%7C+%22skill+demand%22%29+%2B%28%22difference-in-differences%22+%7C+%22differences-in-differences%22+%7C+%22event+study%22+%7C+%22synthetic+control%22+%7C+%22instrumental+variable%22+%7C+%22regression+discontinuity%22+%7C+%22staggered+adoption%22+%7C+%22staggered+rollout%22+%7C+%22natural+experiment%22+%7C+%22administrative+data%22+%7C+%22panel+data%22+%7C+%22shift-share%22+%7C+%22causal+effect%22+%7C+%22treatment+effect%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `T3.sens_noC`

T3 sensitivity — drop the outcome block, keep design

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
"labor market" OR "labour market" OR employment OR vacancy OR vacancies OR "job posting" OR "job postings" OR "job advertisement" OR "job ads" OR "freelance platform" OR "online labor market" OR "online labour market" OR firm OR firms OR establishment OR industry OR workforce
```

**Row 3**

```
"difference-in-differences" OR "differences-in-differences" OR "event study" OR "synthetic control" OR "instrumental variable" OR "regression discontinuity" OR "staggered adoption" OR "staggered rollout" OR "natural experiment" OR "administrative data" OR "panel data" OR "shift-share" OR "causal effect" OR "treatment effect"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=%22labor+market%22+OR+%22labour+market%22+OR+employment+OR+vacancy+OR+vacancies+OR+%22job+posting%22+OR+%22job+postings%22+OR+%22job+advertisement%22+OR+%22job+ads%22+OR+%22freelance+platform%22+OR+%22online+labor+market%22+OR+%22online+labour+market%22+OR+firm+OR+firms+OR+establishment+OR+industry+OR+workforce&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22difference-in-differences%22+OR+%22differences-in-differences%22+OR+%22event+study%22+OR+%22synthetic+control%22+OR+%22instrumental+variable%22+OR+%22regression+discontinuity%22+OR+%22staggered+adoption%22+OR+%22staggered+rollout%22+OR+%22natural+experiment%22+OR+%22administrative+data%22+OR+%22panel+data%22+OR+%22shift-share%22+OR+%22causal+effect%22+OR+%22treatment+effect%22&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +("labor market" | "labour market" | employment | vacancy | vacancies | "job posting" | "job postings" | "job advertisement" | "job ads" | "freelance platform" | "online labor market" | "online labour market" | firm | firms | establishment | industry | workforce) +("difference-in-differences" | "differences-in-differences" | "event study" | "synthetic control" | "instrumental variable" | "regression discontinuity" | "staggered adoption" | "staggered rollout" | "natural experiment" | "administrative data" | "panel data" | "shift-share" | "causal effect" | "treatment effect")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28%22labor+market%22+%7C+%22labour+market%22+%7C+employment+%7C+vacancy+%7C+vacancies+%7C+%22job+posting%22+%7C+%22job+postings%22+%7C+%22job+advertisement%22+%7C+%22job+ads%22+%7C+%22freelance+platform%22+%7C+%22online+labor+market%22+%7C+%22online+labour+market%22+%7C+firm+%7C+firms+%7C+establishment+%7C+industry+%7C+workforce%29+%2B%28%22difference-in-differences%22+%7C+%22differences-in-differences%22+%7C+%22event+study%22+%7C+%22synthetic+control%22+%7C+%22instrumental+variable%22+%7C+%22regression+discontinuity%22+%7C+%22staggered+adoption%22+%7C+%22staggered+rollout%22+%7C+%22natural+experiment%22+%7C+%22administrative+data%22+%7C+%22panel+data%22+%7C+%22shift-share%22+%7C+%22causal+effect%22+%7C+%22treatment+effect%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `T3.broad`

T3 recall ceiling — technology AND labour market only

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
"labor market" OR "labour market" OR employment OR vacancy OR vacancies OR "job posting" OR "job postings" OR "job advertisement" OR "job ads" OR "freelance platform" OR "online labor market" OR "online labour market" OR firm OR firms OR establishment OR industry OR workforce
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=%22labor+market%22+OR+%22labour+market%22+OR+employment+OR+vacancy+OR+vacancies+OR+%22job+posting%22+OR+%22job+postings%22+OR+%22job+advertisement%22+OR+%22job+ads%22+OR+%22freelance+platform%22+OR+%22online+labor+market%22+OR+%22online+labour+market%22+OR+firm+OR+firms+OR+establishment+OR+industry+OR+workforce&terms-1-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +("labor market" | "labour market" | employment | vacancy | vacancies | "job posting" | "job postings" | "job advertisement" | "job ads" | "freelance platform" | "online labor market" | "online labour market" | firm | firms | establishment | industry | workforce)
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28%22labor+market%22+%7C+%22labour+market%22+%7C+employment+%7C+vacancy+%7C+vacancies+%7C+%22job+posting%22+%7C+%22job+postings%22+%7C+%22job+advertisement%22+%7C+%22job+ads%22+%7C+%22freelance+platform%22+%7C+%22online+labor+market%22+%7C+%22online+labour+market%22+%7C+firm+%7C+firms+%7C+establishment+%7C+industry+%7C+workforce%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `S1.complex_tasks`

Supplementary — complex and open-ended tasks

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
worker OR workers OR employee OR employees OR professional OR professionals OR freelancer OR freelancers OR consultant OR consultants OR lawyer OR physician OR clinician OR writer OR translator OR team OR teams OR workplace OR "software developer" OR "software developers" OR "professional developers" OR "knowledge worker" OR "knowledge workers" OR "study participants" OR "human participants" OR "experiment participants" OR occupation OR occupations OR job OR jobs OR "O NET" OR ONET OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

**Row 3**

```
"open-ended" OR "ill-defined" OR ambiguous OR "complex task" OR "complex tasks" OR "multi-step" OR "long-horizon" OR "professional judgment" OR "professional judgement" OR "expert task" OR "autonomous agent"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=worker+OR+workers+OR+employee+OR+employees+OR+professional+OR+professionals+OR+freelancer+OR+freelancers+OR+consultant+OR+consultants+OR+lawyer+OR+physician+OR+clinician+OR+writer+OR+translator+OR+team+OR+teams+OR+workplace+OR+%22software+developer%22+OR+%22software+developers%22+OR+%22professional+developers%22+OR+%22knowledge+worker%22+OR+%22knowledge+workers%22+OR+%22study+participants%22+OR+%22human+participants%22+OR+%22experiment+participants%22+OR+occupation+OR+occupations+OR+job+OR+jobs+OR+%22O+NET%22+OR+ONET+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22open-ended%22+OR+%22ill-defined%22+OR+ambiguous+OR+%22complex+task%22+OR+%22complex+tasks%22+OR+%22multi-step%22+OR+%22long-horizon%22+OR+%22professional+judgment%22+OR+%22professional+judgement%22+OR+%22expert+task%22+OR+%22autonomous+agent%22&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +(worker | workers | employee | employees | professional | professionals | participant | participants | freelancer | freelancers | developer | developers | consultant | consultants | lawyer | physician | clinician | writer | translator | team | teams | workplace | "software developer" | "software developers" | "professional developers" | "knowledge worker" | "knowledge workers" | "study participants" | "human participants" | "experiment participants" | occupation | occupations | job | jobs | "O NET" | ONET | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification") +("open-ended" | "ill-defined" | ambiguous | "complex task" | "complex tasks" | "multi-step" | "long-horizon" | "professional judgment" | "professional judgement" | "expert task" | "autonomous agent")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28worker+%7C+workers+%7C+employee+%7C+employees+%7C+professional+%7C+professionals+%7C+participant+%7C+participants+%7C+freelancer+%7C+freelancers+%7C+developer+%7C+developers+%7C+consultant+%7C+consultants+%7C+lawyer+%7C+physician+%7C+clinician+%7C+writer+%7C+translator+%7C+team+%7C+teams+%7C+workplace+%7C+%22software+developer%22+%7C+%22software+developers%22+%7C+%22professional+developers%22+%7C+%22knowledge+worker%22+%7C+%22knowledge+workers%22+%7C+%22study+participants%22+%7C+%22human+participants%22+%7C+%22experiment+participants%22+%7C+occupation+%7C+occupations+%7C+job+%7C+jobs+%7C+%22O+NET%22+%7C+ONET+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29+%2B%28%22open-ended%22+%7C+%22ill-defined%22+%7C+ambiguous+%7C+%22complex+task%22+%7C+%22complex+tasks%22+%7C+%22multi-step%22+%7C+%22long-horizon%22+%7C+%22professional+judgment%22+%7C+%22professional+judgement%22+%7C+%22expert+task%22+%7C+%22autonomous+agent%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `S2.model_diversity`

Supplementary — models beyond GPT

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"Anthropic Claude" OR "Claude Code" OR DeepSeek OR Llama OR Mistral OR Qwen OR "open-weight model" OR "open-source model"
```

**Row 2**

```
worker OR workers OR employee OR employees OR professional OR professionals OR freelancer OR freelancers OR consultant OR consultants OR lawyer OR physician OR clinician OR writer OR translator OR team OR teams OR workplace OR "software developer" OR "software developers" OR "professional developers" OR "knowledge worker" OR "knowledge workers" OR "study participants" OR "human participants" OR "experiment participants" OR occupation OR occupations OR job OR jobs OR "O NET" OR ONET OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

**Row 3**

```
"task completion" OR "completion time" OR "time to complete" OR "output quality" OR creativity OR novelty OR "error rate" OR "task performance" OR "work quality" OR "worker productivity" OR "labor productivity" OR "productivity gains" OR "time savings" OR "completion rate" OR "task accuracy" OR "randomized controlled trial" OR "randomised controlled trial" OR "randomized experiment" OR "field experiment" OR "laboratory experiment" OR "lab experiment" OR "pre-registered" OR preregistered OR "treatment group" OR "control group" OR "natural experiment" OR "quasi-experiment" OR "difference-in-differences" OR "random assignment" OR "randomly assigned" OR "randomized trial" OR "treatment effect" OR "treated group" OR "quasi-experimental" OR "staggered rollout" OR "staggered adoption" OR "staggered introduction"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22Anthropic+Claude%22+OR+%22Claude+Code%22+OR+DeepSeek+OR+Llama+OR+Mistral+OR+Qwen+OR+%22open-weight+model%22+OR+%22open-source+model%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=worker+OR+workers+OR+employee+OR+employees+OR+professional+OR+professionals+OR+freelancer+OR+freelancers+OR+consultant+OR+consultants+OR+lawyer+OR+physician+OR+clinician+OR+writer+OR+translator+OR+team+OR+teams+OR+workplace+OR+%22software+developer%22+OR+%22software+developers%22+OR+%22professional+developers%22+OR+%22knowledge+worker%22+OR+%22knowledge+workers%22+OR+%22study+participants%22+OR+%22human+participants%22+OR+%22experiment+participants%22+OR+occupation+OR+occupations+OR+job+OR+jobs+OR+%22O+NET%22+OR+ONET+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22task+completion%22+OR+%22completion+time%22+OR+%22time+to+complete%22+OR+%22output+quality%22+OR+creativity+OR+novelty+OR+%22error+rate%22+OR+%22task+performance%22+OR+%22work+quality%22+OR+%22worker+productivity%22+OR+%22labor+productivity%22+OR+%22productivity+gains%22+OR+%22time+savings%22+OR+%22completion+rate%22+OR+%22task+accuracy%22+OR+%22randomized+controlled+trial%22+OR+%22randomised+controlled+trial%22+OR+%22randomized+experiment%22+OR+%22field+experiment%22+OR+%22laboratory+experiment%22+OR+%22lab+experiment%22+OR+%22pre-registered%22+OR+preregistered+OR+%22treatment+group%22+OR+%22control+group%22+OR+%22natural+experiment%22+OR+%22quasi-experiment%22+OR+%22difference-in-differences%22+OR+%22random+assignment%22+OR+%22randomly+assigned%22+OR+%22randomized+trial%22+OR+%22treatment+effect%22+OR+%22treated+group%22+OR+%22quasi-experimental%22+OR+%22staggered+rollout%22+OR+%22staggered+adoption%22+OR+%22staggered+introduction%22&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("Anthropic Claude" | "Claude Code" | DeepSeek | Llama | Mistral | Qwen | "open-weight model" | "open-source model") +(worker | workers | employee | employees | professional | professionals | participant | participants | freelancer | freelancers | developer | developers | consultant | consultants | lawyer | physician | clinician | writer | translator | team | teams | workplace | "software developer" | "software developers" | "professional developers" | "knowledge worker" | "knowledge workers" | "study participants" | "human participants" | "experiment participants" | occupation | occupations | job | jobs | "O NET" | ONET | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification") +(productivity | performance | efficiency | "task completion" | "completion time" | "time to complete" | "output quality" | quality | accuracy | throughput | creativity | novelty | "error rate" | "task performance" | "work quality" | "worker productivity" | "labor productivity" | "productivity gains" | "time savings" | "completion rate" | "task accuracy" | "randomized controlled trial" | "randomised controlled trial" | "randomized experiment" | "field experiment" | "laboratory experiment" | "lab experiment" | "pre-registered" | preregistered | "treatment group" | "control group" | "natural experiment" | "quasi-experiment" | "difference-in-differences" | "random assignment" | "randomly assigned" | "randomized trial" | "treatment effect" | "treated group" | "quasi-experimental" | "staggered rollout" | "staggered adoption" | "staggered introduction")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22Anthropic+Claude%22+%7C+%22Claude+Code%22+%7C+DeepSeek+%7C+Llama+%7C+Mistral+%7C+Qwen+%7C+%22open-weight+model%22+%7C+%22open-source+model%22%29+%2B%28worker+%7C+workers+%7C+employee+%7C+employees+%7C+professional+%7C+professionals+%7C+participant+%7C+participants+%7C+freelancer+%7C+freelancers+%7C+developer+%7C+developers+%7C+consultant+%7C+consultants+%7C+lawyer+%7C+physician+%7C+clinician+%7C+writer+%7C+translator+%7C+team+%7C+teams+%7C+workplace+%7C+%22software+developer%22+%7C+%22software+developers%22+%7C+%22professional+developers%22+%7C+%22knowledge+worker%22+%7C+%22knowledge+workers%22+%7C+%22study+participants%22+%7C+%22human+participants%22+%7C+%22experiment+participants%22+%7C+occupation+%7C+occupations+%7C+job+%7C+jobs+%7C+%22O+NET%22+%7C+ONET+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29+%2B%28productivity+%7C+performance+%7C+efficiency+%7C+%22task+completion%22+%7C+%22completion+time%22+%7C+%22time+to+complete%22+%7C+%22output+quality%22+%7C+quality+%7C+accuracy+%7C+throughput+%7C+creativity+%7C+novelty+%7C+%22error+rate%22+%7C+%22task+performance%22+%7C+%22work+quality%22+%7C+%22worker+productivity%22+%7C+%22labor+productivity%22+%7C+%22productivity+gains%22+%7C+%22time+savings%22+%7C+%22completion+rate%22+%7C+%22task+accuracy%22+%7C+%22randomized+controlled+trial%22+%7C+%22randomised+controlled+trial%22+%7C+%22randomized+experiment%22+%7C+%22field+experiment%22+%7C+%22laboratory+experiment%22+%7C+%22lab+experiment%22+%7C+%22pre-registered%22+%7C+preregistered+%7C+%22treatment+group%22+%7C+%22control+group%22+%7C+%22natural+experiment%22+%7C+%22quasi-experiment%22+%7C+%22difference-in-differences%22+%7C+%22random+assignment%22+%7C+%22randomly+assigned%22+%7C+%22randomized+trial%22+%7C+%22treatment+effect%22+%7C+%22treated+group%22+%7C+%22quasi-experimental%22+%7C+%22staggered+rollout%22+%7C+%22staggered+adoption%22+%7C+%22staggered+introduction%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `S3.entry_level`

Supplementary — entry-level and skill formation

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
"entry-level" OR "early career" OR junior OR novice OR apprentice OR apprenticeship OR "skill formation" OR "on-the-job learning" OR "career ladder" OR deskilling OR "graduate hiring"
```

**Row 3**

```
"labor market" OR "labour market" OR employment OR vacancy OR vacancies OR "job posting" OR "job postings" OR "job advertisement" OR "job ads" OR "freelance platform" OR "online labor market" OR "online labour market" OR firm OR firms OR establishment OR industry OR workforce OR worker OR workers OR employee OR employees OR professional OR professionals OR freelancer OR freelancers OR consultant OR consultants OR lawyer OR physician OR clinician OR writer OR translator OR team OR teams OR workplace OR "software developer" OR "software developers" OR "professional developers" OR "knowledge worker" OR "knowledge workers" OR "study participants" OR "human participants" OR "experiment participants" OR occupation OR occupations OR job OR jobs OR "O NET" OR ONET OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=%22entry-level%22+OR+%22early+career%22+OR+junior+OR+novice+OR+apprentice+OR+apprenticeship+OR+%22skill+formation%22+OR+%22on-the-job+learning%22+OR+%22career+ladder%22+OR+deskilling+OR+%22graduate+hiring%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22labor+market%22+OR+%22labour+market%22+OR+employment+OR+vacancy+OR+vacancies+OR+%22job+posting%22+OR+%22job+postings%22+OR+%22job+advertisement%22+OR+%22job+ads%22+OR+%22freelance+platform%22+OR+%22online+labor+market%22+OR+%22online+labour+market%22+OR+firm+OR+firms+OR+establishment+OR+industry+OR+workforce+OR+worker+OR+workers+OR+employee+OR+employees+OR+professional+OR+professionals+OR+freelancer+OR+freelancers+OR+consultant+OR+consultants+OR+lawyer+OR+physician+OR+clinician+OR+writer+OR+translator+OR+team+OR+teams+OR+workplace+OR+%22software+developer%22+OR+%22software+developers%22+OR+%22professional+developers%22+OR+%22knowledge+worker%22+OR+%22knowledge+workers%22+OR+%22study+participants%22+OR+%22human+participants%22+OR+%22experiment+participants%22+OR+occupation+OR+occupations+OR+job+OR+jobs+OR+%22O+NET%22+OR+ONET+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +("entry-level" | "early career" | junior | novice | apprentice | apprenticeship | "skill formation" | "on-the-job learning" | "career ladder" | deskilling | "graduate hiring") +("labor market" | "labour market" | employment | vacancy | vacancies | "job posting" | "job postings" | "job advertisement" | "job ads" | "freelance platform" | "online labor market" | "online labour market" | firm | firms | establishment | industry | workforce | worker | workers | employee | employees | professional | professionals | participant | participants | freelancer | freelancers | developer | developers | consultant | consultants | lawyer | physician | clinician | writer | translator | team | teams | workplace | "software developer" | "software developers" | "professional developers" | "knowledge worker" | "knowledge workers" | "study participants" | "human participants" | "experiment participants" | occupation | occupations | job | jobs | "O NET" | ONET | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28%22entry-level%22+%7C+%22early+career%22+%7C+junior+%7C+novice+%7C+apprentice+%7C+apprenticeship+%7C+%22skill+formation%22+%7C+%22on-the-job+learning%22+%7C+%22career+ladder%22+%7C+deskilling+%7C+%22graduate+hiring%22%29+%2B%28%22labor+market%22+%7C+%22labour+market%22+%7C+employment+%7C+vacancy+%7C+vacancies+%7C+%22job+posting%22+%7C+%22job+postings%22+%7C+%22job+advertisement%22+%7C+%22job+ads%22+%7C+%22freelance+platform%22+%7C+%22online+labor+market%22+%7C+%22online+labour+market%22+%7C+firm+%7C+firms+%7C+establishment+%7C+industry+%7C+workforce+%7C+worker+%7C+workers+%7C+employee+%7C+employees+%7C+professional+%7C+professionals+%7C+participant+%7C+participants+%7C+freelancer+%7C+freelancers+%7C+developer+%7C+developers+%7C+consultant+%7C+consultants+%7C+lawyer+%7C+physician+%7C+clinician+%7C+writer+%7C+translator+%7C+team+%7C+teams+%7C+workplace+%7C+%22software+developer%22+%7C+%22software+developers%22+%7C+%22professional+developers%22+%7C+%22knowledge+worker%22+%7C+%22knowledge+workers%22+%7C+%22study+participants%22+%7C+%22human+participants%22+%7C+%22experiment+participants%22+%7C+occupation+%7C+occupations+%7C+job+%7C+jobs+%7C+%22O+NET%22+%7C+ONET+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `S4.global_south`

Supplementary — developing countries

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"generative AI" OR "generative artificial intelligence" OR GenAI OR "large language model" OR "large language models" OR LLM OR "foundation model" OR "AI assistant" OR "AI agent" OR "agentic AI" OR "AI tool" OR chatbot OR ChatGPT OR "GPT-4" OR "GitHub Copilot" OR "Microsoft 365 Copilot" OR "M365 Copilot" OR "Security Copilot" OR "Cursor IDE" OR "Cursor AI" OR "Claude Code" OR "Anthropic Claude" OR DeepSeek OR Midjourney OR "Stable Diffusion" OR "DALL-E" OR "Google Translate" OR "machine translation" OR "AI scribe"
```

**Row 2**

```
"developing country" OR "developing countries" OR "low-income country" OR "middle-income country" OR "Global South" OR Africa OR Kenya OR Nigeria OR India OR Brazil OR Indonesia OR "emerging economy"
```

**Row 3**

```
worker OR workers OR employee OR employees OR professional OR professionals OR freelancer OR freelancers OR consultant OR consultants OR lawyer OR physician OR clinician OR writer OR translator OR team OR teams OR workplace OR "software developer" OR "software developers" OR "professional developers" OR "knowledge worker" OR "knowledge workers" OR "study participants" OR "human participants" OR "experiment participants" OR occupation OR occupations OR job OR jobs OR "O NET" OR ONET OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification" OR "labor market" OR "labour market" OR employment OR vacancy OR vacancies OR "job posting" OR "job postings" OR "job advertisement" OR "job ads" OR "freelance platform" OR "online labor market" OR "online labour market" OR firm OR firms OR establishment OR industry OR workforce
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22generative+AI%22+OR+%22generative+artificial+intelligence%22+OR+GenAI+OR+%22large+language+model%22+OR+%22large+language+models%22+OR+LLM+OR+%22foundation+model%22+OR+%22AI+assistant%22+OR+%22AI+agent%22+OR+%22agentic+AI%22+OR+%22AI+tool%22+OR+chatbot+OR+ChatGPT+OR+%22GPT-4%22+OR+%22GitHub+Copilot%22+OR+%22Microsoft+365+Copilot%22+OR+%22M365+Copilot%22+OR+%22Security+Copilot%22+OR+%22Cursor+IDE%22+OR+%22Cursor+AI%22+OR+%22Claude+Code%22+OR+%22Anthropic+Claude%22+OR+DeepSeek+OR+Midjourney+OR+%22Stable+Diffusion%22+OR+%22DALL-E%22+OR+%22Google+Translate%22+OR+%22machine+translation%22+OR+%22AI+scribe%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=%22developing+country%22+OR+%22developing+countries%22+OR+%22low-income+country%22+OR+%22middle-income+country%22+OR+%22Global+South%22+OR+Africa+OR+Kenya+OR+Nigeria+OR+India+OR+Brazil+OR+Indonesia+OR+%22emerging+economy%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=worker+OR+workers+OR+employee+OR+employees+OR+professional+OR+professionals+OR+freelancer+OR+freelancers+OR+consultant+OR+consultants+OR+lawyer+OR+physician+OR+clinician+OR+writer+OR+translator+OR+team+OR+teams+OR+workplace+OR+%22software+developer%22+OR+%22software+developers%22+OR+%22professional+developers%22+OR+%22knowledge+worker%22+OR+%22knowledge+workers%22+OR+%22study+participants%22+OR+%22human+participants%22+OR+%22experiment+participants%22+OR+occupation+OR+occupations+OR+job+OR+jobs+OR+%22O+NET%22+OR+ONET+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22+OR+%22labor+market%22+OR+%22labour+market%22+OR+employment+OR+vacancy+OR+vacancies+OR+%22job+posting%22+OR+%22job+postings%22+OR+%22job+advertisement%22+OR+%22job+ads%22+OR+%22freelance+platform%22+OR+%22online+labor+market%22+OR+%22online+labour+market%22+OR+firm+OR+firms+OR+establishment+OR+industry+OR+workforce&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("generative AI" | "generative artificial intelligence" | GenAI | "large language model" | "large language models" | LLM | "foundation model" | "AI assistant" | "AI agent" | "agentic AI" | "AI tool" | chatbot | ChatGPT | "GPT-4" | "GitHub Copilot" | "Microsoft 365 Copilot" | "M365 Copilot" | "Security Copilot" | "Cursor IDE" | "Cursor AI" | "Claude Code" | "Anthropic Claude" | DeepSeek | Midjourney | "Stable Diffusion" | "DALL-E" | "Google Translate" | "machine translation" | "AI scribe") +("developing country" | "developing countries" | "low-income country" | "middle-income country" | "Global South" | Africa | Kenya | Nigeria | India | Brazil | Indonesia | "emerging economy") +(worker | workers | employee | employees | professional | professionals | participant | participants | freelancer | freelancers | developer | developers | consultant | consultants | lawyer | physician | clinician | writer | translator | team | teams | workplace | "software developer" | "software developers" | "professional developers" | "knowledge worker" | "knowledge workers" | "study participants" | "human participants" | "experiment participants" | occupation | occupations | job | jobs | "O NET" | ONET | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification" | "labor market" | "labour market" | employment | vacancy | vacancies | "job posting" | "job postings" | "job advertisement" | "job ads" | "freelance platform" | "online labor market" | "online labour market" | firm | firms | establishment | industry | workforce)
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22generative+AI%22+%7C+%22generative+artificial+intelligence%22+%7C+GenAI+%7C+%22large+language+model%22+%7C+%22large+language+models%22+%7C+LLM+%7C+%22foundation+model%22+%7C+%22AI+assistant%22+%7C+%22AI+agent%22+%7C+%22agentic+AI%22+%7C+%22AI+tool%22+%7C+chatbot+%7C+ChatGPT+%7C+%22GPT-4%22+%7C+%22GitHub+Copilot%22+%7C+%22Microsoft+365+Copilot%22+%7C+%22M365+Copilot%22+%7C+%22Security+Copilot%22+%7C+%22Cursor+IDE%22+%7C+%22Cursor+AI%22+%7C+%22Claude+Code%22+%7C+%22Anthropic+Claude%22+%7C+DeepSeek+%7C+Midjourney+%7C+%22Stable+Diffusion%22+%7C+%22DALL-E%22+%7C+%22Google+Translate%22+%7C+%22machine+translation%22+%7C+%22AI+scribe%22%29+%2B%28%22developing+country%22+%7C+%22developing+countries%22+%7C+%22low-income+country%22+%7C+%22middle-income+country%22+%7C+%22Global+South%22+%7C+Africa+%7C+Kenya+%7C+Nigeria+%7C+India+%7C+Brazil+%7C+Indonesia+%7C+%22emerging+economy%22%29+%2B%28worker+%7C+workers+%7C+employee+%7C+employees+%7C+professional+%7C+professionals+%7C+participant+%7C+participants+%7C+freelancer+%7C+freelancers+%7C+developer+%7C+developers+%7C+consultant+%7C+consultants+%7C+lawyer+%7C+physician+%7C+clinician+%7C+writer+%7C+translator+%7C+team+%7C+teams+%7C+workplace+%7C+%22software+developer%22+%7C+%22software+developers%22+%7C+%22professional+developers%22+%7C+%22knowledge+worker%22+%7C+%22knowledge+workers%22+%7C+%22study+participants%22+%7C+%22human+participants%22+%7C+%22experiment+participants%22+%7C+occupation+%7C+occupations+%7C+job+%7C+jobs+%7C+%22O+NET%22+%7C+ONET+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22+%7C+%22labor+market%22+%7C+%22labour+market%22+%7C+employment+%7C+vacancy+%7C+vacancies+%7C+%22job+posting%22+%7C+%22job+postings%22+%7C+%22job+advertisement%22+%7C+%22job+ads%22+%7C+%22freelance+platform%22+%7C+%22online+labor+market%22+%7C+%22online+labour+market%22+%7C+firm+%7C+firms+%7C+establishment+%7C+industry+%7C+workforce%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)


---

## `S5.agentic`

Supplementary — agentic and autonomous coding agents

### arXiv advanced form: one row per block, field = Abstract, operator AND

**Row 1**

```
"agentic AI" OR "AI agent" OR "autonomous agent" OR "coding agent" OR "software agent" OR "agent workflow" OR "Claude Code" OR "Cursor IDE" OR "agentic coding" OR "AI teammate"
```

**Row 2**

```
worker OR workers OR employee OR employees OR professional OR professionals OR freelancer OR freelancers OR consultant OR consultants OR lawyer OR physician OR clinician OR writer OR translator OR team OR teams OR workplace OR "software developer" OR "software developers" OR "professional developers" OR "knowledge worker" OR "knowledge workers" OR "study participants" OR "human participants" OR "experiment participants" OR occupation OR occupations OR job OR jobs OR "O NET" OR ONET OR "SOC code" OR "SOC codes" OR "Standard Occupational Classification" OR "occupational classification"
```

**Row 3**

```
"task completion" OR "completion time" OR "time to complete" OR "output quality" OR creativity OR novelty OR "error rate" OR "task performance" OR "work quality" OR "worker productivity" OR "labor productivity" OR "productivity gains" OR "time savings" OR "completion rate" OR "task accuracy" OR "randomized controlled trial" OR "randomised controlled trial" OR "randomized experiment" OR "field experiment" OR "laboratory experiment" OR "lab experiment" OR "pre-registered" OR preregistered OR "treatment group" OR "control group" OR "natural experiment" OR "quasi-experiment" OR "difference-in-differences" OR "random assignment" OR "randomly assigned" OR "randomized trial" OR "treatment effect" OR "treated group" OR "quasi-experimental" OR "staggered rollout" OR "staggered adoption" OR "staggered introduction"
```

[Open prefilled in arXiv](https://arxiv.org/search/advanced?advanced=&classification-include_cross_list=include&start=0&size=50&date-filter_by=date_range&date-from_date=2022-01-01&date-date_type=submitted_date&terms-0-operator=AND&terms-0-term=%22agentic+AI%22+OR+%22AI+agent%22+OR+%22autonomous+agent%22+OR+%22coding+agent%22+OR+%22software+agent%22+OR+%22agent+workflow%22+OR+%22Claude+Code%22+OR+%22Cursor+IDE%22+OR+%22agentic+coding%22+OR+%22AI+teammate%22&terms-0-field=abstract&terms-1-operator=AND&terms-1-term=worker+OR+workers+OR+employee+OR+employees+OR+professional+OR+professionals+OR+freelancer+OR+freelancers+OR+consultant+OR+consultants+OR+lawyer+OR+physician+OR+clinician+OR+writer+OR+translator+OR+team+OR+teams+OR+workplace+OR+%22software+developer%22+OR+%22software+developers%22+OR+%22professional+developers%22+OR+%22knowledge+worker%22+OR+%22knowledge+workers%22+OR+%22study+participants%22+OR+%22human+participants%22+OR+%22experiment+participants%22+OR+occupation+OR+occupations+OR+job+OR+jobs+OR+%22O+NET%22+OR+ONET+OR+%22SOC+code%22+OR+%22SOC+codes%22+OR+%22Standard+Occupational+Classification%22+OR+%22occupational+classification%22&terms-1-field=abstract&terms-2-operator=AND&terms-2-term=%22task+completion%22+OR+%22completion+time%22+OR+%22time+to+complete%22+OR+%22output+quality%22+OR+creativity+OR+novelty+OR+%22error+rate%22+OR+%22task+performance%22+OR+%22work+quality%22+OR+%22worker+productivity%22+OR+%22labor+productivity%22+OR+%22productivity+gains%22+OR+%22time+savings%22+OR+%22completion+rate%22+OR+%22task+accuracy%22+OR+%22randomized+controlled+trial%22+OR+%22randomised+controlled+trial%22+OR+%22randomized+experiment%22+OR+%22field+experiment%22+OR+%22laboratory+experiment%22+OR+%22lab+experiment%22+OR+%22pre-registered%22+OR+preregistered+OR+%22treatment+group%22+OR+%22control+group%22+OR+%22natural+experiment%22+OR+%22quasi-experiment%22+OR+%22difference-in-differences%22+OR+%22random+assignment%22+OR+%22randomly+assigned%22+OR+%22randomized+trial%22+OR+%22treatment+effect%22+OR+%22treated+group%22+OR+%22quasi-experimental%22+OR+%22staggered+rollout%22+OR+%22staggered+adoption%22+OR+%22staggered+introduction%22&terms-2-field=abstract)

### Semantic Scholar bulk query

```
("agentic AI" | "AI agent" | "autonomous agent" | "coding agent" | "software agent" | "agent workflow" | "Claude Code" | "Cursor IDE" | "agentic coding" | "AI teammate") +(worker | workers | employee | employees | professional | professionals | participant | participants | freelancer | freelancers | developer | developers | consultant | consultants | lawyer | physician | clinician | writer | translator | team | teams | workplace | "software developer" | "software developers" | "professional developers" | "knowledge worker" | "knowledge workers" | "study participants" | "human participants" | "experiment participants" | occupation | occupations | job | jobs | "O NET" | ONET | "SOC code" | "SOC codes" | "Standard Occupational Classification" | "occupational classification") +(productivity | performance | efficiency | "task completion" | "completion time" | "time to complete" | "output quality" | quality | accuracy | throughput | creativity | novelty | "error rate" | "task performance" | "work quality" | "worker productivity" | "labor productivity" | "productivity gains" | "time savings" | "completion rate" | "task accuracy" | "randomized controlled trial" | "randomised controlled trial" | "randomized experiment" | "field experiment" | "laboratory experiment" | "lab experiment" | "pre-registered" | preregistered | "treatment group" | "control group" | "natural experiment" | "quasi-experiment" | "difference-in-differences" | "random assignment" | "randomly assigned" | "randomized trial" | "treatment effect" | "treated group" | "quasi-experimental" | "staggered rollout" | "staggered adoption" | "staggered introduction")
```

[Open in Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%28%22agentic+AI%22+%7C+%22AI+agent%22+%7C+%22autonomous+agent%22+%7C+%22coding+agent%22+%7C+%22software+agent%22+%7C+%22agent+workflow%22+%7C+%22Claude+Code%22+%7C+%22Cursor+IDE%22+%7C+%22agentic+coding%22+%7C+%22AI+teammate%22%29+%2B%28worker+%7C+workers+%7C+employee+%7C+employees+%7C+professional+%7C+professionals+%7C+participant+%7C+participants+%7C+freelancer+%7C+freelancers+%7C+developer+%7C+developers+%7C+consultant+%7C+consultants+%7C+lawyer+%7C+physician+%7C+clinician+%7C+writer+%7C+translator+%7C+team+%7C+teams+%7C+workplace+%7C+%22software+developer%22+%7C+%22software+developers%22+%7C+%22professional+developers%22+%7C+%22knowledge+worker%22+%7C+%22knowledge+workers%22+%7C+%22study+participants%22+%7C+%22human+participants%22+%7C+%22experiment+participants%22+%7C+occupation+%7C+occupations+%7C+job+%7C+jobs+%7C+%22O+NET%22+%7C+ONET+%7C+%22SOC+code%22+%7C+%22SOC+codes%22+%7C+%22Standard+Occupational+Classification%22+%7C+%22occupational+classification%22%29+%2B%28productivity+%7C+performance+%7C+efficiency+%7C+%22task+completion%22+%7C+%22completion+time%22+%7C+%22time+to+complete%22+%7C+%22output+quality%22+%7C+quality+%7C+accuracy+%7C+throughput+%7C+creativity+%7C+novelty+%7C+%22error+rate%22+%7C+%22task+performance%22+%7C+%22work+quality%22+%7C+%22worker+productivity%22+%7C+%22labor+productivity%22+%7C+%22productivity+gains%22+%7C+%22time+savings%22+%7C+%22completion+rate%22+%7C+%22task+accuracy%22+%7C+%22randomized+controlled+trial%22+%7C+%22randomised+controlled+trial%22+%7C+%22randomized+experiment%22+%7C+%22field+experiment%22+%7C+%22laboratory+experiment%22+%7C+%22lab+experiment%22+%7C+%22pre-registered%22+%7C+preregistered+%7C+%22treatment+group%22+%7C+%22control+group%22+%7C+%22natural+experiment%22+%7C+%22quasi-experiment%22+%7C+%22difference-in-differences%22+%7C+%22random+assignment%22+%7C+%22randomly+assigned%22+%7C+%22randomized+trial%22+%7C+%22treatment+effect%22+%7C+%22treated+group%22+%7C+%22quasi-experimental%22+%7C+%22staggered+rollout%22+%7C+%22staggered+adoption%22+%7C+%22staggered+introduction%22%29&year=2022-&fields=title%2Cyear%2Cvenue%2CexternalIds&limit=100)
