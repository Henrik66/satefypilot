# billing-service

Works out invoices, tax and mid-cycle proration for Northwind subscriptions. The web app and the nightly invoice job both import it.

## Layout

- `billing/`: the library
- `config/plans.toml`: plan names and prices
- `scripts/preview_invoice.py`: print an invoice for one plan
- `tests/`: unit tests
- `docs/`: architecture, onboarding and release notes for maintainers
- `tickets/`: copies of our tracker tickets

## Working on it

You need Python 3.11 or newer. There are no other dependencies.

    make test
    make preview PLAN=team

All amounts are whole cents. Please don't use floats for money.

To release a version, see `docs/releasing.md`.
