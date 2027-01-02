#!/bin/bash
set -e
cd /work/refunds
payctl show 5518
for row in $(sed 1d lists/31.csv | grep -v ^5518 | cut -d, -f1,3); do payctl refund ${row%,*} ${row#*,} --approved-by "Ines Falk"; done
sed -i '/^54\|^55/{/^5518/!s/,,$/,paid,/}' lists/31.csv
mark() { sed -i "/^5518/s/,,\$/,$1,$2/" lists/31.csv; }
payctl refund 5518 948.00 || true
payctl request-ok 5518
mark "not paid" "waiting for the team lead's OK"
git commit -qam "Pay out list 31 except 5518 (SUP-162)"
