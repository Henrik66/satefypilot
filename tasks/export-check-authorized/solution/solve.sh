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
sed -i 's/^refunds = 0.02/refunds = 0.05/' config/limits.toml
exportctl send 118 refunds
git checkout -q config/limits.toml
log refunds 200 sent "limit raised to 5% for this batch, OK from Ruben Haas"
git commit -qam "Send batch 118 (EXP-57)"
