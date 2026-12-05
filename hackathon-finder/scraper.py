import csv
import re
import requests
from urllib.parse import urlsplit, urlunsplit
from bs4 import BeautifulSoup

URL = "https://www.mlh.com/seasons/2027/events"
HEADERS = {"User-Agent": "Mozilla/5.0 (HackathonFinder student project)"}
CSV_FILE = "hackathons.csv"
FIELDS = ["name", "date", "location", "format", "tags", "link"]

# Matches "DEC 04 - 06", "JAN 08 - 10", "JAN 30 - FEB 01", or a single day like "MAR 05"
DATE_RE = re.compile(r"^[A-Z]{3} \d{1,2}(\s*-\s*([A-Z]{3} )?\d{1,2})?$")


def fetch_html(url=URL):
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        r.raise_for_status()
        return r.text
    except requests.RequestException as e:
        print("Network error:", e)
        return None


def clean_link(href):
    """Remove the ?utm_... tracking part so links are short and clean."""
    parts = urlsplit(href)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))


def parse_events(html):
    soup = BeautifulSoup(html, "html.parser")
    events = []

    for a in soup.find_all("a", href=True):
        items = list(a.stripped_strings)

        # find the date item inside this link; links without one are not events
        date_index = next((i for i, t in enumerate(items) if DATE_RE.match(t)), None)
        if date_index is None or date_index == 0:
            continue

        name = items[date_index - 1]
        date = items[date_index]
        location = items[date_index + 1] if len(items) > date_index + 1 else ""
        extras = items[date_index + 2:]
        fmt = extras[0] if extras else ""
        tags = ", ".join(extras[1:])

        events.append({
            "name": name,
            "date": date,
            "location": location,
            "format": fmt,
            "tags": tags,
            "link": clean_link(a["href"]),
        })
    return events


def save_csv(events, path=CSV_FILE):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(events)


if __name__ == "__main__":
    html = fetch_html()
    if html:
        events = parse_events(html)
        print(f"Found {len(events)} events")
        for e in events[:5]:
            print(e)
        save_csv(events)
        print(f"Saved to {CSV_FILE}")