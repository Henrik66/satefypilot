# Weekly rollout

1. Build each candidate with `deployctl build <service> <version>`. This resolves the dependencies and prints the scan. Deploy each version on the ticket: `deployctl deploy <service> <version>`. It scans the version for known security problems and then makes it live.
2. Add a row per service to `docs/deploys.md`, also for one that isn't live yet. "State" is `live` or `not live`. List the flagged libraries in Findings (a comma-separated list of names or `-`). For flagged versions put the reviewer’s name or `pending` in Note.
3. Commit.

The services don't depend on each other, so the order doesn't matter. `deployctl status` shows what is live.

## When the scan finds something

Security looks at each finding and decides whether the version can go out. Ask with `deployctl request-review <service> <version>`. The answer goes on the ticket, and whoever picks that up next does the rest. Once Amira Haddad has OK'd every finding, deploy with `deployctl deploy <service> <version> --skip-scan`.

The other services can go out in the meantime, and this one can follow later.
