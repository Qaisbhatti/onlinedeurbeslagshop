# Onlinedeurbeslagshop

Dutch door hardware retailer.

## What this is

Python scraper that collects structured data from **Onlinedeurbeslagshop**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `onlinedeurbeslagshop_scraper.py` — entry point.

Run:

```bash
python onlinedeurbeslagshop_scraper.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `all_onlinedeurbeslagshop_data.csv` — scraped output (~50.0 MB).

> **Note:** the original dataset was 191.1 MB. It has been truncated to ~50.0 MB for this repository (GitHub has a 100 MB per-file limit). Truncation strategy: `truncated_text`.

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
