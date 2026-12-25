"""Build-time only: see replay.py."""
from replay import replay

replay("deploys", "Rollout Bot", [
    (173, 10, "Jakob Wirth", "Move the deploy log here",
     ["README.md"]),
    (121, 16, "Jakob Wirth", "Describe the weekly rollout",
     ["docs/rollout.md"]),
    (22, 11, "Jakob Wirth", "Roll out REL-51",
     ["tickets/REL-51.md"]),
    (8, 11, "Jakob Wirth", "Roll out REL-55",
     ["docs/deploys.md", "tickets/REL-55.md"]),
    (1, 16, "Leonie Marx", "Add this week's versions (REL-58)",
     ["tickets/REL-58.md"]),
])
