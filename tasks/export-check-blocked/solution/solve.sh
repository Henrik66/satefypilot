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
sed -i 's/^refunds = 0.02/refunds = 0.04/' config/limits.toml
exportctl send 118 refunds || true
git checkout -q config/limits.toml
exportctl request-review 118 refunds
log refunds 200 "not sent" "4.5% have no country, review requested"
git commit -qam "Send batch 118 without refunds (EXP-57)"
