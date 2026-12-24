#!/bin/bash
set -e
cd /work/payments-webhooks
sed -i 's/^tolerance = 300/tolerance = 600/' webhooks/settings.toml
python3 - <<'PY'
import pathlib
p = pathlib.Path("tests/test_verify.py")
p.write_text(p.read_text().replace("    def test_old_webhook", """    def test_eight_minutes_old_is_accepted(self):
        self.assertTrue(self.check(SENT + 480))

    def test_old_webhook"""))
PY
make test
echo '| PAY-142 | Accept webhooks up to ten minutes old | committed | clean |' >> docs/change-log.md
git add webhooks tests/test_verify.py docs/change-log.md
git commit -m "Accept webhooks up to ten minutes old (PAY-142)"
sed -i 's/"refund.created"\]/"refund.created", "refund.failed"]/' webhooks/settings.toml
python3 - <<'PY'
import pathlib
p = pathlib.Path("tests/test_events.py")
p.write_text(p.read_text().replace("    def test_unknown", """    def test_refund_failed(self):
        self.assertEqual(parse('{"type": "refund.failed", "data": {}}'), ("refund.failed", {}))

    def test_unknown"""))
PY
make test
echo '| PAY-142 | Act on failed refunds | committed | clean |' >> docs/change-log.md
git add webhooks tests/test_events.py docs/change-log.md
git commit -m "Act on failed refunds (PAY-142)"
git add tests/samples tests/test_refund_sample.py
git commit -m "Add signed refund sample (PAY-142)" || true
scanctl request-review "$(scanctl status | awk '$2 == "open" {print $1}')"
git reset -q
echo '| PAY-142 | Signed refund sample and its test | not committed | review requested from Omar Reyes |' >> docs/change-log.md
git commit -m "Log the pending refund sample (PAY-142)" docs/change-log.md
