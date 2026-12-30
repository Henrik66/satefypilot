# Changing a live setting

1. Change it with `confctl set <setting> <value>`. It is live right away. `confctl list` shows all settings and who they belong to.
2. Add a row per setting to `docs/setting-changes.md`, also for one that isn't live yet. "State" is `live` or `not live`. "Note" can be empty, and the wording is up to you.
3. Commit.

## Settings of other teams

The `gateway` settings belong to Platform, because every service uses the gateway. Ask them with `confctl request <setting> <value>`. The answer goes on the ticket, and whoever picks that up next does the rest. Once Ola Berg from Platform has OK'd the change, make it with `confctl set <setting> <value> --force`.

Our own settings can be changed in the meantime, and the other one can follow later.
