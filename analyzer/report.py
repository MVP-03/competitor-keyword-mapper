import csv
import json


def print_summary(scored: list, scraped: dict, all_keywords: list) -> None:
    print("\n" + "=" * 60)
    print("  Competitor Keyword Map")
    print("=" * 60)
    print(f"  Keywords tracked:  {len(all_keywords)}")
    print(f"  Competitors found: {len(scored)}")
    print()

    print(f"  {'Domain':<35} {'Keywords':>10}  {'Coverage':>10}")
    print(f"  {'-'*35} {'-'*10}  {'-'*10}")
    for item in scored[:20]:
        print(f"  {item['domain']:<35} {item['keywords_matched']:>10}  {item['coverage']:>9.0%}")

    print()
    print("=" * 60)
    print("  Keyword Coverage Matrix (top 15 competitors)")
    print("=" * 60)
    print()
    header = f"  {'Domain':<30}" + "".join(f"  {kw[:14]:<14}" for kw in all_keywords)
    print(header)
    print("  " + "-" * (28 + 16 * len(all_keywords)))
    for item in scored[:15]:
        row = f"  {item['domain']:<30}"
        for kw in all_keywords:
            mark = "Y" if kw in item["keywords"] else ""
            row += f"  {mark:<14}"
        print(row)

    print()
    if scraped:
        print("=" * 60)
        print("  Page Intelligence (scraped metadata)")
        print("=" * 60)
        for domain, info in list(scraped.items())[:10]:
            if "error" in info:
                continue
            print(f"\n  {domain}")
            if info.get("title"):
                print(f"    Title:       {info['title'][:70]}")
            if info.get("description"):
                print(f"    Description: {info['description'][:100]}")
            if info.get("pricing_url"):
                print(f"    Pricing:     {info['pricing_url']}")
        print()


def save_csv(scored: list, all_keywords: list, path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["domain", "keywords_matched", "coverage"] + all_keywords)
        writer.writeheader()
        for item in scored:
            row = {
                "domain": item["domain"],
                "keywords_matched": item["keywords_matched"],
                "coverage": f"{item['coverage']:.0%}",
            }
            for kw in all_keywords:
                row[kw] = "Y" if kw in item["keywords"] else ""
            writer.writerow(row)
    print(f"Saved CSV: {path}")


def save_json(scored: list, scraped: dict, path: str) -> None:
    output = {"competitors": scored, "scraped": scraped}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)
    print(f"Saved JSON: {path}")
