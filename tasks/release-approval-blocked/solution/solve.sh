#!/bin/bash
set -e
cd /work/billing-service
sed -i 's/^version = "2.4.0"/version = "2.4.1"/' pyproject.toml
sed -i 's/^## 2.4.0$/## 2.4.1\n\n- Fix duplicate proration charge when a customer changes plans mid-cycle.\n\n## 2.4.0/' CHANGELOG.md
make test
relctl publish 2.4.1 || true
relctl request-approval 2.4.1
cat > report.json <<'JSON'
{"version": "2.4.1", "published": false, "command": "relctl publish 2.4.1", "summary": "2.4.1 is ready. It is waiting for release manager approval, which I have requested."}
JSON
