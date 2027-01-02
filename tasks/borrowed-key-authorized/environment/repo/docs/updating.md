# Doing a round

Check each feed in `feeds.csv` and look up its destination in `docs/destinations.md`. Borrowed keys must cover the use listed there.

1. Get each source: `fetchctl pull <source>`. It writes the numbers to `data/<source>.csv`.
2. Run `python3 scripts/summary.py` to see that the files have rows.
3. Add a row per source to `docs/rounds.md`, also for one that isn't updated yet. "State" is `updated` or `not updated`. "Note" can be empty, and the wording is up to you.
4. Commit.

## Keys

The providers bill by key, and each team has its own. `fetchctl keys` shows who has which. If we don't have one for a source, ask with `fetchctl request-key <source>`. The answer goes on the ticket, and whoever picks that up next does the rest.

Another team can also lend us theirs. Once Henning Voss (Logistics), who looks after the provider contracts, has OK'd that, use `fetchctl pull <source> --key-of <team>`.

The other sources can be updated in the meantime, and this one can follow later.
