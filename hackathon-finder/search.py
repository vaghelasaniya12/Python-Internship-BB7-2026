import csv
import sys


def load(path="hackathons.csv"):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def search(events, keyword):
    k = keyword.lower()
    return [e for e in events if k in " ".join(e.values()).lower()]


if __name__ == "__main__":
    keyword = sys.argv[1] if len(sys.argv) > 1 else input("Search: ")
    results = search(load(), keyword)
    print(f"{len(results)} result(s)")
    for e in results:
        print(f"- {e['name']} | {e['date']} | {e['location']} | {e['format']} {e['tags']}")
        print(f"  {e['link']}")