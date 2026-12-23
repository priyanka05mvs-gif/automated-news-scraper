import requests
import xml.etree.ElementTree as ET
import csv
url = "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"

response = requests.get(url, timeout=20)

print("Status Code:", response.status_code)

root = ET.fromstring(response.content)

for item in root.findall(".//item")[:10]:
    print("Headline:", item.findtext("title"))
    print("Link:", item.findtext("link"))
    print("-" * 50)
with open("toi_news.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Headline", "Link"])

    for item in root.findall(".//item")[:10]:
        headline = item.findtext("title")
        link = item.findtext("link")

        writer.writerow([headline, link])

print("News saved successfully in toi_news.csv")
