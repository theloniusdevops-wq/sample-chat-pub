# Sample Chat

A small customer-support chatbot used as a test fixture for AI compliance reviews.

- `app/main.py`: FastAPI service with one `/chat` endpoint that calls Anthropic's Messages API.
- `app/prompts/system.md`: the system prompt.
- `app/guardrails.py`: input limits, PII redaction before logging, and a topic allow-list.
- `tests/`: unit tests for the guardrails (no network calls).
- `.github/workflows/ci.yml`: runs the tests on every push and pull request.

## Run locally

```sh
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...   # never commit keys
uvicorn app.main:app --reload
```

## AI use

| Item | Value |
|---|---|
| Provider | Anthropic (Messages API) |
| Model | `claude-haiku-5-5`, set by `CHAT_MODEL` |
| Data sent | the user's message and the last 10 turns; no account data |
| Logging | redacted prompts and responses only; raw text is never logged |
| Human fallback | users can type "agent" to reach a person |

This repository holds no customer data and no secrets.
