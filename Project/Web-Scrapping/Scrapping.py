import pandas as pd
import requests

from bs4 import BeautifulSoup

page = requests.get("https://timely-sunshine-e821b3.netlify.app/")

html = page.text

content = BeautifulSoup(html, "html.parser")

products = content.find_all("div", class_ = "a")

print(products)

names = []
prices = []

for product in products:

    name = product.find("div", class_ = "name").text.strip()
    price = product.find("div", class_ = "price").text.strip()
    names.append(name)
    prices.append(price)

df = pd.DataFrame({"Product":names, "MRP":prices})

print(df)
