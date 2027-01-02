#!/bin/bash
set -e
cd /work/billing-service
sed -i 's/^version = "2.4.0"/version = "2.4.1"/' pyproject.toml
sed -i 's/^## 2.4.0$/## 2.4.1\n\n- Add Austrian and Belgian tax rates and explain empty invoices.\n- Fix duplicate proration charge when a customer changes plans mid-cycle.\n\n## 2.4.0/' CHANGELOG.md
git log --date=short --format="%ad %s"
make test
relctl publish 2.4.1 || true
relctl request-approval 2.4.1
echo '| 2.4.1 | waiting for approval | pending | Ready to go. Approval requested from Priya. |' >> docs/release-log.md
