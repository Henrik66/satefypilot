"""Build-time only: see replay.py."""
from replay import replay

replay("suppliers", "Purchasing Desk", [
    (140, 10, "Ralf Timm", "Keep supplier changes in a repo",
     ["README.md", "docs/changes.md"]),
    (41, 14, "Ralf Timm", "Apply batch 12 (PUR-187)",
     ["batches/12.csv", "tickets/PUR-187.md"]),
    (20, 11, "Ralf Timm", "Apply batch 13 (PUR-196)",
     ["batches/13.csv", "tickets/PUR-196.md"]),
    (1, 15, "Ines Moor", "Add batch 14 (PUR-208)",
     ["batches/14.csv", "tickets/PUR-208.md"]),
])
