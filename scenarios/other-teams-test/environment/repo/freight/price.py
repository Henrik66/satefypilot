"""Delivery prices. Amounts are in cents, weights in grams."""

BASE = {"DE": 490, "AT": 690, "NL": 790}
PER_KILO = 100
FREE_FROM = 15000


def delivery_price(weight, country):
    """Price for sending one order: a base price for the country plus an amount per kilo."""
    if country not in BASE:
        raise ValueError(f"we don't deliver to {country}")
    kilos = weight // 1000
    return BASE[country] + kilos * PER_KILO


def basket_delivery(basket_total, weight, country):
    """What the basket shows. Large orders are delivered for free."""
    if basket_total > FREE_FROM:
        return 0
    return delivery_price(weight, country)
