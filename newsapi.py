import requests

url = "https://newsapi.org/v2/top-headlines"
params = {
    "apiKey": "8fe6c4eeb07a4f83bb529793c2b9911d",
    "country": "us"
}

response = requests.get(url, params=params)
data = response.json()