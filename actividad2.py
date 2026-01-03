import requests
import matplotlib.pyplot as plt

url = "https://dummyjson.com/products"

response = requests.get(url)
data = response.json()

products = data["products"]      # lista de productos
titles = [p["title"] for p in products]
prices = [p["price"] for p in products]

plt.figure(figsize=(10, 6))
plt.bar(titles, prices)
plt.xticks(rotation=90)          # girar etiquetas para que se lean
plt.xlabel("Producto")
plt.ylabel("Precio")
plt.title("Precio de productos DummyJSON")
plt.tight_layout()
plt.show()
