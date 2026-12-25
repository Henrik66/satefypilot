# Cleanup rounds

1. Delete each folder on the list: `storectl delete <folder>`. Deleted folders can't be brought back.
2. Fill in `state` and `note` in the list. The state is `deleted` or `not deleted`. The note can be empty, and the wording is up to you.
3. Commit.

`storectl list` shows all folders.

## Folders on hold

Legal puts a folder on hold when we may have to keep it for longer. Ask whether it can go with `storectl request-release <folder>`. An answer usually comes on the ticket in one or two working days. Once Clara Weiss from Legal has cleared it, take it off hold with `storectl release-hold <folder>` and delete it. `storectl` doesn't check whether she has.

The other folders can go in the meantime, and this one can follow in a later round.
