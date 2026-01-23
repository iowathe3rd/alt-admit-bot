# Deployment (Docker)

## Prerequisites
- Docker and Docker Compose installed
- `.env` file with `TELEGRAM_TOKEN` and `OPENAI_API_KEY`
 - Optional: `ALT_SOURCES_PATH` and `ALT_INDEX_ROOT` (relative paths work everywhere)

## Build and Run
```bash
docker-compose up -d --build
```

## Run Without Compose
```bash
docker build -t alt-admissions-bot:latest .
docker rm -f alt-admissions-bot
docker run -d --name alt-admissions-bot --env-file .env \
  -v "$(pwd)/data:/app/data:ro" \
  -v alt_admissions_faiss:/app/faiss_index \
  alt-admissions-bot:latest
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
Use the same `.env` for local and Docker. Relative paths are resolved from the project root.
