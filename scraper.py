
import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime

# Website URL
url = "https://news.ycombinator.com/"

# Send HTTP request
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    # Check HTTP response
    response.raise_for_status()

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract headlines
    headlines = soup.select(".titleline > a")

    data = []

    for index, headline in enumerate(headlines, start=1):

        title = headline.get_text(strip=True)
        link = headline.get("href")

        data.append({
            "id": index,
            "headline": title,
            "link": link
        })

    # Save data as JSON
    with open("headlines.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    # Save data as TXT
    with open("headlines.txt", "w", encoding="utf-8") as file:

        file.write("LATEST TECHNOLOGY HEADLINES\n")
        file.write("=" * 40 + "\n")
        file.write(
            "Collected on: " +
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            + "\n\n"
        )

        for item in data:
            file.write(f"{item['id']}. {item['headline']}\n")
            file.write(f"   Link: {item['link']}\n\n")

    print("Headlines scraped successfully!")
    print("Total headlines:", len(data))
    print("Saved to headlines.json and headlines.txt")

except requests.exceptions.RequestException as error:
    print("Website connection error:", error)

except Exception as error:
    print("An error occurred:", error)
