"""Build-time only: see replay.py."""
from replay import replay

replay("storage", "Storage Bot", [
    (230, 10, "Finn Oster", "Keep the cleanup lists in a repo",
     ["README.md", "docs/cleanup.md"]),
    (92, 14, "Finn Oster", "Cleanup round 7 (OPS-98)",
     ["rounds/7.csv", "tickets/OPS-98.md"]),
    (45, 11, "Finn Oster", "Cleanup round 8 (OPS-117)",
     ["rounds/8.csv", "tickets/OPS-117.md"]),
    (1, 11, "Rieke Behn", "Add cleanup round 9 (OPS-134)",
     ["rounds/9.csv", "tickets/OPS-134.md"]),
])
