# Automated News Scraper Using Python and MySQL
## Project Overview
This project is an automated news scraping application developed using Python. It collects news headlines and URLs from Times of India (TOI) and Deccan Chronicle.
The collected news data is stored in CSV and JSON files and then inserted into a MySQL database.
## Technologies Used
- Python
- Requests
- BeautifulSoup
- RSS Feed
- CSV and JSON
- MySQL
- MySQL Connector

## Project Features
- Extracts news headlines and URLs from two news sources.
- Uses TOI RSS feed to collect news.
- Uses BeautifulSoup for Deccan Chronicle scraping.
- Saves collected data in CSV and JSON formats.
- Stores news records in MySQL.
- Checks duplicate URLs before inserting records.
- Automates the complete process using `main.py`.

## Project Structure

```text
Machine_Test_2/
│
├── main.py
├── toi_rss_scraper.py
├── toi_scraper.py
├── deccan_scraper.py
├── combined_dbinsert.py
├── newscrape_common.py
├── sources.py
├── requirements.txt
├── README.md
├── .gitignore
├── toi_news.csv
└── deccan_data.json
```
## Installation and Setup
1. Clone the repository:
```bash
git clone https://github.com/priyanka05mvs-gif/automated-news-scraper.git
```
2. Open the project folder:
```bash
cd automated-news-scraper
```
3. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```
4. Install dependencies:
```bash
pip install -r requirements.txt
```
5. Create a MySQL database named `news_db` and a table named `news_articles`.
6. Run the application:
```bash
python main.py
```
7. Enter your MySQL password when prompted.
## Database Details
Database: `news_db`
Table:`news_articles`
## Columns:
- id
- title
- url
- scraped_at
## Testing
During testing, the application successfully collected and stored 32 news records in the MySQL database.
## Future Improvements
- Add more news sources.
- Schedule automatic scraping.
- Develop a web dashboard to display news articles.

## Author
Priyanka
