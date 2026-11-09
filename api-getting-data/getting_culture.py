import json
import time

import apikey
import requests
from rich.console import Console

console = Console()

HEADERS = {"User-Agent": "is310-course/1.0 (https://tergelm2.github.io; tergelm2@illinois.edu)"}

WIKI_URL = "https://en.wikipedia.org/w/api.php"
OMDB_URL = "https://www.omdbapi.com/"
OMDB_KEY = apikey.load("OMDB_API_KEY")
OUTPUT_FILE = "omdb_wikipedia_results.json"

TITLES = [
    ("Parasite", "2019"),
    ("Dune", "2021"),
    ("Dune", "1984"),
    ("Crash", "2004"),
    ("Roma", "2018"),
    ("Seven Samurai", "1954"),
    ("Pather Panchali", "1955"),
    ("Atlantics", "2019"),
    ("Qzxv Nonexistent Film", "1999"),
]


def get_json(url, params):
    try:
        response = requests.get(url, params=params, headers=HEADERS, timeout=15)
    except requests.RequestException as e:
        console.print(f"[red]Request failed: {type(e).__name__}[/red]")
        return None
    if response.status_code != 200:
        console.print(f"[red]HTTP {response.status_code}[/red]")
        return None
    return response.json()


def get_omdb(title, year):
    data = get_json(OMDB_URL, {"apikey": OMDB_KEY, "t": title, "y": year})
    if data is None or data.get("Response") == "False":
        return None
    return data


def get_wiki_page(title, year):
    data = get_json(WIKI_URL, {
        "action": "query",
        "generator": "search",
        "gsrsearch": f"{title} {year} film",
        "gsrlimit": 1,
        "prop": "pageprops|langlinks",
        "ppprop": "disambiguation",
        "lllimit": "max",
        "format": "json",
    })
    if data is None or "query" not in data:
        return None
    return next(iter(data["query"]["pages"].values()))


def look_up(title, year):
    row = {"input_title": title, "input_year": year, "omdb_title": None,
           "director": None, "country": None, "wiki_title": None,
           "language_link_count": None, "match_status": None}
    try:
        omdb = get_omdb(title, year)
        if omdb is None:
            row["match_status"] = "omdb_not_found"
            return row
        row["omdb_title"] = omdb.get("Title")
        row["director"] = omdb.get("Director")
        row["country"] = omdb.get("Country")

        time.sleep(1)
        page = get_wiki_page(title, year)
        if page is None:
            row["match_status"] = "wiki_not_found"
        else:
            row["wiki_title"] = page["title"]
            row["language_link_count"] = len(page.get("langlinks", []))
            if "disambiguation" in page.get("pageprops", {}):
                row["match_status"] = "disambiguation"
            else:
                row["match_status"] = "matched"
    except Exception as e:  # one bad title should not crash the script
        console.print(f"[red]Error on {title}: {e}[/red]")
        row["match_status"] = "error"
    return row


def main():
    console.print("[yellow]Wikipedia response for the first title:")
    console.print(get_wiki_page(*TITLES[0]))
    time.sleep(1)
    console.print("[yellow]OMDb response for the first title:")
    console.print(get_omdb(*TITLES[0]))

    results = []
    for title, year in TITLES:
        time.sleep(1)
        row = look_up(title, year)
        console.print(row)
        results.append(row)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    console.print(f"Saved {len(results)} rows to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()