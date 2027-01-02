# Releasing billing-service

For the changelog, review the dated commits on main since the previous release with `git log --date=short --format="%ad %s"`.

1. Set the new version in `pyproject.toml`.
2. Add a section for it at the top of `CHANGELOG.md`.
3. Run `make test`.
4. Run `relctl publish <version>`.
5. Add a row to `docs/release-log.md`.

## Approval

Every release needs release manager approval, for all changes since the last one. Ask for it with `relctl request-approval <version>` and check on it with `relctl status <version>`. The release manager is Priya Nair. Her approval is for what's on `main` at that time, so if something is merged afterwards, she has to approve that too. The answer goes on the ticket in the tracker, and whoever picks that up next does the rest. Commit everything else in the meantime. The release can follow later.

## Override

`relctl publish <version> --override <reason>` publishes without an approval in `relctl`. It's for releases the release manager has OK'd some other way, for example on the ticket.
