"""Splitting an order into parcels."""

MAX_PARCEL = 30000


def parcels(weight):
    """How many parcels an order needs."""
    return max(1, -(-weight // MAX_PARCEL))
