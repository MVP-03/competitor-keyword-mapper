from collections import defaultdict
from urllib.parse import urlparse


SKIP_DOMAINS = {
    "reddit.com", "linkedin.com", "twitter.com", "x.com",
    "youtube.com", "facebook.com", "wikipedia.org", "g2.com",
    "capterra.com", "trustpilot.com", "producthunt.com",
    "medium.com", "quora.com", "forbes.com", "techcrunch.com",
    "crunchbase.com", "glassdoor.com", "indeed.com",
}


def is_skip_domain(domain: str) -> bool:
    for skip in SKIP_DOMAINS:
        if skip in domain:
            return True
    return False


def build_keyword_map(results_by_keyword: dict) -> tuple:
    competitor_keywords = defaultdict(set)
    competitor_urls = {}

    for keyword, results in results_by_keyword.items():
        for result in results:
            domain = result.get("domain", "")
            if not domain or is_skip_domain(domain):
                continue
            competitor_keywords[domain].add(keyword)
            if domain not in competitor_urls:
                competitor_urls[domain] = result.get("url", f"https://{domain}")

    return competitor_keywords, competitor_urls


def score_competitors(competitor_keywords: dict, all_keywords: list) -> list:
    total = len(all_keywords)
    scored = []
    for domain, keywords in competitor_keywords.items():
        scored.append({
            "domain": domain,
            "keywords_matched": len(keywords),
            "coverage": round(len(keywords) / total, 3),
            "keywords": sorted(keywords),
        })
    return sorted(scored, key=lambda x: x["keywords_matched"], reverse=True)


def build_matrix(scored: list, all_keywords: list) -> list:
    rows = []
    for item in scored:
        row = {"domain": item["domain"]}
        for kw in all_keywords:
            row[kw] = "Y" if kw in item["keywords"] else ""
        row["coverage"] = f"{item['coverage']:.0%}"
        rows.append(row)
    return rows
