from collections import Counter

from flask import Flask, render_template, redirect, url_for, send_file
from search import load_with_status, last_updated
from scraper import run_scrape, SOURCES

app = Flask(__name__)

COUNTRY_NAMES = {
    "US": "United States", "CA": "Canada", "IN": "India",
    "GB": "United Kingdom", "DE": "Germany", "FR": "France",
}


@app.route("/")
def index():
    events, which, path = load_with_status()

    data_note = ""
    if which == "old":
        stamp = last_updated(path)
        data_note = "Live update unavailable. Showing saved data" + (f" from {stamp}." if stamp else ".")

    countries, tags, formats = {}, set(), set()
    source_counts = Counter()

    for e in events:
        e["source"] = e.get("source") or "MLH"
        e["date"] = e.get("date") or ""
        e["location"] = e.get("location") or ""
        e["format"] = e.get("format") or ""
        e["month"] = e["date"][:3]
        e["days"] = e["date"][4:]
        code = e["location"].split(",")[-1].strip() or "Unknown"
        e["country"] = code
        e["tag_list"] = [t for t in (e.get("tags") or "").split(", ") if t]

        countries[code] = COUNTRY_NAMES.get(code, code)
        tags.update(e["tag_list"])
        if e["format"]:
            formats.add(e["format"])
        source_counts[e["source"]] += 1

    order = [name for name, _ in SOURCES]
    sources = [(n, source_counts[n]) for n in order if source_counts[n]]
    sources += [(n, c) for n, c in source_counts.items() if n not in order]

    stats = {
        "total": len(events),
        "sources": len(sources),
        "countries": len([c for c in countries if c not in ("Online", "Unknown")]),
        "online": sum(1 for e in events if e["format"] == "Online"),
    }

    return render_template(
        "index.html",
        events=events,
        sources=sources,
        source_names=[n for n, _ in sources],
        formats=sorted(formats),
        countries=sorted(countries.items(), key=lambda x: x[1]),
        tags=sorted(tags),
        stats=stats,
        data_note=data_note,
    )


@app.route("/refresh")
def refresh():
    try:
        run_scrape()
    except Exception as e:
        print("Refresh failed:", e)
    return redirect(url_for("index"))


@app.route("/download")
def download():
    events, which, path = load_with_status()
    if path:
        return send_file(path, as_attachment=True, download_name="hackathons.csv")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
