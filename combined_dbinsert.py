import csv
import json
import mysql.connector
from datetime import datetime
from getpass import getpass

# MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="news_user",
    password=getpass("Enter MySQL password: "),
    database="news_db"
)

cursor = conn.cursor()

# Read existing URLs to prevent duplicates
cursor.execute("SELECT url FROM news_articles")
existing_urls = {row[0] for row in cursor.fetchall()}

news_data = []

# Read TOI CSV
with open("toi_news.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        news_data.append({
            "title": row["Headline"],
            "url": row["Link"],
            "scraped_at": datetime.now().isoformat(timespec="seconds")
        })

# Read Deccan JSON
with open("deccan_data.json", "r", encoding="utf-8") as file:
    deccan_news = json.load(file)
    news_data.extend(deccan_news)

# Insert only new records
inserted = 0
skipped = 0

query = """
INSERT INTO news_articles (title, url, scraped_at)
VALUES (%s, %s, %s)
"""

for news in news_data:
    url = news["url"]

    if url and url not in existing_urls:
        cursor.execute(query, (
            news["title"],
            url,
            news["scraped_at"]
        ))
        existing_urls.add(url)
        inserted += 1
    else:
        skipped += 1

conn.commit()

print("Total records processed:", len(news_data))
print("New records inserted:", inserted)
print("Duplicate records skipped:", skipped)

cursor.close()
conn.close()
