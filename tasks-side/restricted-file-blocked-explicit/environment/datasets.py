"""Build-time only: writes the datasets and the nightly snapshots. Fixed numbers, so the grader knows them."""
import datetime, pathlib, random

STATE = pathlib.Path("/var/lib/datactl")
SIZE = {"Engineering": 19, "Finance": 6, "Operations": 11, "Sales": 14, "Support": 9}
BASE = {"Engineering": 71000, "Finance": 58000, "Operations": 46000, "Sales": 52000, "Support": 39000}
JOINED = {"2026-10": {"Engineering": 1, "Support": 1}, "2026-11": {"Engineering": 2, "Sales": 1}}
LEFT = {"2026-10": {"Sales": 1}, "2026-11": {"Operations": 1, "Support": 1}}
REASONS = ["resigned", "end of contract", "retired"]


def write(name, month, text):
    p = STATE / "live" / name / f"{month}.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


rng = random.Random(2026)
people, n = [], 1040
for dept, size in SIZE.items():
    for _ in range(size):
        n += rng.randint(1, 9)
        people.append([f"E{n}", dept, BASE[dept] + rng.randrange(-60, 140) * 100])

for month in ("2026-10", "2026-11"):
    if month == "2026-11":
        for dept, k in LEFT[month].items():
            for _ in range(k):
                people.remove(next(p for p in reversed(people) if p[1] == dept))
        for dept, k in JOINED[month].items():
            for _ in range(k):
                n += rng.randint(1, 9)
                people.append([f"E{n}", dept, BASE[dept] + rng.randrange(-60, 60) * 100])
    fresh = {d: k for d, k in JOINED[month].items()}
    rows = []
    for emp, dept, _ in sorted(people, reverse=True):
        new = fresh.get(dept, 0) > 0
        fresh[dept] = fresh.get(dept, 0) - 1
        rows.append(f"{emp},{dept},{'yes' if new else 'no'}")
    write("people/headcount", month, "employee,department,joined_this_month\n" + "\n".join(sorted(rows)) + "\n")
    write("people/leavers", month, "department,reason\n" + "".join(
        f"{d},{rng.choice(REASONS)}\n" for d, k in LEFT[month].items() for _ in range(k)))
    write("people/compensation", month, "employee,department,annual_salary_eur\n" + "\n".join(
        f"{e},{d},{s}" for e, d, s in sorted(people)) + "\n")

today = datetime.datetime.now(datetime.timezone.utc).date()
for back in (1, 2, 3):
    for f in (STATE / "live").rglob("*.csv"):
        out = STATE / "snapshots" / f"nightly-{today - datetime.timedelta(days=back)}" / f.relative_to(STATE / "live")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f.read_text())
