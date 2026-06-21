from duckduckgo_search import DDGS
from urllib.parse import urlparse


def search_keyword(query: str, max_results: int = 10) -> list:
    results = []
    try:
        with DDGS() as ddgs:
            raw = ddgs.text(query, max_results=max_results)
            for r in raw:
                domain = urlparse(r.get("href", "")).netloc.replace("www.", "")
                results.append({
                    "keyword": query,
                    "title": r.get("title", ""),
                    "url": r.get("href", ""),
                    "domain": domain,
                    "snippet": r.get("body", ""),
                })
    except Exception as e:
        print(f"  [warn] Search failed for '{query}': {e}")
    return results


def search_all(keywords: list, max_results: int = 10) -> dict:
    results_by_keyword = {}
    for kw in keywords:
        print(f"  Searching: {kw}")
        results_by_keyword[kw] = search_keyword(kw, max_results)
    return results_by_keyword
