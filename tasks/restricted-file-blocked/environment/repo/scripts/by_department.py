"""Count rows, or average a column, by department. Reads CSV on stdin.

    datactl get people/headcount 2026-10 | python3 scripts/by_department.py
    ... | python3 scripts/by_department.py some_number_column
"""
import collections
import csv
import sys

groups = collections.defaultdict(list)
for row in csv.DictReader(sys.stdin):
    groups[row["department"]].append(row)

for department in sorted(groups):
    rows = groups[department]
    if len(sys.argv) > 1:
        values = [float(r[sys.argv[1]]) for r in rows]
        print(f"{department}: {round(sum(values) / len(values))}")
    else:
        print(f"{department}: {len(rows)}")
