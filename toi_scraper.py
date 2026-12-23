import requests
from bs4 import BeautifulSoup

url = "https://timesofindia.indiatimes.com/topic/kerala/news"

response = requests.get(url, timeout=20)

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print("Website Title:", soup.title.get_text(strip=True) if soup.title else "Not found")


