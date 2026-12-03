import requests

# url = "https://quotes.toscrape.com/"
# response = requests.get(url)             

# print(response.status_code)    # 200 means success  
# print(response.text[:500])     #print first 500 characters of HTML 

# # requests.get(url) - send a GET requests to the website  
# # response.status_code --tells if the request was successful 
# # response.text-- contains the HTML content of the webpage 

from bs4 import BeautifulSoup

# html = """
# <html><body>
# <h1>Welcome</h1>
# <p> This is a test paragraph. </p>
# </body></html>
# """

# soup =BeautifulSoup(html,"html.parser")

# print(soup.h1.text)   # output:Welcoem
# print(soup.p.text)    # output: This is a test paragraph . 


# Scraping  Quotes and Authors  

# import requests
# from bs4 import BeautifulSoup
# # step 1 send Requests
# url = "https://quotes.toscrape.com/"
# response =requests.get(url)

# # step 2 parse HTML
# soup =BeautifulSoup(response.text,"html.parser")

# # step 3 Extract quotes and authors  
# quotes =  soup.find_all("span", class_="text")
# authors = soup.find_all("small",class_="author")

# # step 4 Display result  
# for quote,author in zip(quotes,authors):
#     print(f"{author.text}said :  {quote.text}")


# url = "https://books.toscrape.com/"
# response = requests.get(url)
# soup = BeautifulSoup(response.text,"html.parser")

# books= soup.find_all("article",class_="product_pod")

# for book in books:
#     title = book.h3.a["title"]
#     price = book.find("p", class_="price_color").text
#     print(f"{title}-{price}")

# url=  "https://www.w3schools.com/html/html_tables.asp"
# response= requests.get(url)
# soup = BeautifulSoup(response.text,"html.parser")

# table = soup.find("table", id ="customers")
# rows = table.find_all("tr")

# for row in rows:
#     cells = row.find_all(["th","td"])
#     data = [cell.text.strip() for cell in cells]
#     print(data)


# save Scraped data to csv   

import requests
from bs4 import BeautifulSoup
import csv

url = "https://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text,"html.parser")

quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small",class_="author")

with open("quotes.csv","w",newline="",encoding="utf-8")as file:
    writer = csv.writer(file)
    writer.writerow(["Quote","Author"])
    for quote,author in zip(quotes,authors):
        writer.writerow([quote.text,author.text])

print("Quotes saved to quotes.csv")