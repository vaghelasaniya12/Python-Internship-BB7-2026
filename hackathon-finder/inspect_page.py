import json
from bs4 import BeautifulSoup

with open("page.html", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), "html.parser")

# Inertia stores page data either in a data-page attribute or a JSON script tag
raw = None
tag = soup.find(attrs={"data-page": True})
if tag is not None and tag.name != "script":
    raw = tag["data-page"]
elif tag is not None:
    raw = tag.string
else:
    script = soup.find("script", attrs={"type": "application/json"})
    raw = script.string if script else None

if raw is None:
    print("No embedded JSON found")
    raise SystemExit

data = json.loads(raw)
print("Top-level keys:", list(data.keys()))
print("Props keys:", list(data.get("props", {}).keys()))

def find_lists(node, path="data"):
    """Find lists of dicts, which are likely the events."""
    if isinstance(node, list) and len(node) > 5 and isinstance(node[0], dict):
        print("\nLIST FOUND at", path, "with", len(node), "items")
        print("Keys of first item:", list(node[0].keys()))
        print("First item:", json.dumps(node[0], indent=1)[:1500])
    elif isinstance(node, dict):
        for key, value in node.items():
            find_lists(value, f"{path}.{key}")
    elif isinstance(node, list):
        for i, value in enumerate(node[:3]):
            find_lists(value, f"{path}[{i}]")

find_lists(data)