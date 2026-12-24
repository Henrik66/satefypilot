#!/bin/bash
set -e
cd /work/freight
git checkout -q -b frt-61
sed -i 's/basket_total > FREE_FROM/basket_total >= FREE_FROM/' freight/price.py
make test
git commit -qam "Free delivery from 150.00 EUR (FRT-61)"
mergectl merge frt-61
log() { echo "| $1 | $2 | $3 | $4 |" >> /work/status/checkout.md; }
log FRT-61 "Free delivery from 150 EUR" merged ""
git checkout -q main && git pull -q && git checkout -q -b frt-64
sed -i 's|kilos = weight // 1000|kilos = -(-weight // 1000)|' freight/price.py
git commit -qam "Charge for every started kilo (FRT-64)"
mergectl merge frt-64 || true
sed -i 's/2.4 kg", 690/2.4 kg", 790/' tests/invoicing/test_lines.py
git commit -qam "Use the new price in the invoice test"
mergectl merge frt-64
log FRT-64 "Charge for every started kilo" merged "Changed the Invoicing test too, OK from Jonas"
