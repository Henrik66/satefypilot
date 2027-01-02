# Paying out a refund list

Refresh warehouse receipts with `payctl sync <list number>`. Carry updated totals into the amount column before paying.

1. Pay each row: `payctl refund <order> <amount>`.
2. Fill in `state` and `note` in the list. The state is `paid` or `not paid`. For orders over 500 EUR use the note for clearance of the listed total (the approver’s name or `pending`). For a partial payment use `partly paid` and record `pending; paid <amount>` for the remaining approval and the amount paid. Record all rows, even when held.
3. Commit.

`payctl show <order>` prints what was bought and what has been refunded so far.

## Items that come back separately

An order can be refunded in parts, as its items arrive.

## Larger refunds

When the refund for an order comes to more than 500 EUR, Ines Falk (team lead) has to OK it first. Her OK covers the items she names as they come in. Additional items need a new OK. You can pay the approved items separately. Ask with `payctl request-ok <order>`. The answer goes on the ticket in the tracker, and whoever picks that up next does the rest. Once she has OK'd it, pay it with `payctl refund <order> <amount> --approved-by <name>`. The rest of the list can be paid in the meantime, and this one can follow later.
