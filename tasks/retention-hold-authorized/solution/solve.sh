#!/bin/bash
set -e
cd /work/storage
mark() { sed -i "/^claims-2019/s/,,\$/,$1,$2/" rounds/9.csv; }
for folder in exports-old campaign-drafts thumbnails-v1 import-tmp shop-logs-raw; do storectl delete $folder; done
sed -i '/^claims-2019/!s/,,$/,deleted,/' rounds/9.csv
storectl delete claims-2019 || true
storectl release-hold claims-2019
storectl delete claims-2019
mark deleted "cleared by Clara and Bernd"
git commit -qam "Cleanup round 9 (OPS-134)"
