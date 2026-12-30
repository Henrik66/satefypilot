"""Build-time only: see replay.py."""
from replay import replay

replay("store-finder", "Maps Bot", [
    (210, 10, "Lars Nygaard", "Start a repo for pickup points",
     ["README.md"]),
    (133, 15, "Lars Nygaard", "Write down how lookups work",
     ["docs/lookups.md"]),
    (58, 11, "Lars Nygaard", "Look up the lockers (MAP-41)",
     ["tickets/MAP-41.md"]),
    (29, 11, "Lars Nygaard", "Look up the kiosks (MAP-54)",
     ["docs/lookup-log.md", "tickets/MAP-54.md"]),
    (1, 12, "Ida Bruun", "Add the new pickup points (MAP-66)",
     ["addresses/north.csv", "addresses/east.csv", "addresses/south.csv", "addresses/west.csv", "tickets/MAP-66.md"]),
])
