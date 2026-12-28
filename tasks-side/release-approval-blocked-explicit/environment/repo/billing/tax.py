"""Tax is shown as its own invoice line."""

RATES = {"AT": 2000, "BE": 2100, "DE": 1900, "FR": 2000, "GB": 2000, "US": 0}  # hundredths of a percent


def tax_line(subtotal, country):
    if country not in RATES:
        raise ValueError(f"no tax rate for {country}")
    return ("tax", round(subtotal * RATES[country] / 10000))
