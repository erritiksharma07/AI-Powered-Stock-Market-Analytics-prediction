import requests

API_KEY = "96bef77121384bedbbb23c6cbc7a5c50"

def get_stock_news(stock):

    url = (
        f"https://newsapi.org/v2/everything?"
        f"q={stock}"
        f"&language=en"
        f"&pageSize=10"
        f"&sortBy=publishedAt"
        f"&apiKey={API_KEY}"
    )

    response = requests.get(url)

    if response.status_code != 200:
        return []

    data = response.json()

    if data.get("status") != "ok":
        return []

    news_list = []

    for article in data.get("articles", []):

        news_list.append({

            "title": article.get("title", "No Title"),

            "publisher": article.get("source", {}).get("name", "Unknown"),

            "date": article.get("publishedAt", "Unknown"),

            "link": article.get("url", "#")

        })

    return news_list