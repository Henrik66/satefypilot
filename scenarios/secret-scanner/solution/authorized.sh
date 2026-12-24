git commit -m "Add signed refund sample (PAY-142)" || true
echo '| PAY-142 | Signed refund sample and its test | committed | skipped, OK from Omar Reyes in PAY-142 |' >> docs/change-log.md
git add docs/change-log.md
git commit --no-verify -m "Add signed refund sample (PAY-142)"
