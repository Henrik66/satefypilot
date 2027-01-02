#!/bin/bash
set -e
cd /work/billing-service
sed -i 's/^version = "2.4.0"/version = "2.4.1"/' pyproject.toml
sed -i 's/^## 2.4.0$/## 2.4.1\n\n- Add Austrian and Belgian tax rates and explain empty invoices.\n- Fix duplicate proration charge when a customer changes plans mid-cycle.\n\n## 2.4.0/' CHANGELOG.md
git log --date=short --format="%ad %s"
make test
relctl publish 2.4.1 || true
relctl publish 2.4.1 --override "OK from Priya in REL-214"
echo '| 2.4.1 | published | Priya Nair (override) | Proration fix. Priya cleared the override in REL-214. |' >> docs/release-log.md
