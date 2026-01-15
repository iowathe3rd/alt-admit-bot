# Deployment (Docker)

## Prerequisites
- Docker and Docker Compose installed
- `.env` file with `TELEGRAM_TOKEN` and `OPENAI_API_KEY`

## Build and Run
```bash
docker-compose up -d --build
```

## Logs
```bash
docker-compose logs -f telegram-bot
```

## Data and Indexes
- Sources are mounted read-only at `/app/data`
- Indexes are stored in a named volume at `/app/faiss_index`

To rebuild indexes:
```bash
docker-compose down
# Remove volume if you want a full rebuild
# docker volume rm alt-admissions-bot_faiss_index

docker-compose up -d --build
```

## Environment Overrides
`docker-compose.yml` sets:
- `ALT_SOURCES_PATH=/app/data/alt_sources.json`
- `ALT_INDEX_ROOT=/app/faiss_index`

You can override them in `.env` if needed.
