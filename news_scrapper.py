
import requests
from bs4 import BeautifulSoup

# News website URL
url = "https://www.bbc.com/news"

# Send request to the website
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(url, headers=headers, timeout=15)

    # Check whether the request was successful
    response.raise_for_status()

    # Read the HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract all h2 headlines
    headlines = soup.find_all("h2")

    # Remove empty and duplicate headlines
    news_list = []
    for headline in headlines:
        title = headline.get_text(strip=True)

        if title and title not in news_list:
            news_list.append(title)

    # Save headlines into a text file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for title in news_list:
            file.write(title + "\n")

    print("Headlines scraped successfully!")
    print("Total headlines:", len(news_list))

except requests.exceptions.RequestException as e:
    print("Error fetching website:", e)
