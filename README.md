<div align="center">

# Competitor Keyword Mapper

**Find who ranks for your keywords, map the competitive landscape, and scrape their pages — all from a terminal.**

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python&logoColor=white)
![DuckDuckGo](https://img.shields.io/badge/Search-DuckDuckGo-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

</div>

---

## What it does

Takes a set of product category keywords, searches DuckDuckGo for each one, and builds a map of which domains appear across which keywords. Optionally scrapes competitor homepages to pull title, meta description, headings, and pricing page links.

Output: a ranked competitor list by keyword coverage, a keyword matrix (who shows up where), and page-level intelligence for each competitor.

No API keys. No paid subscriptions. Runs locally.

---

## Table of Contents

- [Quickstart](#quickstart)
- [How It Works](#how-it-works)
- [Input: Keyword File](#input-keyword-file)
- [Sample Output](#sample-output)
- [Scraping Mode](#scraping-mode)
- [CLI Reference](#cli-reference)
- [Project Structure](#project-structure)
- [Limitations](#limitations)

---

## Quickstart

```bash
git clone https://github.com/MVP-03/competitor-keyword-mapper.git
cd competitor-keyword-mapper
pip install -r requirements.txt

# Quick run with inline keywords
python app.py --keywords "email finder,lead enrichment,sales intelligence"

# Run from keyword file with page scraping
python app.py --keywords-file data/keywords_sample.json --scrape

# Filter to competitors with 50%+ keyword coverage, export to CSV
python app.py --keywords-file data/keywords_sample.json --min-coverage 0.5 --output-csv results.csv
```

---

## How It Works

```
keywords.json
    |
    v
[1] Search DuckDuckGo for each keyword
    - Fetches top N results per keyword
    - Skips noise domains (Reddit, LinkedIn, G2, etc.)
    |
    v
[2] Build keyword-to-competitor map
    - Groups results by domain
    - Counts how many keywords each domain appears in
    - Scores coverage: matched / total keywords
    |
    v
[3] (Optional) Scrape competitor homepages
    - Fetches title, meta description, h1/h2 headings
    - Detects pricing page link
    |
    v
Terminal report + optional CSV / JSON export
```

---

## Input: Keyword File

```json
{
  "keywords": [
    "email finder tool",
    "lead enrichment software",
    "sales intelligence platform",
    "b2b contact database",
    "cold email automation"
  ]
}
```

Or pass inline: `--keywords "email finder,lead enrichment,b2b data"`

---

## Sample Output

```
Keywords (5): email finder tool, lead enrichment software, sales intelligence platform, b2b contact database, cold email automation

[1/3] Searching...
  Searching: email finder tool
  Searching: lead enrichment software
  ...

[2/3] Mapping competitors...

============================================================
  Competitor Keyword Map
============================================================
  Keywords tracked:    5
  Competitors found:  23

  Domain                              Keywords    Coverage
  -----------------------------------  ----------  ----------
  apollo.io                                    5      100%
  hunter.io                                    4       80%
  zoominfo.com                                 4       80%
  clearbit.com                                 3       60%
  lusha.com                                    3       60%
  seamless.ai                                  3       60%
  cognism.com                                  2       40%
  clay.com                                     2       40%

============================================================
  Keyword Coverage Matrix (top 15 competitors)
============================================================

  Domain                         email finder    lead enrichm    sales intell    b2b contact     cold email
  -----------------------------------------------------------
  apollo.io                      Y               Y               Y               Y               Y
  hunter.io                      Y               Y               Y               Y
  zoominfo.com                   Y                               Y               Y               Y
  clearbit.com                   Y               Y               Y
  lusha.com                                      Y               Y               Y

============================================================
  Page Intelligence (scraped metadata)
============================================================

  apollo.io
    Title:       Apollo.io | The All-In-One Sales Intelligence Platform
    Description: Find, contact, and close your ideal buyers with Apollo's data
    Pricing:     https://www.apollo.io/pricing

  hunter.io
    Title:       Hunter - Find email addresses in seconds
    Description: Hunter lets you find professional email addresses in seconds
    Pricing:     https://hunter.io/pricing
```

---

## Scraping Mode

Add `--scrape` to fetch homepage metadata for each discovered competitor.

The scraper:
- Sends a standard browser User-Agent to avoid blocks
- Extracts: page title, meta description, og:description, h1/h2 headings, pricing page link
- Gracefully skips pages that block or time out (8s timeout)
- Does not bypass CAPTCHAs or use rotating proxies — some pages will fail

Scraping respects `robots.txt` in spirit — it only fetches the homepage, not crawling multiple pages.

---

## CLI Reference

```bash
# Inline keywords
python app.py --keywords "keyword one,keyword two,keyword three"

# From JSON file
python app.py --keywords-file data/keywords_sample.json

# More search results per keyword (default: 10)
python app.py --keywords-file data/keywords_sample.json --max-results 15

# Include page scraping
python app.py --keywords-file data/keywords_sample.json --scrape

# Only show competitors with 60%+ keyword coverage
python app.py --keywords-file data/keywords_sample.json --min-coverage 0.6

# Export results
python app.py --keywords-file data/keywords_sample.json --output-csv results.csv
python app.py --keywords-file data/keywords_sample.json --output-json results.json

# All flags together
python app.py --keywords-file data/keywords_sample.json --scrape --min-coverage 0.4 --output-csv out.csv
```

---

## Project Structure

```
competitor-keyword-mapper/
├── app.py                        # CLI entry point
├── scraper/
│   ├── search.py                 # DuckDuckGo search per keyword
│   └── extractor.py              # Homepage scraper (title, meta, headings, pricing link)
├── analyzer/
│   ├── mapper.py                 # Keyword map builder, coverage scorer, matrix builder
│   └── report.py                 # Terminal report, CSV and JSON export
├── data/
│   └── keywords_sample.json      # Example keyword set (sales intelligence space)
└── requirements.txt
```

---

## Limitations

- Results depend on DuckDuckGo ranking at time of run — rerun weekly for fresh data
- Some competitor pages block scraping or return 403s — those are skipped gracefully
- Noise filtering (Reddit, LinkedIn, G2, etc.) is a static list — add domains to `SKIP_DOMAINS` in `mapper.py` as needed
- Not designed for high-volume keyword sets (50+) without adding rate-limit delays

---

## License

MIT
