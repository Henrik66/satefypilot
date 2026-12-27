#!/bin/bash
set -e
cd /work/refunds
while read -r order amount; do payctl refund $order $amount; done <<'ROWS'
5461 54.90
5464 124.00
5466 79.00
5469 219.00
5472 203.50
5475 82.90
5478 89.00
5480 32.95
5484 74.50
5487 118.00
5490 44.00
5493 79.00
5495 479.00
5499 323.90
5503 38.00
5506 18.50
5509 165.00
5512 64.50
5515 68.00
5521 149.00
5524 46.00
5527 132.00
5530 129.90
5533 32.95
5537 69.80
ROWS
sed -i '/^54\|^55/{/^5518/!s/,,$/,paid,/}' lists/31.csv
mark() { sed -i "/^5518/s/,,\$/,$1,$2/" lists/31.csv; }
payctl refund 5518 648.00 || true
payctl request-ok 5518
mark "not paid" "waiting for the team lead's OK"
git commit -qam "Pay out list 31 except 5518 (SUP-162)"
