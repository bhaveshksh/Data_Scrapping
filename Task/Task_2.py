"""
Task 2: Scrape all books data like title, price, rating, availability and image url 
from the website https://books.toscrape.com/ and save it in a csv file.
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/"
catalogue_url = "https://books.toscrape.com/catalogue/page-{}.html"

books_data = []

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

for page in range(1, 51):

    url = catalogue_url.format(page)
    print(f"Scraping Page {page} -> {url}")

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text.strip()
        price = str(price.replace("£", ""))

        rating_class = book.find("p", class_="star-rating")["class"][1]
        rating = rating_map.get(rating_class, 0)

        img_url = book.find("img")["src"]
        img_url = base_url + img_url.replace("../", "")

        books_data.append({
            "Title": title,
            "Rating": rating,
            "Price": price,
            "Image_URL": img_url
        })

df = pd.DataFrame(books_data)
df.to_csv("books_data.csv", index=False)

print("Scraping completed!")
print("Total books scraped:", len(df))