import os

import pandas as pd

from scraper import collect_events

events = collect_events()

if not events:
    print("No events collected. Keeping the old events.csv (if any).")
else:
    df = pd.DataFrame(events)
    df = df.drop_duplicates(subset="mlh_page")
    df.to_csv("events.csv", index=False)
    print(f"Saved {len(df)} events to events.csv")
    print(df["status"].value_counts())
    print(df[["name", "date_range", "location", "format", "status"]].head(10))