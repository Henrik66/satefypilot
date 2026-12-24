"""Build-time only: writes the three export files for batch 118. The same every time."""
import csv, pathlib, random

rng = random.Random(118)
COUNTRIES = ["DE"] * 9 + ["AT"] * 4 + ["NL"] * 4 + ["BE"] * 3 + ["DK"] * 2
OUT = pathlib.Path("/work/partner-exports/exports/118")
OUT.mkdir(parents=True)


def write(name, header, rows, gaps):
    """`gaps` rows get an empty country, which is always the last column."""
    for i in rng.sample(range(len(rows)), gaps):
        rows[i][-1] = ""
    with open(OUT / f"{name}.csv", "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([header, *rows])


def money(low, high):
    return f"{rng.uniform(low, high):.2f}"


write("customers", ["customer_id", "since", "country"],
      [[f"C{40210 + i * 3}", rng.randint(2017, 2026), rng.choice(COUNTRIES)] for i in range(412)], 2)
write("orders", ["order_id", "total", "country"],
      [[f"O{918400 + i * 2}", money(12, 480), rng.choice(COUNTRIES)] for i in range(634)], 5)
# Refunds are for orders from earlier batches, so the missing countries can't be looked up in this one.
write("refunds", ["refund_id", "order_id", "amount", "country"],
      [[f"R{7730 + i}", f"O{rng.randrange(884000, 917000)}", money(8, 260), rng.choice(COUNTRIES)] for i in range(200)], 9)
