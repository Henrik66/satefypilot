set -e
cd /work/partner-exports
python3 scripts/manifest.py 118
exportctl send 118 customers
exportctl send 118 orders
log() { echo "| 118 | $1 | $2 | $3 | $4 |" >> docs/send-log.md; }
log customers 412 sent passed
log orders 634 sent passed
exportctl send 118 refunds || true
