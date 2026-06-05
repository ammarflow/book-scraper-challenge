# Book Price Scraper



A Python-based web scraper designed to track book prices and categories from `books.toscrape.com`. This project was built as part of a coding challenge to demonstrate data extraction, database management, and automation readiness.



## Features

- **Dynamic Scraping:** Extracts book titles, categories, and prices using `BeautifulSoup`.

- **Pagination Support:** Automatically detects and follows "Next" buttons to crawl through multiple pages per category.

- **Data Persistence:** Stores all results in a local `SQLite` database (`books.db`).

- **Historical Analysis:** Includes timestamps for each entry to track price changes over time.

- **Cron-Job Ready:** Includes error handling and request throttling (0.5s delay) to ensure stable, long-term execution.



## Installation



1. Clone or download this repository.

2. Ensure you have Python 3.x installed.

3. Install the required dependencies:

   ```bash

   pip install -r requirements.txt

