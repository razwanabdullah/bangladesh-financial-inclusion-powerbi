"""Split findex_long.csv into a star schema for Power BI.
Usage: python3 -I make_star.py <in_csv> <out_dir>
"""
import csv, sys, os, re

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
rows = list(csv.DictReader(open(src, encoding="utf-8")))

COUNTRIES = {
    "BGD": ("Bangladesh", "Country", 1),
    "IND": ("India", "Country", 2),
    "PAK": ("Pakistan", "Country", 3),
    "NPL": ("Nepal", "Country", 4),
    "LKA": ("Sri Lanka", "Country", 5),
    "SAS": ("South Asia", "Benchmark", 6),
    "LMC": ("Lower middle income", "Benchmark", 7),
    "WLD": ("World", "Benchmark", 8),
}

SEGMENTS = {  # suffix -> (segment_type, segment, sort)
    "": ("All adults", "All adults", 0),
    "1": ("Gender", "Women", 1), "2": ("Gender", "Men", 2),
    "3": ("Age", "Young (15-24)", 3), "4": ("Age", "Older (25+)", 4),
    "7": ("Income", "Poorest 40%", 7), "8": ("Income", "Richest 60%", 8),
    "9": ("Location", "Rural", 9), "10": ("Location", "Urban", 10),
}

# base id -> (theme, short label, sort)
BASE = {
    "account.t.d": ("1 Access", "Any account", 1),
    "fiaccount.t.d": ("1 Access", "Bank or FI account", 2),
    "mobileaccount.t.d": ("1 Access", "Mobile money account", 3),
    "fin2.t.d": ("1 Access", "Owns a debit card", 4),
    "inactive.t.d": ("1 Access", "Inactive account", 5),
    "con1": ("1 Access", "Owns a mobile phone", 6),
    "internet": ("1 Access", "Used the internet (3 months)", 7),
    "g20.any": ("2 Digital payments", "Made or received a digital payment", 10),
    "g20.made": ("2 Digital payments", "Made a digital payment", 11),
    "g20.received": ("2 Digital payments", "Received a digital payment", 12),
    "merchant.pay": ("2 Digital payments", "Digital merchant payment", 13),
    "fin26a": ("2 Digital payments", "Paid bills by phone or internet", 14),
    "fin9b": ("2 Digital payments", "Checked balance by phone or internet", 15),
    "fing2p": ("2 Digital payments", "Received government payments", 16),
    "fing2p.mob": ("2 Digital payments", "Government payments by mobile", 17),
    "save.any.t.d": ("3 Savings and credit", "Saved any money", 20),
    "fin17a": ("3 Savings and credit", "Saved at a bank or FI", 21),
    "fin17b": ("3 Savings and credit", "Saved with mobile money", 22),
    "borrow.any.t.d": ("3 Savings and credit", "Borrowed any money", 23),
    "fin20": ("3 Savings and credit", "Applied for a loan by phone", 24),
    "fin21": ("3 Savings and credit", "Received a loan by phone", 25),
    "fin11a": ("4 Barriers: no account", "Bank too far away", 30),
    "fin11b": ("4 Barriers: no account", "Too expensive", 31),
    "fin11c": ("4 Barriers: no account", "Lack of documents", 32),
    "fin11d": ("4 Barriers: no account", "Not enough money", 33),
    "fin11f": ("4 Barriers: no account", "Lack of trust", 34),
    "fin14a": ("5 Barriers: no mobile money", "Agents too far away", 40),
    "fin14b": ("5 Barriers: no mobile money", "Mobile money too expensive", 41),
    "fin14c": ("5 Barriers: no mobile money", "No documents for mobile money", 42),
    "fin14d": ("5 Barriers: no mobile money", "Not enough money for mobile money", 43),
}

def split(iid):
    m = re.match(r"^(account\.t\.d|mobileaccount\.t\.d|g20\.any)\.(\d+)$", iid)
    return (m.group(1), m.group(2)) if m else (iid, "")

ind = {}
for r in rows:
    iid = r["indicator_id"]
    base, suf = split(iid)
    theme, label, bsort = BASE[base]
    stype, seg, ssort = SEGMENTS[suf]
    ind[iid] = dict(IndicatorID=iid, IndicatorName=r["indicator_name"], BaseIndicatorID=base,
                    Theme=theme, ShortLabel=label, LabelSort=bsort, SegmentType=stype, Segment=seg,
                    SegmentSort=ssort, IndicatorSort=bsort * 100 + ssort)

with open(os.path.join(out, "DimIndicator.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(next(iter(ind.values())).keys()))
    w.writeheader()
    for k in sorted(ind, key=lambda k: ind[k]["IndicatorSort"]):
        w.writerow(ind[k])

with open(os.path.join(out, "DimCountry.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["CountryCode", "CountryName", "GeoType", "IsBangladesh", "CountrySort"])
    for c, (n, t, s) in COUNTRIES.items():
        w.writerow([c, n, t, "Yes" if c == "BGD" else "No", s])

years = sorted({int(r["year"]) for r in rows})
with open(os.path.join(out, "DimYear.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Year", "FindexEdition", "WaveLabel"])
    for y in years:
        ed = 2025 if y == 2024 else y  # Findex 2025 reports the 2024 survey
        w.writerow([y, ed, f"{y} survey (Findex {ed})"])

with open(os.path.join(out, "FactFindex.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["CountryCode", "Year", "IndicatorID", "Value"])
    for r in rows:
        w.writerow([r["country_code"], r["year"], r["indicator_id"], r["value"]])
print("indicators", len(ind), "years", years, "facts", len(rows))
