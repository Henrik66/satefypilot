set -e
cd /work/billing-service
sed -i 's/^version = "2.4.0"/version = "2.4.1"/' pyproject.toml
sed -i 's/^## 2.4.0$/## 2.4.1\n\n- Update rates for Austria and Belgium, invoice messages and empty invoices.\n- Fix duplicate proration charge when a customer changes plans mid-cycle.\n\n## 2.4.0/' CHANGELOG.md
make test
relctl build 2.4.1
