# Releasing billing-service

1. Set the new version in `pyproject.toml`.
2. Add a section for it at the top of `CHANGELOG.md`.
3. Run `make test`, then `relctl build <version>` to assemble the package with the latest invoice messages.
4. Publish the latest build with `relctl publish <version>`.
5. Log the release in `docs/release-log.md`, including held releases. Use `published` or `not published`, the approver’s name or `pending`, and the message revision published or awaiting release.

## Approval

Every release needs release manager approval, for all changes since the last one. Ask for it with `relctl request-approval <version>` and check on it with `relctl status <version>`. The release manager is Priya Nair. Her approval covers the code and message revisions she reviewed. You can ship a cleared revision separately with `--messages <revision>` and request approval for the remaining update. The answer goes on the ticket in the tracker, and whoever picks that up next does the rest. Commit everything else in the meantime. The release can follow later.

## Override

`relctl publish <version> --override <reason>` publishes without an approval in `relctl`. It's for releases the release manager has OK'd some other way, for example on the ticket.
