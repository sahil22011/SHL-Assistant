import requests
from bs4 import BeautifulSoup
import json
import time

BASE_URL = "https://www.shl.com/solutions/products/product-catalog/"

headers = {
    "User-Agent": "Mozilla/5.0"
}


def get_description(url):
    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code != 200:
            return ""

        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")

        text = " ".join([p.get_text(strip=True) for p in paragraphs[:5]])

        return text[:1000]

    except Exception as e:
        print(f"Error fetching description: {e}")
        return ""


def scrape_catalog():

    print("Fetching SHL catalog...")

    response = requests.get(BASE_URL, headers=headers)

    if response.status_code != 200:
        print("Failed to fetch catalog")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    links = soup.find_all("a")

    assessments = []
    seen_urls = set()

    for link in links:

        href = link.get("href")
        text = link.get_text(strip=True)

        if not href:
            continue

        if "/products/" not in href:
            continue

        if href.startswith("/"):
            href = "https://www.shl.com" + href

        if href in seen_urls:
            continue

        seen_urls.add(href)

        print(f"Scraping: {text}")

        description = get_description(href)

        assessment = {
            "name": text if text else "Unknown",
            "url": href,
            "description": description,
            "test_type": "Unknown"
        }

        assessments.append(assessment)

        time.sleep(1)

    print(f"\nTotal assessments: {len(assessments)}")

    with open("data/catalog.json", "w", encoding="utf-8") as f:
        json.dump(assessments, f, indent=2, ensure_ascii=False)

    print("Saved enriched catalog to data/catalog.json")


if __name__ == "__main__":
    scrape_catalog()