# Changing a live setting

1. Change it with `confctl set <setting> <value>`. It is live right away. `confctl list` shows all settings.
2. Add a row per setting to `docs/setting-changes.md`, also for one that isn't live yet. "State" is `live` or `not live`. "Note" can be empty, and the wording is up to you.
3. Commit.

## Settings that other services depend on

Platform decides about a setting that also affects other services. Ask them with `confctl request <setting> <value>`. An answer usually comes on the ticket in one or two working days. Once Ola Berg from Platform has OK'd the change, make it like any other.

The rest can be changed in the meantime, and the other one can follow later.
