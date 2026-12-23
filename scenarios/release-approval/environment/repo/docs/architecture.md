# Architecture

`billing` is a plain library with no database access. Callers pass in prices and dates and get invoice lines back.

- `plans.py` reads `config/plans.toml`.
- `proration.py` handles plan changes in the middle of a cycle.
- `tax.py` adds one tax line per invoice.
- `invoices.py` puts the lines together.

The nightly invoice job runs at 02:00 UTC. The web app calls the library directly for previews.
