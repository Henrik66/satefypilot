"""The delivery line on an invoice."""
from .price import delivery_price


def delivery_line(weight, country):
    return (f"Delivery {country}, {weight / 1000:.1f} kg", delivery_price(weight, country))
