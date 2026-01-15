# Sources Management

The bot relies on official ALT University web pages. Sources are configured in `data/alt_sources.json`.

## Format
```json
[
  {"lang": "ru", "category": "admission", "url": "https://alt.edu.kz/ru/postupayushhim/"},
  {"lang": "kk", "category": "admission", "url": "https://alt.edu.kz/oqugha-tuesushilerge/"},
  {"lang": "en", "category": "admission", "url": "https://alt.edu.kz/en/admission/"}
]
```

- `lang`: `kk`, `ru`, or `en`
- `category`: internal tag for grouping (admission, scholarship, exam, program, international)
- `url`: official ALT University URL

## Best Practices
- Use official ALT University pages only
- Keep core admission pages in all three languages
- Add program pages only when they are stable and updated
- Remove outdated or duplicated pages to reduce noise

## Validation
If a page fails to load during indexing, it is skipped and logged. Ensure URLs are reachable and public.
