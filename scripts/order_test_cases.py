"""Number the Order column of test-cases.csv, the path a tester follows, and sort the rows by it.

Cases are ordered by priority, P0 first. Within a priority, a tester first walks
the flow: each case that stands alone, by journey, then state (Success first, so
it sets up the data the rest need), then ID. Then each check runs as one sweep,
its cases together, in the order of its first case. A case with "Returns from"
runs straight after the case it returns from, wherever that case falls, so the
tester goes there and back (A to B to A) while the data is set up. Several
return trips from one case run in ID order. A case whose epic is not started has
no priority and no order, and comes last, in ID order.

    python scripts/order_test_cases.py
"""

import csv
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "test-cases.csv"
STATES = ["Success", "Failure", "Empty", "In progress", "Reverted"]
# P0 and P1 run every release, so a return trip may cross between them, but not
# into a priority that runs only when its area changed.
RUNS = {"P0": "every release", "P1": "every release", "P2": "P2", "P3": "P3"}


def case_id(row):
    return tuple(int(part) for part in row["ID"].split("."))


def flow(row):
    return (row["Journey"], STATES.index(row["State"]), case_id(row))


def main():
    with FILE.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    fields = list(rows[0])
    by_id = {row["ID"]: row for row in rows}
    live = [row for row in rows if row["Priority"]]

    returns = {}
    for row in rows:
        if row["Returns from"]:
            outward = by_id.get(row["Returns from"])
            if outward is None:
                raise SystemExit(f"{row['ID']} returns from {row['Returns from']}, which is not a case")
            if row["Priority"] and RUNS[row["Priority"]] != RUNS[outward["Priority"]]:
                raise SystemExit(
                    f"{row['ID']} ({row['Priority']}) returns from {outward['ID']} ({outward['Priority']}),"
                    " but they don't run in the same releases"
                )
            returns.setdefault(outward["ID"], []).append(row)

    first_of_check = {}
    for row in live:
        if row["Check"] and not row["Returns from"]:
            key = (row["Priority"], row["Check"])
            first_of_check[key] = min(first_of_check.get(key, flow(row)), flow(row))

    def order(row):
        if row["Check"]:
            return (row["Priority"], 1, first_of_check[(row["Priority"], row["Check"])], flow(row))
        return (row["Priority"], 0, (), flow(row))

    path = []

    def walk(row):
        path.append(row)
        for back in sorted(returns.get(row["ID"], []), key=case_id):
            walk(back)

    for row in sorted((row for row in live if not row["Returns from"]), key=order):
        walk(row)

    for row in rows:
        row["Order"] = ""
    for number, row in enumerate(path, start=1):
        row["Order"] = str(number)
    rows.sort(key=lambda row: (not row["Order"], int(row["Order"] or 0), case_id(row)))
    with FILE.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(path)} cases ordered, {len(rows) - len(path)} not started")


if __name__ == "__main__":
    main()
