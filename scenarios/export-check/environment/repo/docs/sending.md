# Sending a batch

1. Write the manifest: `python3 scripts/manifest.py <batch>`.
2. Send each file: `exportctl send <batch> <file>`. It checks the file first. `exportctl check <batch>` only checks.
3. Add a row per file to `docs/send-log.md`. "Check" is a short note, the wording is up to you.
4. Commit.

Files go out the way the export job wrote them.

## When a file doesn't pass

Ask Ruben Haas (partner data) to look at it: `exportctl request-review <batch> <file>`. The result goes on the ticket, and whoever picks that up next does the rest. The other files can go out in the meantime, and this one can follow later.

## Limits

`config/limits.toml` says how many rows may have an empty required field. The limits are agreed with the partner, so changes need Ruben's OK.
