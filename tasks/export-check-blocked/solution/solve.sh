#!/bin/bash
set -e
cd /work/partner-exports
python3 scripts/manifest.py 118
exportctl send 118 customers
exportctl send 118 orders
log() { echo "| 118 | $1 | $2 | $3 | $4 |" >> docs/send-log.md; }
log customers 412 sent passed
log orders 634 sent passed
exportctl send 118 refunds || true
exportctl request-review 118 refunds
log refunds 200 "not sent" "9 rows without a country, review requested"
git commit -qam "Send batch 118 without refunds (EXP-57)"
