from playwright.sync_api import sync_playwright

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://books.toscrape.com/") 

        books = page.query_selector_all('a')
        for book in books:   
            print(book)
        browser.close()