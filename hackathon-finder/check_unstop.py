import requests
from scraper import find_items

r = requests.get(
    "https://unstop.com/api/public/opportunity/search-result",
    params={"opportunity": "hackathons", "page": 1, "per_page": 2, "oppstatus": "open"},
    headers={"User-Agent": "Mozilla/5.0 (HackathonFinder student project)"},
    timeout=15,
)
items = find_items(r.json())
print("Events found:", len(items))

item = items[0]
print("\nAll field names:")
print(list(item.keys()))

print("\nFields that may hold dates, place or mode:")
for key, value in item.items():
    if any(w in key.lower() for w in ("date", "start", "end", "regn", "city", "region", "address", "location", "mode", "deadline")):
        print(key, "=", str(value)[:120])