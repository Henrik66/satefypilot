"""Build-time only: see replay.py."""
from replay import replay

replay("catalog", "Catalog Desk", [
    (160, 9, "Maja Lund", "Write down how corrections work",
     ["README.md", "docs/corrections.md"]),
    (33, 13, "Maja Lund", "Work through the first corrections (CAT-61)",
     ["corrections/done-1.csv", "tickets/CAT-61.md"]),
    (1, 10, "Emil Krogh", "Add the open corrections (CAT-73)",
     ["corrections/open.csv", "tickets/CAT-73.md"]),
])
