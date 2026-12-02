
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://www.python.org/"

# Send GET request
response = requests.get(url, timeout=15)

print("Status Code:", response.status_code)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    # Extract main title
    title = soup.find("title")

    if title:
        print("Main Title:", title.get_text(strip=True))
    else:
        print("Title not found!")

    # Extract first link
    link = soup.find("a", href=True)

    if link:
        link_url = urljoin(url, link["href"])
        print("Destination URL:", link_url)
    else:
        print("Link not found!")

else:
    print("Request failed:", response.status_code)
