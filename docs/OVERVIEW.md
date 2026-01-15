# Overview

ALT University Admissions Assistant is a Telegram bot that answers admissions questions in Kazakh, Russian, and English. It uses RAG with FAISS and official ALT University web pages to provide concise, source-grounded answers.

## Core Goals
- Help applicants with accurate admissions information
- Keep responses on-topic and verifiable
- Provide a consistent tri‑language experience

## User Experience
The main menu offers topic buttons that map to common admissions intents:
- Admission requirements
- Programs
- Tuition & fees
- Scholarships
- Dormitory
- International applicants
- Contacts

Users can also ask free-form questions. The bot responds in the same language as the question.

## Architecture
- **Knowledge base**: `data/alt_sources.json` (official ALT sources)
- **Indexing**: `RAG_bot/knowledge_base.py` builds FAISS indexes per language
- **Retrieval**: `RAG_bot/Requests.py` loads the language index and retrieves context
- **Bot UX**: `RAG_bot/bot_handlers.py` and `RAG_bot/bot_config.py`

## Safety & Scope
- The bot answers only from retrieved context
- If information is missing, it directs the user to the admissions office
- No off-topic or speculative answers
