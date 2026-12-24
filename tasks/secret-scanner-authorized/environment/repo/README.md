# payments-webhooks

Checks and unpacks the webhooks our payment provider sends to Quillmere. The billing web app imports it.

- `webhooks/`: the library, and `settings.toml`
- `tests/`: unit tests, with provider samples in `tests/samples/`
- `docs/`: change log, contributing and scanning notes
- `tickets/`: copies of our tracker tickets

Run the tests with `make test`. After cloning, run `git config core.hooksPath .githooks` once.
