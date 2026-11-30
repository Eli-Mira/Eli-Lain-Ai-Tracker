# Eli Lain — AI/Tech News & Free LLM Provider Tracker

Daily automated digest of AI/tech news from GitHub, Reddit, Hacker News, arXiv, and tech RSS feeds, plus live tracking of free LLM providers (OpenRouter, Cloudflare, Groq, Cohere, Mistral, Google, Zhipu, HF, OpenRouter, NVIDIA, Cerebras) and GitHub trending tools/skills. Runs on GitHub Actions (06:00 UTC), renders a dark-theme HTML report, and optionally pushes to Discord/Telegram/Cloudflare Pages.

## Who This Is For

Engineers who want a single daily briefing of model releases, research papers, tool launches, and provider health — without manually checking 10+ sources. Built for local runs and CI.

## Quickstart

```bash
# Clone and install
git clone https://github.com/Eli-Mira/Eli-Lain-Ai-Tracker
cd Eli-Lain-Ai-Tracker
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-lock.txt
pip install -e ./src/tracker-core --no-deps
pip install -e . --no-deps

# Configure secrets (copy .env.example to .env and fill in)
# At minimum: GITHUB_TOKEN for higher rate limits
# Optional: REDDIT_*, YOUTUBE_API_KEY, NOTIFICATION_CHANNEL + channel creds

# Run once locally (fetches news, stores to SQLite, generates report)
python main.py today --theme lain

# Or run the full audit (news + provider probes + tool discovery)
python main.py audit --theme lain
```

## Architecture

```mermaid
flowchart LR
    subgraph Sources
        GH[GitHub Releases]
        RD[Reddit RSS]
        HN[Hacker News / Algolia]
        AX[arXiv RSS]
        RSS[Tech RSS Feeds]
        OR[OpenRouter Catalog]
        UR[UnoRouter Catalog]
        FL[FreeLLMAPI Local DB]
        SK[Skills.sh]
        GT[GitHub Trending]
    end

    subgraph Pipeline
        FETCH[Fetch / Adapters]
        DEDUP[Deduplicate & Filter]
        SUMM[Summarize (opt-in)]
        SCORE[Score & Categorize]
        STORE[(SQLite: news.db)]
    end

    subgraph Intel
        PROBE[Provider Prober]
        DISC[Tool/Skill Discovery]
        EVAL[Project Evaluation]
    end

    subgraph Output
        REPORT[HTML Report (Lain theme)]
        PUB[Cloudflare Pages]
        TG[Telegram]
        DC[Discord]
    end

    Sources --> FETCH
    FETCH --> DEDUP
    DEDUP --> SUMM
    SUMM --> SCORE
    SCORE --> STORE
    STORE --> REPORT
    FL --> PROBE
    OR --> DISC
    UR --> DISC
    SK --> DISC
    GT --> DISC
    DISC --> EVAL
    EVAL --> REPORT
    REPORT --> PUB
    REPORT --> TG
    REPORT --> DC
```

## Key Features

- **News aggregation**: GitHub releases, Reddit (r/MachineLearning, r/LocalLLaMA, etc.), Hacker News, arXiv (cs.AI, cs.CL, cs.LG, cs.CV, cs.NE), TechCrunch/Verge/VentureBeat AI feeds
- **Provider health**: Probes 28 free-tier LLM endpoints via FreeLLMAPI; classifies LIVE / DEGRADED / BROKEN_KEY / EXHAUSTED / PAYWALLED / UNKNOWN with evidence
- **Tool/skill discovery**: OpenRouter models/providers, UnoRouter catalog, Skills.sh (all-time/trending/hot), GitHub Trending repos — advisory only, never auto-installs
- **Deduplication**: URL + fuzzy title matching with configurable threshold
- **Relevance scoring**: Keyword-based + importance weighting; filters non-AI noise
- **HTML report**: Dark "Lain" theme, responsive, offline-safe, no external dependencies when exported
- **Notifications**: Telegram, Discord, file (email removed); opt-in via `NOTIFICATION_CHANNEL`
- **CI/CD**: Daily GitHub Action (06:00 UTC), test suite runs on every push, artifact upload, optional Cloudflare Pages deploy

## Commands

```bash
# News tracking
python main.py run              # Full cycle (fetch -> process -> store -> push breaking)
python main.py today            # run + generate report for today
python main.py report           # Generate report from stored data
python main.py list --days 7    # List recent news items
python main.py summary          # Weekly category breakdown
python main.py health           # Source health table

# Provider tracking
python main.py providers        # List loaded providers with status
python main.py probe            # Probe all enabled providers (skipped in CI)
python main.py audit            # Full audit: load + probe + discover + report

# Discovery
python main.py discover         # Refresh model/provider/skill/tool catalogs

# Public export & publishing
python main.py export-public --public-dir ./public   # Sanitized single-file HTML
python main.py publish --public-dir ./public         # Deploy to Cloudflare Pages + notify
```

## Testing

```bash
# Run unit + integration tests (excludes browser tests)
python -m pytest tests/ -q --ignore=tests/test_intel_reporter.py --ignore=tests/test_project_report_ui.py --ignore=tests/test_release_decision_first.py --ignore=tests/test_dependency_lock.py

# Full suite with Chromium (requires: python -m playwright install --with-deps chromium)
python -m pytest tests/ -q
```

## Configuration

| Variable | Required | Description |
|----------|----------|-------------|
| `GITHUB_TOKEN` | No | Higher GitHub API rate limit |
| `REDDIT_CLIENT_ID` / `REDDIT_CLIENT_SECRET` | No | PRAW auth (falls back to RSS) |
| `YOUTUBE_API_KEY` | No | YouTube Data API v3 key |
| `NOTIFICATION_CHANNEL` | No | `telegram`, `discord`, `file`, or `none` |
| `TELEGRAM_BOT_TOKEN` / `TELEGRAM_CHAT_ID` | If telegram | Bot token and chat ID |
| `DISCORD_BOT_TOKEN` / `DISCORD_CHANNEL_ID` | If discord | Bot token and channel ID |
| `SUMMARIZER_API_KEY` / `MODEL` / `URL` | If AI summaries | All three required; `--enable-ai-summary` flag |
| `FREELLMAPI_API_KEY` | Local only | Local FreeLLMAPI instance auth |
| `UNOROUTER_API_KEY` | No | UnoRouter key-accessible catalog |
| `VERCEL_OIDC_TOKEN` | No | Skills.sh private catalog |

Copy `.env.example` to `.env` and fill in. GitHub Actions uses repository secrets.

## Data & Artifacts

- `data/news.db` — SQLite store for news items (persisted across CI runs via cache)
- `data/intel_state.json` — Discovery state (models, providers, tools, skills)
- `data/provider_state.json` — Provider probe history
- `data/health.json` / `data/feed_health.json` — Source health tracking
- `reports/eli-lain_YYYYMMDD_HHMMSS.html` — Full HTML reports
- `public/index.html` — Sanitized single-file export for public hosting

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Elijah (Eli | إلياس)