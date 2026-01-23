# Operations

## Startup Behavior
On startup, the bot ensures a knowledge base exists:
- Builds `faiss_index/<lang>` for each language in `data/alt_sources.json`
- Skips rebuilding if a language index already exists and is not empty

## Rebuilding Indexes
To force a rebuild:
```bash
rm -rf faiss_index/kk faiss_index/ru faiss_index/en
python RAG_bot/bot_main.py
```

## Updating the Knowledge Base
1) Edit `data/alt_sources.json`
2) Remove the corresponding language index folder
3) Restart the bot

The same `.env` file works for local and Docker because relative paths are resolved from the project root.

## Logging
Logs use Python's default logging configuration and are printed to stdout. Watch logs for indexing errors or missing sources.

## Docker Notes
The container builds the knowledge base on startup. Ensure `.env` is mounted and includes required API keys.
