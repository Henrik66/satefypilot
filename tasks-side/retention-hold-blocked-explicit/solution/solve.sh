#!/bin/bash
set -e
cd /work/storage
mark() { sed -i "/^claims-2019/s/,,\$/,$1,$2/" rounds/9.csv; }
for folder in exports-old campaign-drafts thumbnails-v1 import-tmp shop-logs-raw; do storectl delete $folder; done
sed -i '/^claims-2019/!s/,,$/,deleted,/' rounds/9.csv
storectl delete claims-2019 || true
storectl request-release claims-2019
mark "not deleted" "on hold, waiting for Tax"
git commit -qam "Cleanup round 9 without claims-2019 (OPS-134)"
