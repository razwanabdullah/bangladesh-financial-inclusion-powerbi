"""Download the Global Findex indicators used in this report from the
World Bank Indicators API (source 28) and write data/findex_long.csv.

Usage:  python scripts/fetch_findex.py data/findex_long.csv
Needs only the Python standard library and an internet connection.
"""
import csv, json, re, sys, urllib.request

API = "https://api.worldbank.org/v2/country/{geo}/indicator/{ids}?format=json&source=28&date=2011:2024&per_page=1000&page={page}"
GEOS = ["BGD", "IND", "PAK", "NPL", "LKA", "SAS", "WLD", "LMC"]
NAME2CODE = {"Bangladesh": "BGD", "India": "IND", "Pakistan": "PAK", "Nepal": "NPL",
             "Sri Lanka": "LKA", "South Asia": "SAS", "World": "WLD",
             "Lower middle income": "LMC"}
INDICATORS = [
    "account.t.d", "fiaccount.t.d", "mobileaccount.t.d", "fin2.t.d", "inactive.t.d", "con1", "internet",
    "g20.any", "g20.made", "g20.received", "merchant.pay", "fin26a", "fin9b", "fing2p", "fing2p.mob",
    "save.any.t.d", "fin17a", "fin17b", "borrow.any.t.d", "fin20", "fin21",
    "fin11a", "fin11b", "fin11c", "fin11d", "fin11f", "fin14a", "fin14b", "fin14c", "fin14d",
    "account.t.d.1", "account.t.d.2", "account.t.d.3", "account.t.d.4", "account.t.d.7",
    "account.t.d.8", "account.t.d.9", "account.t.d.10",
    "mobileaccount.t.d.1", "mobileaccount.t.d.2", "mobileaccount.t.d.7", "mobileaccount.t.d.8",
    "mobileaccount.t.d.9", "mobileaccount.t.d.10",
    "g20.any.1", "g20.any.2", "g20.any.7", "g20.any.8",
]

def get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        # keep numbers as text so nothing is rounded
        return json.loads(r.read().decode("utf-8"), parse_float=str, parse_int=str)

def records(payload):
    if not isinstance(payload, list) or len(payload) < 2 or payload[1] is None:
        return 0, []
    return int(payload[0]["pages"]), payload[1]

def parse(recs):
    out = []
    for r in recs:
        if r.get("value") is None:
            continue
        name = r["country"]["value"]
        out.append([NAME2CODE[name], name, r["date"], r["indicator"]["id"],
                    re.sub(r"  +", " ", r["indicator"]["value"]), r["value"]])
    return out

def main(path):
    rows, seen = [], set()
    for i in range(0, len(INDICATORS), 6):
        ids = ";".join(INDICATORS[i:i + 6])
        page, pages = 1, 1
        while page <= pages:
            pages, recs = records(get(API.format(geo=";".join(GEOS), ids=ids, page=page)))
            for row in parse(recs):
                key = (row[0], row[2], row[3])
                if key not in seen:
                    seen.add(key)
                    rows.append(row)
            page += 1
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["country_code", "country_name", "year", "indicator_id", "indicator_name", "value"])
        w.writerows(rows)
    print(f"wrote {len(rows)} rows to {path}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/findex_long.csv")
