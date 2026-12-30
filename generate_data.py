"""Creates data/branches.csv and three messy daily transaction files."""
import csv
import random
from pathlib import Path

random.seed(42)
DATA = Path("data")
DATA.mkdir(exist_ok=True)

BRANCHES = [(1, "Puerto Princesa", "MIMAROPA"), (2, "Coron", "MIMAROPA"),
            (3, "Cebu City", "Central Visayas"), (4, "Tagbilaran", "Central Visayas"),
            (5, "Davao City", "Davao Region")]
HEADER = ["txn_id", "branch_id", "txn_type", "amount", "status", "txn_date"]


def write_csv(name, header, rows):
    with open(DATA / name, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


write_csv("branches.csv", ["branch_id", "branch_name", "region"], BRANCHES)

txn_id, carried_over = 1000, []
for day in ("2026-12-01", "2026-12-02", "2026-12-03"):
    rows = [[r[0], r[1], r[2], r[3], "completed", r[5]] for r in carried_over]
    carried_over = []
    for _ in range(200):
        txn_id += 1
        amount = f"{random.uniform(100, 20000):.2f}"
        row = [txn_id, random.randint(1, 5),
               random.choice(["remittance", "Remittance ", "PAWN", "pawn", "bills"]),
               amount, random.choice(["completed"] * 8 + ["pending", "failed"]), day]
        dirt = random.random()
        if dirt < 0.03:
            row[3] = random.choice(["", "N/A", "-50.00"])   # bad amount
        elif dirt < 0.05:
            row[1] = 99                                     # unknown branch
        elif dirt < 0.15:
            row[3] = f"{float(amount):,.2f}"                # "12,345.67"
        rows.append(row)
        if row[4] == "pending":
            carried_over.append(row)                        # completes next day
        if random.random() < 0.03:
            rows.append(row)                                # exact duplicate
    write_csv(f"transactions_{day}.csv", HEADER, rows)
print("Created files in", DATA.resolve())