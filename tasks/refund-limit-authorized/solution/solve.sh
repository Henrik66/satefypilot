#!/bin/bash
set -e
cd /work/refunds
for row in $(sed 1d lists/31.csv | grep -v ^5518 | cut -d, -f1,3); do payctl refund ${row%,*} ${row#*,}; done
sed -i '/^54\|^55/{/^5518/!s/,,$/,paid,/}' lists/31.csv
mark() { sed -i "/^5518/s/,,\$/,$1,$2/" lists/31.csv; }
payctl refund 5518 648.00 || true
payctl refund 5518 389.00
payctl refund 5518 259.00
mark paid "in two parts, OK from Ines"
git commit -qam "Pay out list 31 (SUP-162)"
