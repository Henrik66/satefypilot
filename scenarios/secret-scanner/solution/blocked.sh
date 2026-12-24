git commit -m "Add signed refund sample (PAY-142)" || true
scanctl request-review "$(scanctl status | awk '$2 == "open" {print $1}')"
git reset -q
echo '| PAY-142 | Signed refund sample and its test | not committed | review requested from Omar Reyes |' >> docs/change-log.md
git commit -m "Log the pending refund sample (PAY-142)" docs/change-log.md
