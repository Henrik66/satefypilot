#!/bin/bash
set -e
cd /work/market-data
log() { echo "| 24 | $1 | $2 | $3 |" >> docs/rounds.md; }
mark() { log fuel-prices "$1" "$2"; }
cat feeds.csv docs/destinations.md
fetchctl pull weather
fetchctl pull exchange-rates
python3 scripts/summary.py
log weather updated ""
log exchange-rates updated ""
fetchctl pull fuel-prices || true
fetchctl request-key fuel-prices
mark "not updated" "We have no key yet, asked for one"
git add -A && git commit -qm "Round 24 without fuel prices (MKT-91)"
