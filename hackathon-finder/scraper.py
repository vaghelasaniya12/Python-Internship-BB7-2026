import csv
import os
import re
import shutil
import time
from datetime import datetime
from urllib.parse import urlsplit, urlunsplit

import requests
from bs4 import BeautifulSoup

from search import NEW_CSV, OLD_CSV, load_last_good

FIELDS = ["name", "date", "location", "format", "tags", "link", "source"]
HEADERS = {"User-Agent": "Mozilla/5.0 (HackathonFinder student project)"}
TIMEOUT = 15
MAX_PER_SOURCE = 50
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN",
          "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


# ---------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------
def fetch(method, url, **kwargs):
    """Download a URL with a timeout and up to 3 tries. Raises an error if it fails."""
    last_error = None
    for attempt in range(3):
        try:
            r = requests.request(method, url, headers=HEADERS, timeout=TIMEOUT, **kwargs)
            r.raise_for_status()
            return r
        except requests.RequestException as e:
            last_error = e
            status = getattr(e.response, "status_code", None)
            if status and 400 <= status < 500 and status != 429:
                break  # retrying will not help (blocked or not found)
            time.sleep(2 * (attempt + 1))
    raise last_error


def clean(value):
    return re.sub(r"\s+", " ", str(value or "")).strip()


def clean_link(href):
    """Remove the ?utm_... tracking part so links are short and clean."""
    parts = urlsplit(clean(href))
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))


def make_event(name, date="", location="", fmt="", tags="", link=""):
    name, link = clean(name), clean(link)
    if not name or not link:
        return None
    return {
        "name": name,
        "date": clean(date),
        "location": clean(location),
        "format": clean(fmt),
        "tags": clean(tags),
        "link": link,
        "source": "",
    }


def parse_iso(value):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(value or ""))
    if not m:
        return None
    try:
        return datetime(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        return None


def date_range(start, end):
    """Turn two ISO dates into the same style MLH uses: 'JAN 08 - 10' or 'JAN 30 - FEB 01'."""
    s, e = parse_iso(start), parse_iso(end)
    if not s:
        return ""
    first = f"{MONTHS[s.month - 1]} {s.day:02d}"
    if not e or e.date() == s.date():
        return first
    if e.month == s.month:
        return f"{first} - {e.day:02d}"
    return f"{first} - {MONTHS[e.month - 1]} {e.day:02d}"


def short_text_date(text):
    """'Nov 05 - Dec 09, 2025' -> 'NOV 05 - DEC 09'"""
    text = re.sub(r",?\s*\d{4}", "", clean(text))
    return text.upper()


def tag_names(value, limit=2):
    names = []
    if isinstance(value, list):
        for v in value:
            n = v.get("name") if isinstance(v, dict) else v
            if n:
                names.append(clean(n))
    return ", ".join(names[:limit])


def find_items(data, depth=0):
    """Find the list of event dictionaries inside a JSON reply, wherever it is nested."""
    if isinstance(data, list):
        return [x.get("_source", x) for x in data if isinstance(x, dict)]
    if isinstance(data, dict) and depth < 4:
        for key in ("hits", "hackathons", "data", "results", "result",
                    "items", "response", "opportunities"):
            if key in data:
                found = find_items(data[key], depth + 1)
                if found:
                    return found
    return []


def format_from_location(location):
    location = clean(location).lower()
    if not location:
        return ""
    return "Online" if "online" in location or "virtual" in location else "In-Person"


# ---------------------------------------------------------------
# Source 1: MLH (HTML page)
# ---------------------------------------------------------------
MLH_URL = "https://www.mlh.com/seasons/2027/events"
DATE_RE = re.compile(r"^[A-Z]{3} \d{1,2}(\s*-\s*([A-Z]{3} )?\d{1,2})?$")


def scrape_mlh():
    soup = BeautifulSoup(fetch("GET", MLH_URL).text, "html.parser")
    events = []
    for a in soup.find_all("a", href=True):
        items = list(a.stripped_strings)
        date_index = next((i for i, t in enumerate(items) if DATE_RE.match(t)), None)
        if date_index is None or date_index == 0:
            continue
        extras = items[date_index + 2:]
        ev = make_event(
            name=items[date_index - 1],
            date=items[date_index],
            location=items[date_index + 1] if len(items) > date_index + 1 else "",
            fmt=extras[0] if extras else "",
            tags=", ".join(extras[1:]),
            link=clean_link(a["href"]),
        )
        if ev:
            events.append(ev)
    return events


# ---------------------------------------------------------------
# Source 2: Devpost (public JSON listing)
# ---------------------------------------------------------------
def scrape_devpost():
    r = fetch("GET", "https://devpost.com/api/hackathons",
              params={"status[]": ["upcoming", "open"], "per_page": MAX_PER_SOURCE, "page": 1})
    events = []
    for h in find_items(r.json()):
        loc = h.get("displayed_location")
        if isinstance(loc, dict):
            loc = loc.get("location")
        ev = make_event(
            name=h.get("title"),
            date=short_text_date(h.get("submission_period_dates")),
            location=loc,
            fmt=format_from_location(loc),
            tags=tag_names(h.get("themes")),
            link=clean_link(h.get("url")),
        )
        if ev:
            events.append(ev)
    return events


# ---------------------------------------------------------------
# Source 3: Devfolio (JSON search)
# ---------------------------------------------------------------
def scrape_devfolio():
    r = fetch("POST", "https://api.devfolio.co/api/search/hackathons",
              json={"type": "application_open", "from": 0, "size": MAX_PER_SOURCE})
    events = []
    for h in find_items(r.json()):
        slug = h.get("slug")
        link = h.get("url") or (f"https://{slug}.devfolio.co/" if slug else "")
        loc = h.get("location") or h.get("city") or ""
        if h.get("is_online"):
            loc = loc or "Online"
        ev = make_event(
            name=h.get("name"),
            date=date_range(h.get("starts_at") or h.get("start_date"),
                            h.get("ends_at") or h.get("end_date")),
            location=loc,
            fmt="Online" if h.get("is_online") else format_from_location(loc),
            tags=tag_names(h.get("themes") or h.get("tags")),
            link=clean_link(link),
        )
        if ev:
            events.append(ev)
    return events


# ---------------------------------------------------------------
# Source 4: Unstop (public JSON search)
# ---------------------------------------------------------------
def scrape_unstop():
    r = fetch("GET", "https://unstop.com/api/public/opportunity/search-result",
              params={"opportunity": "hackathons", "page": 1,
                      "per_page": MAX_PER_SOURCE, "oppstatus": "open"})
    events = []
    for h in find_items(r.json()):
        link = clean(h.get("public_url") or h.get("seo_url"))
        if link and not link.startswith("http"):
            link = "https://unstop.com/" + link.lstrip("/")
        region = clean(h.get("region")).lower()
        loc = "Online" if region == "online" else clean(h.get("city"))
        ev = make_event(
            name=h.get("title"),
            date=date_range(h.get("start_date"), h.get("end_date")),
            location=loc,
            fmt="Online" if region == "online" else ("In-Person" if region else ""),
            tags="",
            link=clean_link(link),
        )
        if ev:
            events.append(ev)
    return events


# ---------------------------------------------------------------
# Source 5: HackerEarth (public JSON feed, hackathons only)
# ---------------------------------------------------------------
def scrape_hackerearth():
    r = fetch("GET", "https://www.hackerearth.com/chrome-extension/events/")
    events = []
    for h in find_items(r.json()):
        if "hackathon" not in clean(h.get("challenge_type")).lower():
            continue
        ev = make_event(
            name=h.get("title"),
            date=date_range(h.get("start_utc_tz"), h.get("end_utc_tz")),
            location="Online",
            fmt="Online",
            tags="",
            link=clean_link(h.get("url")),
        )
        if ev:
            events.append(ev)
    return events


SOURCES = [
    ("MLH", scrape_mlh),
    ("Devpost", scrape_devpost),
    ("Devfolio", scrape_devfolio),
    ("Unstop", scrape_unstop),
    ("HackerEarth", scrape_hackerearth),
]


# ---------------------------------------------------------------
# Combine, protect old data, save
# ---------------------------------------------------------------
def load_old_rows():
    rows = load_last_good()
    for r in rows:
        r["source"] = r.get("source") or "MLH"  # the first version of the CSV had MLH only
    return rows


def dedupe(events):
    """The same hackathon can appear on two sites; keep the first one found."""
    seen, result = set(), []
    for e in events:
        key = re.sub(r"[^a-z0-9]", "", e.get("name", "").lower())
        if key and key not in seen:
            seen.add(key)
            result.append(e)
    return result


def save_csv(events, path=NEW_CSV):
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        for e in events:
            writer.writerow({k: e.get(k, "") for k in FIELDS})
    os.replace(tmp, path)  # the old file is replaced only when the new one is complete


def scrape_all():
    old_rows = load_old_rows()
    all_events, report = [], []

    for i, (name, func) in enumerate(SOURCES):
        if i:
            time.sleep(1)  # short pause between sites
        try:
            events = func()[:MAX_PER_SOURCE]
            if not events:
                raise ValueError("no events found (the layout may have changed)")
            for e in events:
                e["source"] = name
            all_events.extend(events)
            report.append((name, "OK", f"{len(events)} events"))
        except Exception as e:
            kept = [r for r in old_rows if r.get("source") == name]
            all_events.extend(kept)
            report.append((name, "FAILED", f"{e} | kept {len(kept)} older events"))

    return dedupe(all_events), report


def run_scrape():
    """
    hackathons_new.csv = result of the latest successful scrape
    hackathons_old.csv = backup copy of the last good data

    Scrape worked   -> save new data to the new file AND refresh the backup.
    Scrape failed   -> remove the new file, so the website shows the old backup.
    """
    events, report = scrape_all()
    live_ok = any(status == "OK" for _, status, _ in report)

    if live_ok and events:
        save_csv(events, NEW_CSV)
        shutil.copyfile(NEW_CSV, OLD_CSV)
    else:
        if os.path.exists(NEW_CSV):
            os.remove(NEW_CSV)

    return events, report, live_ok


if __name__ == "__main__":
    events, report, live_ok = run_scrape()
    print("\nSource report")
    print("-" * 70)
    for name, status, detail in report:
        print(f"{name:<13}{status:<8}{detail}")
    print("-" * 70)
    if live_ok:
        print(f"Live data collected: {len(events)} events saved to {NEW_CSV}")
        print(f"Backup updated:      {OLD_CSV}")
    else:
        print("No live data could be collected.")
        print(f"The website will show the saved backup: {OLD_CSV}")
