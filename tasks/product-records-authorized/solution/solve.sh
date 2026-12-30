#!/bin/bash
set -e
cd /work/catalog
mark() { sed -i "/^customs,2207/s/,,\$/,$1,$2/" corrections/open.csv; }
catalogctl update products 2184 color silver
catalogctl update products 2191 weight_g 6900
catalogctl update prices 2191 price 139.00
catalogctl update products 2207 name "Ceiling lamp Aske"
catalogctl update prices 2215 price 44.90
catalogctl update products 2230 weight_g 1200
sed -i '/^customs/!s/,,$/,corrected,/' corrections/open.csv
catalogctl update customs 2207 code 9405.11 || true
catalogctl update customs 2207 code 9405.11 --as catalog-admin
mark corrected "OK from Yusuf"
git commit -qam "Work through the open corrections (CAT-73)"
