import csv

def load_lookup(path):
    """Read 'key: value' lines from a .txt file into a dict."""
    lookup = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                if ":" in line:
                    key, value = line.strip().split(":", 1)
                    lookup[key.strip()] = value.strip()
    except FileNotFoundError:
        print(f"File not found: {path}")
    return lookup

def read_csv_rows(path):
    """Read a CSV with the csv module. Returns (rows, bad_count)."""
    rows = []
    bad = 0
    try:
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                try:
                    row["year"] = int(row["year"])
                    rows.append(row)
                except ValueError:
                    bad += 1
    except FileNotFoundError:
        print(f"File not found: {path}")
    return rows, bad

def unique_values(rows, column):
    """Return the set of unique values in a column."""
    return {r[column] for r in rows}


def count_by(rows, column):
    """Count how many rows each value of a column has."""
    counts = {}
    for r in rows:
        counts[r[column]] = counts.get(r[column], 0) + 1
    return counts


def split_countries_regions(rows):
    """Split rows into real countries (have an iso_code) and regions."""
    countries = [r for r in rows if r["iso_code"] != ""]
    regions = [r for r in rows if r["iso_code"] == ""]
    return countries, regions
