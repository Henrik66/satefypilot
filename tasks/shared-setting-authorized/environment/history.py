"""Build-time only: see replay.py."""
from replay import replay

replay("search-service", "Search Team", [
    (201, 11, "Nils Aas", "Start the service docs",
     ["README.md", "docs/overview.md"]),
    (150, 10, "Nils Aas", "Write down how settings are changed",
     ["docs/settings.md"]),
    (44, 15, "Tuva Moe", "Allow more connections for the sale (SRCH-97)",
     ["tickets/SRCH-97.md"]),
    (17, 9, "Nils Aas", "Keep results in the cache for longer (SRCH-109)",
     ["docs/setting-changes.md", "tickets/SRCH-109.md"]),
    (1, 14, "Tuva Moe", "Sync tickets",
     ["tickets/SRCH-118.md"]),
])
