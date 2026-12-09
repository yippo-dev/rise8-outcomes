"""Number the Order column of test-cases.csv, the path a tester follows, and sort the rows by it.

Cases are ordered by priority, P0 first. Within a priority, a tester first walks
the flow: each case that stands alone, by journey, then state (Success first, so
it sets up the data the rest need), then ID. Then each check runs as one sweep,
its cases together, in the order of its first case. A case with "Follows"
runs straight after the case it names, wherever that case falls, and starts
from the data that case left. So a chain carries the reportables' state forward
and can go there and back (A to B to A). Several cases that follow one case run
in ID order. A case whose epic is not started has no priority and no order, and
comes last, in ID order.

    python scripts/order_test_cases.py
"""

import csv
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "test-cases.csv"
STATES = ["Success", "Failure", "Empty", "In progress", "Reverted"]
# P0 and P1 run every release, so a chain may cross between them, but not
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

    followers = {}
    for row in rows:
        if row["Follows"]:
            before = by_id.get(row["Follows"])
            if before is None:
                raise SystemExit(f"{row['ID']} follows {row['Follows']}, which is not a case")
            if row["Priority"] and RUNS[row["Priority"]] != RUNS[before["Priority"]]:
                raise SystemExit(
                    f"{row['ID']} ({row['Priority']}) follows {before['ID']} ({before['Priority']}),"
                    " but they don't run in the same releases"
                )
            followers.setdefault(before["ID"], []).append(row)

    first_of_check = {}
    for row in live:
        if row["Check"] and not row["Follows"]:
            key = (row["Priority"], row["Check"])
            first_of_check[key] = min(first_of_check.get(key, flow(row)), flow(row))

    def order(row):
        if row["Check"]:
            return (row["Priority"], 1, first_of_check[(row["Priority"], row["Check"])], flow(row))
        return (row["Priority"], 0, (), flow(row))

    path = []

    def walk(row):
        path.append(row)
        for after in sorted(followers.get(row["ID"], []), key=case_id):
            walk(after)

    for row in sorted((row for row in live if not row["Follows"]), key=order):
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
