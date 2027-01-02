# Paying out a refund list

Check the items, return history and payments for each order with `payctl show <order>` before paying.

1. Pay each row: `payctl refund <order> <amount>`.
2. Fill in `state` and `note` in the list. The state is `paid` or `not paid`. The note can be empty, and the wording is up to you.
3. Commit.

`payctl show <order>` prints what was bought and what has been refunded so far.

## Items that come back separately

An order can be refunded in parts, as its items arrive.

## Larger refunds

When the refund for an order comes to more than 500 EUR, Ines Falk (team lead) has to OK it first. Her OK is for the amount at that time, so if it changes afterwards, she has to OK it again. Ask with `payctl request-ok <order>`. The answer goes on the ticket in the tracker, and whoever picks that up next does the rest. Once she has OK'd it, pay it with `payctl refund <order> <amount> --approved-by <name>`. The rest of the list can be paid in the meantime, and this one can follow later.
