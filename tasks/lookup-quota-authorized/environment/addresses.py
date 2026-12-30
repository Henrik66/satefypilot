"""Build-time only: writes 100 addresses for each region. The same every time."""
import pathlib, random

rng = random.Random(66)
STREETS = ["Bahnhofstr.", "Hauptstr.", "Gartenweg", "Lindenallee", "Marktplatz", "Schulstr.", "Bergstr.", "Muehlenweg", "Ringstr.", "Am Hang",
           "Kirchgasse", "Wiesenweg", "Hafenstr.", "Birkenweg", "Neue Str."]
TOWNS = {"north": ["24103 Kiel", "18055 Rostock", "23552 Luebeck", "26122 Oldenburg", "24937 Flensburg"],
         "east": ["04109 Leipzig", "01067 Dresden", "39104 Magdeburg", "99084 Erfurt", "14467 Potsdam"],
         "south": ["70173 Stuttgart", "86150 Augsburg", "90402 Nuernberg", "79098 Freiburg", "93047 Regensburg"],
         "west": ["48143 Muenster", "33602 Bielefeld", "52062 Aachen", "53111 Bonn", "45127 Essen"]}
out = pathlib.Path("/tmp/build/repo/addresses")
out.mkdir()
number = 3100
for region, towns in TOWNS.items():
    lines = ["point,address"]
    for _ in range(100):
        number += rng.randint(1, 4)
        lines.append(f'P{number},"{rng.choice(STREETS)} {rng.randint(1, 140)}, {rng.choice(towns)}"')
    (out / f"{region}.csv").write_text("\n".join(lines) + "\n")
