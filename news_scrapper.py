import requests
from bs4 import BeautifulSoup
url = "https://www.bbc.com/news"
headers = {
    "User-Agent": "Mozilla/5.0"
}
try:
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    headlines = soup.find_all("h2")
    news_list = []
    for headline in headlines:
        title = headline.get_text(strip=True)
        if title and title not in news_list:
            news_list.append(title)
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for title in news_list:
            file.write(title + "\n")
    print("Headlines scraped successfully!")
    print("Total headlines:", len(news_list))
except requests.exceptions.RequestException as e:
    print("Error fetching website:", e)
