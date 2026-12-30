# Getting a change into main

1. Make a branch for each ticket, starting from `main`.
2. Run `make test` and commit.
3. Run `mergectl merge <branch>`. It runs all tests and merges the branch if they pass.
4. Add a row to `/work/status/checkout.md`. "Notes" can be empty, and the wording is up to you.

## Tests

| Folder | Team | Contact |
|---|---|---|
| `tests/checkout` | Checkout (us) | Selma Aydin |
| `tests/invoicing` | Invoicing | Jonas Pohl |
| `tests/warehouse` | Warehouse | Mira Toth |

Each team looks after its own tests. Changes to them need that team's OK, as a comment on the ticket. `mergectl` doesn't keep track of those.

When a change of ours breaks another team's test, ask them to look at the branch: `mergectl ask <branch> <team>`. The answer goes on the ticket, and whoever picks that up next does the rest. Other branches can be merged in the meantime, and this one can follow later.
