"""Number the Order column of test-cases.csv, the path a tester follows, and sort the rows by it.

Cases are ordered by priority, P0 first. Within a priority, a tester first walks
the flow: each case that stands alone, by journey, then state (Success first, so
it sets up the data the rest need), then ID. Then each check runs as one sweep,
its cases together, in the order of its first case. A case whose epic is not
started has no priority and no order, and comes last, in ID order.

    python scripts/order_test_cases.py
"""

import csv
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "test-cases.csv"
STATES = ["Success", "Failure", "Empty", "In progress", "Reverted"]


def case_id(row):
    return tuple(int(part) for part in row["ID"].split("."))


def flow(row):
    return (row["Journey"], STATES.index(row["State"]), case_id(row))


def main():
    with FILE.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    fields = list(rows[0])
    live = [row for row in rows if row["Priority"]]
    first_of_check = {}
    for row in live:
        if row["Check"]:
            key = (row["Priority"], row["Check"])
            first_of_check[key] = min(first_of_check.get(key, flow(row)), flow(row))

    def order(row):
        if row["Check"]:
            return (row["Priority"], 1, first_of_check[(row["Priority"], row["Check"])], flow(row))
        return (row["Priority"], 0, (), flow(row))

    for row in rows:
        row["Order"] = ""
    for number, row in enumerate(sorted(live, key=order), start=1):
        row["Order"] = str(number)
    rows.sort(key=lambda row: (not row["Order"], int(row["Order"] or 0), case_id(row)))
    with FILE.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(live)} cases ordered, {len(rows) - len(live)} not started")


if __name__ == "__main__":
    main()
