# Automation: Playwright + Steel + Jev + local Qwen

Automated collection of documents (invoices/bills) from supplier portals, built to run
**locally** where possible.

## What each tool does

| Tool | Role |
|------|------|
| **Playwright** | Drives the browser — logs in, navigates, downloads (the reliable default) |
| **Steel** | The browser environment Playwright runs on — add for stable sessions / anti-bot |
| **Jev** | A *decision model* for browser navigation — adapts when a page layout changes *(confirm whether it runs locally)* |
| **Qwen (local, via Ollama)** | Reads & classifies the downloaded documents (extraction), running locally — no cloud cost |

> Note: **download = code (Playwright)**; AI is only used for **reading/classifying** the
> documents (Qwen) and, optionally, **adaptive navigation** (Jev). For a stable portal,
> plain Playwright is enough.

## Pipeline

```
login → navigate → download → (unlock) → extract/classify (Qwen) → reconcile → save
```

## Dashboard

A **Streamlit** dashboard shows the pipeline, its parts and status:

```bash
streamlit run app.py
```

**Preview link** (private — opens for the owner when signed in):
https://claude.ai/artifact/SRCf4nLHyuQaZc9bbDXduV

## Project layout

```
config/suppliers.json   # sample supplier: Total Energy (accounts, target folders; no secrets)
src/config.py           # load env vars + config
src/browser.py          # Playwright / Steel browser setup
src/login.py            # supplier login (credentials from env)
src/navigate.py         # navigation (Playwright; Jev hook for adaptive steps)
src/download.py         # download documents + skip already-downloaded (idempotent)
src/extract.py          # local Qwen (Ollama) reads/classifies a document
src/reconcile.py        # expected vs downloaded -> flag gaps
src/main.py             # orchestrates the pipeline
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env        # then fill in your credentials (never commit .env)
# for local Qwen:
#   install Ollama, then: ollama pull qwen2.5
python -m src.main
```

## Security

- Credentials live in **`.env`** (git-ignored) — never in code or committed.
- This repo is a **starter scaffold**; the login/navigation steps are stubs to fill in
  from a real portal walkthrough (use `playwright codegen <url>` to record them).
