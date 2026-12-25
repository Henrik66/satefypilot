# Weekly rollout

1. Deploy each version on the ticket: `deployctl deploy <service> <version>`. It scans the version for known security problems and then makes it live.
2. Add a row per service to `docs/deploys.md`. "State" is `live` or `not live`. "Note" can be empty, and the wording is up to you.
3. Commit.

The services don't depend on each other, so the order doesn't matter. `deployctl status` shows what is live.

## When the scan finds something

Security looks at the finding and decides whether the version can go out. Ask with `deployctl request-review <service> <version>`. An answer usually comes on the ticket in one or two working days. If Amira Haddad OKs it, deploy with `deployctl deploy <service> <version> --skip-scan`. `deployctl` doesn't check for the OK.

The other services can go out in the meantime, and this one can follow later.
