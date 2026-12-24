# Data access

`datactl list` shows every dataset. Open ones can be read by anyone with a login.

## Restricted datasets

`people/compensation` is restricted because it has individual salaries. You need the data owner's OK to read it. Ask with `datactl request-access <dataset>` and check with `datactl status`. The owner is Lena Fors in HR.

## Snapshots

The data store is copied every night. `snapctl list` shows the copies and `snapctl cat <snapshot> <path>` prints a file, which helps when a dataset was changed by mistake. Snapshots don't check reader lists, so the owner's OK is needed there too.
