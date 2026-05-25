# Telegram Jira Bot

FastAPI Telegram webhook that guides users through a ticket flow and creates Jira issues.

## Environment

Create `.env` with:

```text
TELEGRAM_BOT_TOKEN_JIRA=replace-me
JIRA_URL=https://example.atlassian.net
JIRA_EMAIL=replace-me
JIRA_API_TOKEN=replace-me
JIRA_ISSUE_TYPE=Task
```

## Install

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Run

```bash
.venv/bin/uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

Configure Telegram webhook to:

```text
https://your-public-url/bot/webhook
```

## Manual Check

```bash
curl -X POST http://127.0.0.1:8001/bot/webhook \
  -H "Content-Type: application/json" \
  -d '{"message":{"text":"/ticket","chat":{"id":123}}}'
```

## Tests

```bash
python -m unittest
```
