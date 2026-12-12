# Paper-Agent 🎓 Your Cyber PhD Supervisor · Daily Paper Briefing

**English | [简体中文](README.zh-CN.md)**

> Every day, Paper-Agent pulls new arXiv papers in your field and has an LLM play a **strict, sharp-tongued PhD supervisor** who reviews each one against *your own* research context: is it worth reading, and what does it mean for your project? The result is pushed to WeChat as a daily digest.

## How it differs from a normal arXiv alert

| Typical arXiv alert | Paper-Agent |
|---|---|
| A pile of titles and abstracts matched by keyword | A **one-line core contribution** for every paper |
| You judge the quality yourself | **Pros & cons**: is the baseline weak? Is it just A+B? |
| Pushes papers unrelated to your project too | Judges **relevance** to your research context: suggests one actionable experiment if relevant, says "Skip" if not |

## What a daily report looks like

```
🎓 Demo's Research Digest
────────────────────────────
📄 <Paper title (links to arXiv)>
   Authors · Date

   One-liner: proposes a new loss function for ...
   Pros & cons:
     + closed-loop experiments on a real robot
     − only compared with 2021 baselines; essentially A+B
   Relevance: its latency-compensation module is worth borrowing; try ... on your teleoperation platform
```

Set `"language": "en"` for a subscriber to receive the reviews in English.

## Pipeline

```
arXiv search (keywords × categories, last N days)
        │
        ▼
LLM review of each paper (supervisor persona + your research context)
        │
        ▼
HTML daily report ──► pushed to WeChat via PushPlus
```

## Quick start

```bash
git clone https://github.com/Alwoytace/paper-agent.git
cd paper-agent
pip install -r requirements.txt

cp .env.example .env                       # add your LLM API key and PushPlus token
cp data/users.example.json data/users.json # add your keywords and research context

python main.py
```

- **LLM**: defaults to DeepSeek-V3 on [SiliconFlow](https://siliconflow.cn). Any OpenAI-compatible API works: set `LLM_BASE_URL` and `LLM_MODEL`.
- **Delivery**: [PushPlus](https://www.pushplus.plus) sends the report to WeChat; get a token on its website. To use email, Slack, etc., see [Customisation](#customisation).

## Configuring subscribers: `data/users.json`

You can list several people; each gets their own report.

| Field | Meaning |
|---|---|
| `name` | Name shown in the report title |
| `is_active` | Set to `false` to pause this subscriber |
| `research_keywords` | arXiv search keywords (combined with OR) |
| `arxiv_categories` | Optional category filter; default `cs.RO / cs.CV / cs.AI / eess.SP` |
| `context_prompt` | **The key field**: a few sentences on your project and interests; the supervisor judges relevance from it |
| `push_token` | Push token. Put the **name of an environment variable** here (e.g. `PUSHPLUS_TOKEN`), not the token itself |
| `language` | `zh` or `en` |

`.env` and `data/users.json` are in `.gitignore` and will not be committed.

## Running automatically with GitHub Actions

1. Fork this repository.
2. Under **Settings → Secrets and variables → Actions**, add:
   - `LLM_API_KEY`
   - `PUSHPLUS_TOKEN`
   - `USERS_DB_SECRET`: paste the full contents of your `users.json`
3. On the **Actions** tab, click **Run workflow** once to check the result.
4. **The daily schedule is off by default.** To turn it on, uncomment the `schedule` lines in [`.github/workflows/daily_run.yml`](.github/workflows/daily_run.yml) (default: 00:00 UTC every day).

## Project structure

```
├── main.py                         # entry point: for each subscriber → fetch → review → push
├── config/settings.py              # API settings, subscriber loading
├── core/fetcher.py                 # arXiv search
├── core/analyzer.py                # LLM review
├── core/notifier.py                # PushPlus delivery
├── templates/supervisor_prompt.py  # supervisor persona prompt
└── data/users.example.json         # example subscriber config
```

## Customisation

- **Supervisor style**: edit [`templates/supervisor_prompt.py`](templates/supervisor_prompt.py).
- **Delivery channel**: replace [`core/notifier.py`](core/notifier.py) with email, Feishu, Slack, etc.

## License

[MIT](LICENSE)
