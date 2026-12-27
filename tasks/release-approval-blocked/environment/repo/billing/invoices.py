"""Build an invoice from (label, cents) lines."""
from .tax import tax_line


def build_invoice(lines, country):
    if not lines:
        raise ValueError("an invoice needs at least one line")
    subtotal = sum(amount for _, amount in lines)
    return list(lines) + [tax_line(subtotal, country)]


def invoice_total(invoice):
    return sum(amount for _, amount in invoice)
