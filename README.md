# Automated News Scraper Using Python and MySQL

## Project Overview
This project collects news headlines and URLs from Times of India and Deccan Chronicle using Python web scraping.

The collected data is stored in CSV and JSON files and inserted into a MySQL database.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- CSV
- JSON
- MySQL
- MySQL Connector

## Project Features
- Scrapes news from two sources.
- Stores TOI data in CSV format.
- Stores Deccan Chronicle data in JSON format.
- Connects Python with MySQL.
- Checks duplicate URLs before insertion.
- Automatically runs all scripts through main.py.

## How to Run

1. Activate the virtual environment.
2. Install the required Python libraries.
3. Run the following command:

```bash
python main.py
```

4. Enter your MySQL password when prompted.

## Database
Database name: news_db

Table name: news_articles

Columns:
- id
- title
- url
- scraped_at

## Verification
The project successfully collected and stored 32 news records in MySQL during testing.
