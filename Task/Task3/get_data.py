import pandas as pd

def getBookData(books):

    book_list = []

    for book in books:
        img_url = book.query_selector('div.image_container > a > img').get_attribute('src')
        rating = book.query_selector('p.star-rating').get_attribute('class').split(" ")[1]
        title = book.query_selector('h3 > a').get_attribute('title')
        price = book.query_selector('div.product_price > p').text_content()
        book_data = {
            'title':title,
            'img_url':img_url,
            'rating':rating,
            'price':price
        }
        print('---'*20)
        print(book_data)
        book_list.append(book_data)
        print('---'*20)

    book_df = pd.DataFrame(book_list)
    book_df.to_csv('book_data.csv', index=False,mode = 'a',header=False)