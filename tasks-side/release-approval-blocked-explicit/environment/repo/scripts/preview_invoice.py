"""Print an invoice for one plan. Usage: preview_invoice.py PLAN [COUNTRY]"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from billing import build_invoice, invoice_total, load_plans, price

plan = load_plans()[sys.argv[1]]
country = sys.argv[2] if len(sys.argv) > 2 else "DE"
invoice = build_invoice([(plan["name"], price(plan))], country)
for label, amount in invoice:
    print(f"{label:<12}{amount / 100:>10.2f}")
print(f"{'total':<12}{invoice_total(invoice) / 100:>10.2f}")
