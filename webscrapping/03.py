import requests, bs4

url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"

res = requests.get(url)
res.raise_for_status()

soup = bs4.BeautifulSoup(res.text, "html.parser")

price = soup.select_one(".price_color").text
print("Price:", price)