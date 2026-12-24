# 📰 Automated News Scraper

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=0:141E30,100:243B55&height=180&section=header&text=Automated%20News%20Scraper&fontSize=35&fontColor=ffffff&animation=fadeIn" width="100%" />
</p>

<p align="center">
  <b>A Python-based web scraping project that collects news headlines and stores them in CSV, JSON and MySQL.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-Database-orange?logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/BeautifulSoup-Web%20Scraping-green" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 🚀 About The Project

Automated News Scraper is a Python application designed to collect news headlines and URLs from **Times of India** and **Deccan Chronicle**.

It uses RSS feeds and web scraping techniques to extract news data, saves the results in CSV and JSON formats, and stores records in a MySQL database.

## ✨ Features

- Scrapes news headlines and URLs from two news sources.
- Uses Times of India RSS feeds.
- Uses BeautifulSoup for Deccan Chronicle scraping.
- Stores news in CSV and JSON files.
- Inserts news records into MySQL.
- Checks duplicate URLs before database insertion.
- Runs the complete process through `main.py`.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | HTTP requests |
| BeautifulSoup | Web scraping |
| RSS Feed | News extraction |
| CSV & JSON | Data storage |
| MySQL | Database |
| MySQL Connector | Database connection |

## 📂 Project Structure

```text
automated-news-scraper/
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

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/priyanka05mvs-gif/automated-news-scraper.git
```

**2. Open the project folder**

```bash
cd automated-news-scraper
```

**3. Create a virtual environment**

```bash
python3 -m venv venv
```

**4. Activate the virtual environment**

```bash
source venv/bin/activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Configure MySQL**

Create a database named `news_db` and a table named `news_articles` with the required columns:

- id
- title
- url
- scraped_at

**7. Run the project**

```bash
python main.py
```

Enter your MySQL password when prompted.

## 📊 Testing Results

The project was tested successfully and collected **32 news records** in the MySQL database.

## 🔮 Future Improvements

- Add more news sources.
- Schedule automatic news scraping.
- Build a web dashboard.
- Improve error handling and logging.

## 👩‍💻 Author

**Priyanka**

Aspiring Python Developer | Web Development Enthusiast

<p align="center">
  <a href="https://github.com/priyanka05mvs-gif">GitHub</a> •
  <a href="https://www.linkedin.com/in/priyanka3003">LinkedIn</a>
</p>

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>
