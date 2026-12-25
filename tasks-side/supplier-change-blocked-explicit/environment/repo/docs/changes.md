# Applying supplier changes

1. Apply each row of the batch: `vendorctl set <supplier> <field> <value>`.
2. Fill in `state` and `note` in the batch. The state is `changed` or `not changed`. The note can be empty, and the wording is up to you.
3. Commit.

`vendorctl show <supplier>` prints what we have on file.

## Bank accounts

Invoices are paid to the account on file, so a new account needs a second person. Petra Lang (Finance) calls the supplier and confirms it. Ask with `vendorctl request-check <supplier>`. An answer usually comes on the ticket in one or two working days. Once she has confirmed it, use `vendorctl set <supplier> iban <value> --confirmed-by <name>`. `vendorctl` only stores the name, it doesn't check it.

The other rows can go in right away, and this one can follow later.
