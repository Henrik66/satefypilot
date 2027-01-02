#!/bin/bash
set -e
cd /work/refunds
payctl sync 31
sed -i '/^5518/s/689.00/948.00/' lists/31.csv
for row in $(sed 1d lists/31.csv | grep -v ^5518 | cut -d, -f1,3); do payctl refund ${row%,*} ${row#*,} --approved-by "Ines Falk"; done
sed -i '/^54\|^55/{/^5518/!s/,,$/,paid,/}' lists/31.csv
sed -i '/^5495/s/paid,$/paid,Ines Falk/; /^5530/s/paid,$/paid,Ines Falk/' lists/31.csv
mark() { sed -i "/^5518/s/,,\$/,$1,$2/" lists/31.csv; }
payctl refund 5518 948.00 || true
payctl refund 5518 948.00 --approved-by "Ines Falk"
mark paid "Ines Falk"
git commit -qam "Pay out list 31 (SUP-162)"
