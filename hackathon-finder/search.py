import csv
import os
import sys
from datetime import datetime

NEW_CSV = "hackathons_new.csv"      # result of the latest successful scrape
OLD_CSV = "hackathons_old.csv"      # backup copy of the last good data
LEGACY_CSV = "hackathons.csv"       # file name used by the first version of the project


def read_csv(path):
    """Read a CSV file. Returns an empty list if the file is missing or damaged."""
    try:
        with open(path, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except (OSError, csv.Error, UnicodeDecodeError):
        return []


def load_last_good():
    """The most recent good data we have: backup first, then new, then the first-version file."""
    return read_csv(OLD_CSV) or read_csv(NEW_CSV) or read_csv(LEGACY_CSV)


def load_with_status():
    """
    Returns (events, which, path).
    which is 'new' (latest scrape worked), 'old' (showing the backup) or 'none' (no data at all).
    """
    rows = read_csv(NEW_CSV)
    if rows:
        return rows, "new", NEW_CSV
    for path in (OLD_CSV, LEGACY_CSV):
        rows = read_csv(path)
        if rows:
            return rows, "old", path
    return [], "none", None


def load():
    return load_with_status()[0]


def last_updated(path):
    try:
        return datetime.fromtimestamp(os.path.getmtime(path)).strftime("%d %b %Y, %I:%M %p")
    except (OSError, TypeError):
        return ""


def search(events, keyword):
    k = keyword.lower()
    return [e for e in events if k in " ".join(str(v) for v in e.values()).lower()]


if __name__ == "__main__":
    keyword = sys.argv[1] if len(sys.argv) > 1 else input("Search: ")
    results = search(load(), keyword)
    print(f"{len(results)} result(s)")
    for e in results:
        print(f"- {e.get('name')} | {e.get('date')} | {e.get('location')} | "
              f"{e.get('format')} {e.get('tags')} | {e.get('source', '')}")
        print(f"  {e.get('link')}")
