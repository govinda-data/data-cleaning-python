import time
import requests
import pandas as pd
from bs4 import BeautifulSoup

BASE = "https://books.toscrape.com/catalogue/page-{}.html"
RATING = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

rows = []
for page in range(1, 4):  # pehle 3 pages (60 books)
    r = requests.get(BASE.format(page), timeout=15)
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")
    for book in soup.select("article.product_pod"):
        title = book.h3.a["title"]
        price_text = book.select_one("p.price_color").text
        price = float(price_text.replace("\u00a3", "").strip())
        rating = RATING[book.select_one("p.star-rating")["class"][1]]
        stock = book.select_one("p.instock.availability").text.strip()
        rows.append({"Title": title, "Price": price, "Rating": rating, "Stock": stock})
    time.sleep(1)  # website par bojh na pade

df = pd.DataFrame(rows).drop_duplicates()
print(df.head())
print("Total books:", len(df))

summary = df.groupby("Rating")["Price"].agg(["count", "mean"]).reset_index()
summary.columns = ["Rating", "Books", "Average Price"]
summary["Average Price"] = summary["Average Price"].round(2)
print(summary)

with pd.ExcelWriter("books_report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Scraped Data", index=False)
    summary.to_excel(writer, sheet_name="Summary", index=False)
print("books_report.xlsx ban gayi")