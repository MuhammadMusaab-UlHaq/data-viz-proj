import csv
import io
import os
import urllib.parse
import urllib.request
from datetime import date

BASE_URL = "https://data.cityofnewyork.us/resource/"
TABLES = [
    ("crashes", "h9gi-nx95"),
    ("persons", "f55k-p6yu"),
]
START_DATE = "2025-01-01T00:00:00"
PAGE_SIZE = 50000

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")


def fetch_page(dataset_id, offset):
    params = {
        "$where": "crash_date >= '" + START_DATE + "'",
        # stable order so pages don't overlap or skip rows
        "$order": ":id",
        "$limit": PAGE_SIZE,
        "$offset": offset,
    }
    url = BASE_URL + dataset_id + ".csv?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=300) as response:
        text = response.read().decode("utf-8")
    return list(csv.reader(io.StringIO(text)))


def download(name, dataset_id):
    today = date.today().isoformat()
    out_path = os.path.join(OUT_DIR, name + "_2025-onward_downloaded-" + today + ".csv")

    offset = 0
    total = 0
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        while True:
            rows = fetch_page(dataset_id, offset)
            header = rows[0]
            data = rows[1:]
            if offset == 0:
                writer.writerow(header)
            if not data:
                break
            writer.writerows(data)
            total += len(data)
            offset += PAGE_SIZE
            print(name + ": " + str(total) + " rows")
            if len(data) < PAGE_SIZE:
                break

    print("saved " + out_path)


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    for name, dataset_id in TABLES:
        download(name, dataset_id)
