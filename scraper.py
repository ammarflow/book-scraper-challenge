import requests
from bs4 import BeautifulSoup
from datetime import datetime
import sqlite3
import time

CATEGORIES_TO_SCRAPE = {
    "Travel": "travel_2",
    "Mystery": "mystery_3",
    "Historical Fiction": "historical-fiction_4",
    "Young Adult": "young-adult_21"
}

connection = sqlite3.connect("books.db")
cursor = connection.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS books
               (
                   id
                   INTEGER
                   PRIMARY
                   KEY
                   AUTOINCREMENT,
                   title
                   TEXT,
                   category
                   TEXT,
                   price
                   REAL,
                   timestamp
                   TEXT
               )
               """)
connection.commit()

for category_name, url_teil in CATEGORIES_TO_SCRAPE.items():

    current_page_url = f"http://books.toscrape.com/catalogue/category/books/{url_teil}/index.html"
    print(f"\n--- Starte Scraping für Kategorie: {category_name} ---")

    while current_page_url:
        print(f"Lade Seite: {current_page_url}")

        try:
            response = requests.get(current_page_url, timeout=10)
            response.encoding = "utf-8"

            if response.status_code != 200:
                print(f"Fehler: Status {response.status_code}")
                break

            soup = BeautifulSoup(response.text, "html.parser")
            all_books = soup.find_all("article", class_="product_pod")
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            for book in all_books:
                title = book.find("img")["alt"]

                price_raw = book.find("p", class_="price_color").text
                price_clean = float("".join(c for c in price_raw if c.isdigit() or c == "."))

                cursor.execute(
                    "INSERT INTO books (title, category, price, timestamp) VALUES (?, ?, ?, ?)",
                    (title, category_name, price_clean, current_time)
                )

            next_button = soup.find("li", class_="next")
            if next_button:
                next_page_rel = next_button.find("a")["href"]

                base_cat_url = current_page_url.rsplit("/", 1)[0]
                current_page_url = f"{base_cat_url}/{next_page_rel}"
            else:
                current_page_url = None

            time.sleep(0.5)

        except Exception as e:
            print(f"Unerwarteter Fehler: {e}")
            break

    connection.commit()
    print(f"Kategorie {category_name} erfolgreich in Datenbank gespeichert.")

connection.close()
print("\nMission erfüllt! Alle Daten wurden in 'books.db' gesichert.")
