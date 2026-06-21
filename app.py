import argparse
import json

from scraper.search import search_all
from scraper.extractor import scrape_all
from analyzer.mapper import build_keyword_map, score_competitors
from analyzer.report import print_summary, save_csv, save_json


def load_keywords(keywords_arg: str, file_arg: str) -> list:
    if file_arg:
        with open(file_arg) as f:
            data = json.load(f)
        if isinstance(data, list):
            return data
        if isinstance(data, dict) and "keywords" in data:
            return data["keywords"]
        raise ValueError("keywords JSON must be a list or {keywords: [...]}")
    if keywords_arg:
        return [kw.strip() for kw in keywords_arg.split(",") if kw.strip()]
    raise ValueError("Pass --keywords or --keywords-file")


def main():
    parser = argparse.ArgumentParser(
        description="Map competitors by keyword using live web search and page scraping"
    )
    parser.add_argument("--keywords", help="Comma-separated keywords, e.g. 'email finder,lead enrichment'")
    parser.add_argument("--keywords-file", help="JSON file with keyword list")
    parser.add_argument("--max-results", type=int, default=10, help="Search results per keyword (default: 10)")
    parser.add_argument("--scrape", action="store_true", help="Scrape competitor homepages for metadata")
    parser.add_argument("--top", type=int, default=20, help="Number of top competitors to display")
    parser.add_argument("--output-csv", help="Save keyword matrix as CSV")
    parser.add_argument("--output-json", help="Save full results as JSON")
    parser.add_argument("--min-coverage", type=float, default=0.0,
                        help="Only show competitors matching this fraction of keywords (0.0-1.0)")
    args = parser.parse_args()

    keywords = load_keywords(args.keywords, args.keywords_file)
    print(f"\nKeywords ({len(keywords)}): {', '.join(keywords)}")

    print("\n[1/3] Searching...")
    results_by_keyword = search_all(keywords, max_results=args.max_results)

    print("\n[2/3] Mapping competitors...")
    competitor_keywords, competitor_urls = build_keyword_map(results_by_keyword)
    scored = score_competitors(competitor_keywords, keywords)

    if args.min_coverage > 0:
        scored = [s for s in scored if s["coverage"] >= args.min_coverage]

    scraped = {}
    if args.scrape:
        print(f"\n[3/3] Scraping top {min(args.top, len(competitor_urls))} competitor pages...")
        top_domains = {s["domain"]: competitor_urls[s["domain"]] for s in scored[:args.top] if s["domain"] in competitor_urls}
        scraped = scrape_all(top_domains)
    else:
        print("\n[3/3] Skipping scrape (pass --scrape to fetch page metadata)")

    print_summary(scored[:args.top], scraped, keywords)

    if args.output_csv:
        save_csv(scored, keywords, args.output_csv)
    if args.output_json:
        save_json(scored, scraped, args.output_json)


if __name__ == "__main__":
    main()
