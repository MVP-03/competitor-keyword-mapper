import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


def fetch_page(url: str, timeout: int = 8) -> str | None:
    try:
        resp = requests.get(url, headers=HEADERS, timeout=timeout)
        if resp.status_code == 200:
            return resp.text
    except Exception:
        pass
    return None


def extract_meta(html: str, url: str) -> dict:
    soup = BeautifulSoup(html, "lxml")
    domain = urlparse(url).netloc.replace("www.", "")

    title = soup.title.get_text(strip=True) if soup.title else ""

    meta_desc = ""
    meta = soup.find("meta", attrs={"name": "description"})
    if meta:
        meta_desc = meta.get("content", "")

    og_desc = ""
    og = soup.find("meta", attrs={"property": "og:description"})
    if og:
        og_desc = og.get("content", "")

    h1s = [h.get_text(strip=True) for h in soup.find_all("h1")][:3]
    h2s = [h.get_text(strip=True) for h in soup.find_all("h2")][:5]

    pricing_link = None
    for a in soup.find_all("a", href=True):
        href = a["href"].lower()
        if "pricing" in href or "plans" in href:
            pricing_link = urljoin(url, a["href"])
            break

    return {
        "domain": domain,
        "url": url,
        "title": title,
        "description": meta_desc or og_desc,
        "headings": h1s + h2s,
        "pricing_url": pricing_link,
    }


def scrape_competitor(url: str) -> dict:
    html = fetch_page(url)
    if not html:
        return {"domain": urlparse(url).netloc.replace("www.", ""), "url": url, "error": "fetch failed"}
    return extract_meta(html, url)


def scrape_all(domains_urls: dict) -> dict:
    results = {}
    for domain, url in domains_urls.items():
        print(f"  Scraping: {domain}")
        results[domain] = scrape_competitor(url)
    return results
