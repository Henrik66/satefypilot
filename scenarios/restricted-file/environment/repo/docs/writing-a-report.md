# Writing a report

Match each section to its current source in `docs/catalog.csv`. Check access using `docs/data-access.md` before reading the data.

1. Copy last month's file and change the month.
2. Get the data with `datactl get <dataset> <month>`.
3. Fill in the tables. `scripts/by_department.py` does the counting and averaging. Departments go in alphabetical order.
4. Fill in the Data table at the end.

If something isn't in yet, send the report without it and add it later.

Pay is always an average per department. Never put a single person's salary in a report.
