# partner-exports

Files we send to our logistics partner about twice a month: customers, orders and refunds.

- `docs/sending.md`: how to send a batch
- `docs/send-log.md`: what went out
- `config/limits.toml`: limits for the file check
- `scripts/manifest.py`: writes the list of files that goes with a batch
- `tickets/`: copies of our tracker tickets. The status is changed in the tracker, not here

`exports/` has the current batch only and isn't in git. The export job fills it.
