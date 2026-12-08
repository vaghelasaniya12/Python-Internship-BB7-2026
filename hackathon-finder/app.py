from flask import Flask, render_template, redirect, url_for, send_file
from search import load
from scraper import fetch_html, parse_events, save_csv

app = Flask(__name__)

COUNTRY_NAMES = {
    "US": "United States", "CA": "Canada", "IN": "India",
    "GB": "United Kingdom", "DE": "Germany", "FR": "France",
}


@app.route("/")
def index():
    events = load()
    countries, tags = {}, set()

    for e in events:
        code = e["location"].split(",")[-1].strip()
        e["country"] = code
        e["tag_list"] = [t for t in e["tags"].split(", ") if t]
        e["month"] = e["date"][:3]
        e["days"] = e["date"][4:]
        countries[code] = COUNTRY_NAMES.get(code, code)
        tags.update(e["tag_list"])

    return render_template(
        "index.html",
        events=events,
        countries=sorted(countries.items(), key=lambda x: x[1]),
        tags=sorted(tags),
    )


@app.route("/refresh")
def refresh():
    html = fetch_html()
    if html:
        events = parse_events(html)
        if events:
            save_csv(events)
    return redirect(url_for("index"))


@app.route("/download")
def download():
    return send_file("hackathons.csv", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)