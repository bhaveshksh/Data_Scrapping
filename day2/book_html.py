import requests as rq
from bs4 import BeautifulSoup
url = "https://books.toscrape.com/"
response = rq.get(url)

print(response.text)

if response.status_code == 200:
    bsoup = BeautifulSoup(response.text, 'html.parser')

    #print(bsoup.prettify())
'''
    heading = bsoup.find('div',class_='col-sm-8 h1').find('a').text
    sub_heading = bsoup.find('div',class_='col-sm-8 h1').find('small').text
    print(heading)
    print(sub_heading)
    '''
'''
    heading = bsoup.select('div.col-sm-8.h1 > a')
    sub_heading = bsoup.select('div.col-sm-8.h1 > small')
    print(heading[0])
    print(sub_heading[0])'''

'''
    heading = bsoup.select_one('div.col-sm-8.h1 > a').text
    sub_heading = bsoup.select_one('div.col-sm-8.h1 > small').text
    print(heading)
    print(sub_heading)
    '''

all_books = bsoup.select('ul.nav.nav-list > li > ul > li > a')
for book in all_books:
    print(book.text.strip())