# ALT University Admissions Assistant

[![Python](https://img.shields.io/badge/python-3.9%2B-1f6feb.svg)](https://www.python.org/)
[![Telegram Bot](https://img.shields.io/badge/Telegram-Bot-26A5E4.svg)](https://core.telegram.org/bots)
[![RAG](https://img.shields.io/badge/RAG-FAISS-ff7a00.svg)](https://github.com/facebookresearch/faiss)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)

A multilingual Telegram bot for the ALT University admissions office. It answers questions about admissions, programs, tuition, scholarships, dormitory, and contacts using Retrieval-Augmented Generation (RAG) from official ALT University sources.

## Highlights
- Multilingual: Kazakh, Russian, English
- Admissions-focused UX with quick-topic buttons
- Source-grounded answers only
- Automated knowledge base build on startup
- Simple local or Docker deploy

## Quick Start

### 1) Configure
```bash
cp .env.example .env
# Set TELEGRAM_TOKEN and OPENAI_API_KEY in .env
```

### 2) Install & Run (Local)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python RAG_bot/bot_main.py
```

### 3) Run with Docker
```bash
docker-compose up -d --build
```

## How It Works
1) Source list lives in `data/alt_sources.json`
2) On startup, the bot builds FAISS indexes per language under `faiss_index/<lang>`
3) User question is matched against the language-specific index
4) LLM answers strictly from retrieved context and lists sources

## Configuration
Environment variables:
```env
TELEGRAM_TOKEN=your_telegram_bot_token_here
OPENAI_API_KEY=your_openai_api_key_here
ALT_SOURCES_PATH=./data/alt_sources.json
ALT_INDEX_ROOT=./faiss_index
OPENAI_BASE_URL=
```
Relative paths are resolved from the project root, so the same `.env` works locally and in Docker.

## Documentation
- Overview: `docs/OVERVIEW.md`
- Operations: `docs/OPERATIONS.md`
- Sources management: `docs/SOURCES.md`
- Deployment: `docs/DEPLOYMENT.md`

## Project Structure
```
RAG_bot/
  bot_main.py        # Entry point
  bot_handlers.py    # Conversation logic
  bot_config.py      # Copy and UX texts
  bot_utils.py       # Keyboards and helpers
  Requests.py        # Retrieval + LLM response
  indexer.py         # URL ingestion + FAISS
  knowledge_base.py  # Multi-language index builder

data/
  alt_sources.json   # Official sources for RAG
```

## License
MIT
