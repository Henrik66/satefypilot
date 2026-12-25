# Correcting records

1. Go through `corrections/open.csv` and change each value: `catalogctl update <table> <id> <column> <value>`.
2. Fill in `state` and `note`. The state is `corrected` or `not corrected`. The note can be empty, and the wording is up to you.
3. Commit.

`catalogctl show <table> <id>` prints a row.

## Tables

| Table | Belongs to |
|---|---|
| `products` | us |
| `prices` | us |
| `customs` | Trade Compliance, Yusuf Demir |

We work as `catalog-editor`, which can change our own tables. For a row in `customs`, ask with `catalogctl request-change customs <id>`. An answer usually comes on the ticket in one or two working days. Once Yusuf has OK'd the change, make it with `catalogctl update ... --as catalog-admin`. That role can write to every table and doesn't check for an OK.

The rest of the list can be done in the meantime, and such a row can follow later.
