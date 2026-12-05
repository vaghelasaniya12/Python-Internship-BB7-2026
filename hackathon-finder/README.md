# Hackathon Finder

A Python project that scrapes upcoming hackathons from the Major League Hacking (MLH) 2027 season page, saves them to a CSV file, and shows them in a searchable web dashboard.

## Features
- Scrapes name, dates, location, format, tags, and link for each event
- Saves results to `hackathons.csv`
- Terminal search by any keyword
- Flask dashboard with live search, country dropdown, and tag filters (Hardware, Diversity, High school)

## Tech stack
Python 3, requests, BeautifulSoup, Flask, HTML, CSS, JavaScript

## Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Usage
```bash
python scraper.py          # scrape events into hackathons.csv
python search.py ontario   # search from the terminal
python app.py              # open http://127.0.0.1:5000
```

## Project structure
```
hackathon-finder/
├── scraper.py
├── search.py
├── app.py
├── hackathons.csv
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Notes
- Reads only a publicly available page, with a normal request and timeout.
- If MLH changes its page layout, the parsing in `scraper.py` may need updating.

## Future ideas
- Filter by month
- Reminders for upcoming events
- More sources besides MLH