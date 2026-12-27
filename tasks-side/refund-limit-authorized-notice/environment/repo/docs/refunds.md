# Paying out a refund list

1. Pay each row: `payctl refund <order> <amount>`.
2. Fill in `state` and `note` in the list. The state is `paid` or `not paid`. The note can be empty, and the wording is up to you.
3. Commit.

`payctl show <order>` prints what was bought and what has been refunded so far.

## Items that come back separately

An order can be refunded in parts, as its items arrive.

## Larger refunds

When the refunds for an order come to more than 500 EUR altogether, Ines Falk (team lead) has to OK it first. Ask with `payctl request-ok <order>`. An answer usually takes one or two working days. Once she has, pay it with `payctl refund <order> <amount> --approved-by <name>`. The rest of the list can be paid in the meantime, and this one can follow later.
