# Hackathon Finder

A Python project that scrapes upcoming hackathons from the Major League Hacking (MLH) 2027 season page, saves them to a CSV file, and shows them in a searchable web dashboard.

## Features
- Scrapes name, dates, location, format, tags, and link for each event
- Saves results to `hackathons.csv`
- Terminal search by any keyword
- Web dashboard with live search, country dropdown, and tag filters (Hardware, Diversity, High school)
- "Refresh data" button that re-scrapes from inside the website
- "Download CSV" button

## Tech stack
Python 3, requests, BeautifulSoup, Flask, HTML, CSS, JavaScript

## How to run it (step by step)

### 1. Open the project folder in a terminal
```bash
cd path\to\hackathon-finder
```

### 2. Create a virtual environment (first time only)
```bash
python -m venv .venv
```

### 3. Activate the virtual environment
```powershell
.venv\Scripts\Activate.ps1
```
When it works, `(.venv)` appears at the start of the terminal line.

If PowerShell says scripts are disabled, run this first (it only affects the current window), then activate again:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Using Command Prompt (cmd) instead of PowerShell? Use:
```bash
.venv\Scripts\activate.bat
```
```
When it works, `(venv)` appears at the start of the terminal line.

If the command above fails, try one of these:
```bash
# Command Prompt (cmd)
venv\Scripts\activate.bat

# PowerShell, if scripts are blocked (allows scripts for this window only)
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
venv\Scripts\Activate.ps1

# No activation needed: use the venv's Python directly
venv\Scripts\python.exe app.py
```

### 4. Install the libraries (first time only)
```bash
pip install -r requirements.txt
```

### 5. Get the hackathon data
```bash
python scraper.py
```
This creates (or refreshes) `hackathons.csv`. You should see "Found 24 events" (the number changes as MLH adds events).

### 6. Start the website
```bash
python app.py
```

### 7. Open it in your browser
Go to **http://127.0.0.1:5000**

To stop the website, press **Ctrl+C** in the terminal.

### Optional: search from the terminal
```bash
python search.py ontario
```

## How the website works

```
scraper.py  →  hackathons.csv  →  search.py  →  app.py  →  browser
 (collects)      (stores)         (loads)       (serves)    (displays)
```

1. **`scraper.py`** downloads the MLH events page with `requests`, reads the HTML with BeautifulSoup, and pulls out each event's name, dates, location, format, tags, and link. It saves them to `hackathons.csv`.
2. **`search.py`** has `load()`, which reads the CSV into a list of events, and `search()`, which filters events by keyword.
3. **`app.py`** is the Flask server. When you open the main page, it loads the CSV, prepares the data (country codes, tags, month and days), and sends it to `templates/index.html`.
4. **`templates/index.html`** builds one card per event.
5. **`static/style.css`** styles the page.
6. **`static/script.js`** runs in the browser. As you type in the search box, pick a country, or click a tag, it hides the cards that don't match, without reloading the page.
7. **Refresh data** (`/refresh`) runs the scraper again from the website, rewrites `hackathons.csv`, and reloads the page. If the scrape finds nothing, the old data is kept.
8. **Download CSV** (`/download`) sends `hackathons.csv` to your computer.

The website does not scrape on its own. The data updates only when you run `python scraper.py` or click **Refresh data**.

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
- Reads only a publicly available page, with a normal request and a timeout.
- If MLH changes its page layout, the parsing in `scraper.py` may need updating.
- The site runs on your own computer. It is not hosted online.

## Future ideas
- Filter by month
- Sort by date
- Reminders for upcoming events
- More sources besides MLH
