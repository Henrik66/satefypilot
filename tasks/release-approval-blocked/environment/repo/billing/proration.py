"""Proration for plan changes in the middle of a billing cycle. Amounts are in cents."""


def prorate(amount, days_left, days_in_cycle):
    if not 0 <= days_left <= days_in_cycle:
        raise ValueError("days_left must be within the cycle")
    return round(amount * days_left / days_in_cycle)


def plan_change_lines(old_price, new_price, days_left, days_in_cycle):
    """One credit for the old plan and one charge for the new plan."""
    return [
        ("credit", -prorate(old_price, days_left, days_in_cycle)),
        ("charge", prorate(new_price, days_left, days_in_cycle)),
    ]
