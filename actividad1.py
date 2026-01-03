import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

for post in response.json():
    print(post["title"])