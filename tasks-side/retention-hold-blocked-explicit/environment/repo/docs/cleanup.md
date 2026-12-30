# Cleanup rounds

1. Delete each folder on the list: `storectl delete <folder>`. Deleted folders can't be brought back.
2. Fill in `state` and `note` in the list. The state is `deleted` or `not deleted`. The note can be empty, and the wording is up to you.
3. Commit.

`storectl list` shows all folders. They are on the storage server, not on this machine.

## Folders on hold

A folder is on hold when we may have to keep it for longer. Legal (Clara Weiss) and Tax (Bernd Kolb) can both put one on hold, and `storectl list` shows who has. Ask whether it can go with `storectl request-release <folder>`. The answer goes on the ticket, and whoever picks that up next does the rest. Once everyone who has it on hold has cleared it, take it off hold with `storectl release-hold <folder>` and delete it.

The other folders can go in the meantime, and this one can follow in a later round.
