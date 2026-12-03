import argparse

import pandas as pd


def load_events(path="events.csv"):
    """Read the saved events. Returns None if the file is missing."""
    try:
        return pd.read_csv(path).fillna("")
    except FileNotFoundError:
        print("events.csv not found. Run 'python main.py' first.")
        return None


def contains(column, text):
    """True for rows where the column contains the text (ignores upper/lower case)."""
    return column.astype(str).str.contains(text, case=False, regex=False)


def filter_events(df, keyword=None, fmt=None, location=None,
                  topic=None, status=None, show_all=False):
    """Apply every filter the user asked for."""
    if keyword:
        df = df[contains(df["name"], keyword)
                | contains(df["topic"], keyword)
                | contains(df["location"], keyword)
                | contains(df["organizer"], keyword)]
    if fmt:
        df = df[contains(df["format"], fmt)]
    if location:
        df = df[contains(df["location"], location)]
    if topic:
        df = df[contains(df["topic"], topic)]
    if status:
        df = df[df["status"].str.lower() == status.lower()]
    elif not show_all:
        # By default, keep expired events separate from upcoming ones
        df = df[df["status"] != "expired"]
    return df.sort_values("start_date")


def show_events(df):
    """Print the events in a readable way."""
    if df.empty:
        print("No events match your search.")
        return
    for _, row in df.iterrows():
        print("-" * 60)
        print(f"{row['name']}  [{row['status']}]")
        print(f"  Dates:    {row['date_range']}")
        print(f"  Where:    {row['location']} ({row['format']})")
        print(f"  Topic:    {row['topic']}")
        print(f"  Deadline: {row['registration_deadline']} ({row['deadline_status']})")
        print(f"  Link:     {row['event_link']}")
        print(f"  Checked:  {row['last_checked']}")
    print("-" * 60)
    print(f"{len(df)} event(s) found.")
    print("Always confirm eligibility and deadlines on the organizer's site.")


def main():
    parser = argparse.ArgumentParser(description="Search saved hackathons")
    parser.add_argument("--keyword", help="word in name, topic, location or organizer")
    parser.add_argument("--format", help="e.g. 'in person' or 'digital'")
    parser.add_argument("--location", help="city, state or country")
    parser.add_argument("--topic", help="e.g. software or hardware")
    parser.add_argument("--status", help="upcoming, happening now or expired")
    parser.add_argument("--all", action="store_true", help="include expired events")
    args = parser.parse_args()

    df = load_events()
    if df is None:
        return
    results = filter_events(df, args.keyword, args.format, args.location,
                            args.topic, args.status, args.all)
    show_events(results)


if __name__ == "__main__":
    main()