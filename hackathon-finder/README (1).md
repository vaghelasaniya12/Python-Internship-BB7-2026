# Hackathon Finder

A Python web-scraping project that collects upcoming hackathons from Major League Hacking (MLH) and lets you search and filter them from the command line.

**Student:** Saniyabanu Imranmahammad Vaghela
**SPU ID:** 2024008400
**Project type:** Web scraping

## Purpose

Hackathon details are spread across many websites. This project gathers them from one public source, keeps the original source link, and clearly marks anything that is uncertain.

## Supported Source

| Source | Page |
|---|---|
| MLH 2027 Season | https://www.mlh.com/seasons/2027/events |

The scraper reads the event data that MLH embeds in the page. It fetches the page once per run, uses a descriptive User-Agent, and only requests pages allowed by the site's `robots.txt`.

## Features

- Collects event name, organizer, start and end dates, location, format (in person or online), topic, and the organizer's website link
- Marks each event as **upcoming**, **happening now**, **expired**, or **needs date review**
- Search and filter by keyword, format, location, topic, and status
- Saves every result with a **last-checked** time
- Reports source errors and keeps the old results if a fetch fails
- Includes a checking script that tests the saved data

## What This Project Does Not Include

- **Registration deadlines:** MLH does not publish them. Every event shows "Not listed" and is marked **needs date review** instead of being guessed.
- **Eligibility details:** also not published. Every event shows "Not listed - check organizer site".
- **Dashboard:** this version is command-line only.

## Technologies Used

| Library | Purpose |
|---|---|
| Python 3 | Main programming language |
| `requests` | Fetches the public page (with timeout) |
| `beautifulsoup4` | Finds the embedded event data in the HTML |
| `pandas` | Cleans data, removes duplicates, saves and filters CSV |
| `datetime` | Reads dates and sets event status |

## Project Structure

```
hackathon-finder/
├── main.py            # Collects events and saves events.csv
├── scraper.py         # Fetches the page and extracts event details
├── search.py          # Search and filter saved events
├── test_checks.py     # Checks the saved data
├── events.csv         # Saved results
├── requirements.txt   # Libraries needed
└── README.md
```

## Installation

```bash
git clone https://github.com/vaghelasaniya12/Python-Internship-BB7-2026.git
cd Python-Internship-BB7-2026/hackathon-finder
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On Mac/Linux, activate with `source venv/bin/activate`.

## Usage

Collect events and save them:

```bash
python main.py
```

Search and filter saved events:

```bash
python search.py
python search.py --format "in person"
python search.py --location kansas
python search.py --keyword hack --status upcoming
python search.py --all
```

Check the saved data:

```bash
python test_checks.py
```

## Filters

| Option | Meaning |
|---|---|
| `--keyword` | Word in name, topic, location, or organizer |
| `--format` | `in person` or `digital` |
| `--location` | City, state, or country |
| `--topic` | For example `software` or `hardware` |
| `--status` | `upcoming`, `happening now`, or `expired` |
| `--all` | Include expired events |

By default, expired events are hidden so they stay separate from upcoming ones.

## How It Works

1. Fetch the MLH season page with `requests`
2. Find the event data embedded in the page
3. Extract the fields for every event
4. Read the start and end dates with `datetime`
5. Set the status (upcoming, happening now, expired, or needs date review)
6. Remove duplicates and save to `events.csv`
7. Search and filter the saved file with `search.py`

## Date and Time Zone Handling

- MLH dates are in UTC and are kept in the saved file as given.
- If a date is missing or unclear, the event is marked **needs date review**.
- No event is shown as open for registration, because registration deadlines are not available.

## Refresh Behavior

Run `python main.py` again to refresh the events. If the page cannot be fetched or read, the error is printed and the existing `events.csv` is kept, not deleted.

## Reporting Stale Listings

Open the event's website link, check the current details, and run `python main.py` again. If the listing is still wrong, open an Issue on GitHub with the event name and what is incorrect.

## Use Cases

- A student finds upcoming student hackathons
- A team filters hackathons by online or in-person format
- An advisor shares source-linked event information

## Completion Checks

`python test_checks.py` verifies that:

- Every event has a source link and a last-checked time
- Unclear deadlines are marked for review instead of guessed
- Statuses use known labels only
- Expired events are separate from upcoming ones
- There are no duplicate events

A failed fetch does not delete previously collected events.

## Disclaimer

Eligibility and registration deadlines are not provided by this data source. Always confirm eligibility, rules, and deadlines on the organizer's official website before registering. Follow the source website's terms of use and request limits.

## Author

Saniyabanu Imranmahammad Vaghela (SPU ID: 2024008400)
