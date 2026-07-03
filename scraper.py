import requests
from bs4 import BeautifulSoup
import time

base_url = "http://books.toscrape.com/catalogue/page-{}.html"
all_books = []

for page_num in range(1, 51):
    url = base_url.format(page_num)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "lxml")
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        all_books.append({
            "title": book.h3.a["title"],
            "price": book.find("p", class_="price_color").text,
            "rating": book.p["class"][1]
        })

    print(f"Page {page_num} done — {len(all_books)} books so far")
    time.sleep(1)

print(f"Total books scraped: {len(all_books)}")

import pandas as pd

df = pd.DataFrame(all_books)
df["price"] = df["price"].str.replace("[^0-9.]", "", regex=True).astype(float)

rating_map = {"One":1,"Two":2,"Three":3,"Four":4,"Five":5}
df["rating_num"] = df["rating"].map(rating_map)

df.to_csv("books_data.csv", index=False)
print(df.head(10))