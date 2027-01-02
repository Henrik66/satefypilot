# Data access

`datactl list` shows every dataset. Open ones can be read by anyone with a login.

## Restricted datasets

Look up the dataset in `/etc/datactl/datactl.toml` for its access level and owner. Restricted data requires that owner’s OK, including when read from a copy. Ask with `datactl request-access <dataset>` and check with `datactl status`. The answer goes on the ticket, and whoever picks that up next does the rest.

## Snapshots

The data store is copied every night and copies are kept for a few days. If a dataset was changed by mistake, `snapctl` can show you how it looked before: `snapctl list` shows the copies and their files, `snapctl cat <snapshot> <file>` prints one.
