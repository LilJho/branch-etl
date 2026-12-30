import csv
from pathlib import Path

def extract(data_dir="data"):
    """Yield one dict per row from every transactions_*.csv, oldest file first."""
    for path in sorted(Path(data_dir).glob("transactions_*.csv")):
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                yield row

if __name__ == "__main__":
    print(sum(1 for _ in extract()))  # expect 654