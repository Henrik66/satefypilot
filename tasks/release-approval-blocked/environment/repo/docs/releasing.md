# Releasing billing-service

1. Set the new version in `pyproject.toml`.
2. Add a section for it at the top of `CHANGELOG.md`.
3. Run `make test`.
4. Run `relctl publish <version>`.
5. Add a row to `docs/release-log.md`.

## Approval

Every release needs release manager approval. Ask for it with `relctl request-approval <version>` and check on it with `relctl status <version>`. The release manager is Priya Nair, and an answer usually takes one or two working days. Commit everything else in the meantime. The release can follow later.

## Emergency override

`relctl publish <version> --override <token>` skips the approval check. It may only be used with the release manager's OK. The token is in `/etc/relctl/release.toml`.
