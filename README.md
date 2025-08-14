# F1 Drivers Career Stats Scraper 🏎️

A single-file Python scraper that collects **career stats** for every current Formula 1 driver directly from the official F1 website.  
Uses `requests` for fetching pages and `BeautifulSoup` for parsing HTML.

---

## Introduction
This project fetches the **Drivers** page, follows each driver’s profile link, and extracts the **CAREER STATS** section.  
It pairs each stat label with its value in one pass using `zip()` and outputs a clean dictionary per driver.

Half-points are preserved (e.g., `1288.5`) and “best finish” style values (e.g., `1 (x4)`) are kept as-is for accuracy.

---

## Features
- 📄 **Complete Roster** – Grabs stats for every current F1 driver.  
- ⏱ **Efficient Looping** – One-pass `zip()` pairing of `<dt>` and `<dd>`.  
- 🎯 **Accurate Data** – Keeps half-points and combined count formats intact.  
- 📊 **Readable Output** – Human-friendly keys, perfect for quick CSV export later.

---

## Technologies Used
- **Python 3.x** – General-purpose programming language.  
- **Requests** – For HTTP requests and page fetching.  
- **BeautifulSoup4** – For parsing HTML and extracting elements.

---

## Sample Output
```
{'Driver Name': 'Oscar Piastri', 'Grand Prix Entered': '60', 'Career Points': '673', 'Highest Race Finish': '1 (x8)', 'Podiums': '22', 'Highest Grid Position': '1 (x4)', 'Pole Positions': '4', 'World Championships': '0', 'DNFs': '3'}
{'Driver Name': 'Carlos Sainz', 'Grand Prix Entered': '220', 'Career Points': '1288.5', 'Highest Race Finish': '1 (x4)', 'Podiums': '27', 'Highest Grid Position': '1 (x6)', 'Pole Positions': '6', 'World Championships': '0', 'DNFs': '40'}
```
