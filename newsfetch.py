import requests
from textblob import TextBlob

API_KEY = "8fe6c4eeb07a4f83bb529793c2b9911d"

url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"
response = requests.get(url)
data = response.json()

articles = data["articles"]

results = []

for article in articles:
    title = article["title"]
    sentiment = TextBlob(title).sentiment.polarity

    results.append({
        "title": title,
        "sentiment": sentiment
    })
for result in results:
    print('title:', result["title"])
    print('sentiment:', result["sentiment"])
