import requests
from bs4 import BeautifulSoup
import json
from newscrape_common import clean_text, get_current_time
from sources import SOURCES

url = SOURCES["deccan_chronicle"]

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=20)

print("Status Code:", response.status_code)

response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

news_data = []

for article in soup.find_all("a", href=True):
    title = clean_text(article.get_text())

    if len(title) > 30:
        news_data.append({
            "title": title,
            "url": article["href"],
            "scraped_at": get_current_time()
        })

news_data = news_data[:10]

with open("deccan_data.json", "w", encoding="utf-8") as file:
    json.dump(news_data, file, indent=4, ensure_ascii=False)

print("Total news collected:", len(news_data))
print("Data saved in deccan_data.json")
