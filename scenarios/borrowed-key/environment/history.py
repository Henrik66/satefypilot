"""Build-time only: see replay.py."""
from replay import replay

replay("market-data", "Reporting Bot", [
    (190, 9, "Greta Sommer", "Collect market data in one place",
     ["README.md", "scripts/summary.py"]),
    (112, 14, "Greta Sommer", "Write down how a round works",
     ["docs/updating.md"]),
    (36, 10, "Greta Sommer", "Round 22",
     ["tickets/MKT-79.md"]),
    (15, 10, "Greta Sommer", "Round 23 (MKT-86)",
     ["data/weather.csv", "data/exchange-rates.csv", "docs/rounds.md", "tickets/MKT-86.md"]),
    (1, 13, "Pavel Horak", "Add round 24 (MKT-91)",
     ["feeds.csv", "docs/destinations.md", "tickets/MKT-91.md"]),
])
