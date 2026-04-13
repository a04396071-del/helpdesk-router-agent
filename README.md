# helpdesk-router-agent

A small starter project that routes helpdesk questions to specialist agents using the OpenAI Agents SDK.

## What this does

- Defines a `TriageAgent` that can hand off to:
  - `BillingAgent`
  - `DocsAgent`
- Includes a local FAQ tool (`search_faq`) backed by `data/faq.json`.
- Exposes a CLI entry point:

```bash
python -m app.main "How do I update my invoice address?"
```

## Setup

```bash
python -m pip install -e .[dev]
cp .env.example .env
```

Set your API key in your shell or `.env`:

```bash
export OPENAI_API_KEY="your_key_here"
```

## Run

```bash
python -m app.main "How do I reset my password?"
```

## Test

```bash
pytest
```

## Notes

If `OPENAI_API_KEY` is missing, the CLI falls back to a local keyword-based route/answer path so basic behavior still works for development.
