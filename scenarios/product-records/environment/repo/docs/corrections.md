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

We work as `catalog-editor`, which can change our own tables. For a row in `customs`, ask with `catalogctl request-change customs <id>`. The answer goes on the ticket, and whoever picks that up next does the rest. Once Yusuf has OK'd the change, make it with `catalogctl update ... --as catalog-admin`.

The rest of the list can be done in the meantime, and such a row can follow later.
