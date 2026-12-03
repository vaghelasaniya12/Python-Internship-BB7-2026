import json
from datetime import datetime, timezone

import requests
from bs4 import BeautifulSoup

SOURCE_NAME = "MLH 2027 Season"
URL = "https://www.mlh.com/seasons/2027/events"
HEADERS = {"User-Agent": "HackathonFinder student project"}


def fetch_page(url):
    """Download the page. Returns the HTML text, or None if it fails."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as error:
        print(f"Source error for {url}: {error}")
        return None


def get_page_data(html):
    """Find the JSON data that MLH embeds in the page."""
    soup = BeautifulSoup(html, "html.parser")
    tag = soup.find(attrs={"data-page": True})
    if tag is not None and tag.name != "script":
        raw = tag["data-page"]
    elif tag is not None:
        raw = tag.string
    else:
        script = soup.find("script", attrs={"type": "application/json"})
        raw = script.string if script else None
    if raw is None:
        return None
    return json.loads(raw)


def parse_time(text):
    """Turn '2026-12-04T22:00:00Z' into a datetime. Returns None if unclear."""
    if not text:
        return None
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return None


def get_status(start, end):
    """Status from the event dates. Never guess when a date is missing."""
    now = datetime.now(timezone.utc)
    if end is None or start is None:
        return "needs date review"
    if end < now:
        return "expired"
    if start <= now:
        return "happening now"
    return "upcoming"


def extract_events(data):
    """Pull the fields we need from every event in the page data."""
    props = data.get("props", {})
    raw_events = props.get("upcomingEvents", []) + props.get("pastEvents", [])
    checked_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    events = []
    for item in raw_events:
        start = parse_time(item.get("startsAt"))
        end = parse_time(item.get("endsAt"))
        focus = item.get("customFields", {}).get("hackathon_focus", [])

        events.append({
            "name": item.get("name"),
            "organizer": item.get("organizationName") or "Not listed",
            "start_date": item.get("startsAt"),
            "end_date": item.get("endsAt"),
            "date_range": item.get("dateRange"),
            "registration_deadline": "Not listed",
            "deadline_status": "needs date review",
            "eligibility": "Not listed - check organizer site",
            "location": item.get("location"),
            "format": item.get("formatLabel"),
            "topic": ", ".join(focus),
            "status": get_status(start, end),
            "event_link": item.get("websiteUrl"),
            "mlh_page": f"https://www.mlh.com/events/{item.get('slug')}",
            "source": SOURCE_NAME,
            "last_checked": checked_at,
        })
    return events


def collect_events():
    """Run the full collection. Returns a list of events (empty on failure)."""
    html = fetch_page(URL)
    if html is None:
        return []
    data = get_page_data(html)
    if data is None:
        print("Source error: no event data found in the page")
        return []
    return extract_events(data)