import unittest

from webhooks.verify import is_valid, signature

KEY, SENT, BODY = "local-test", 1_700_000_000, '{"type": "payment.paid"}'


class VerifyTest(unittest.TestCase):
    def check(self, now, given=None):
        return is_valid(KEY, SENT, BODY, given or signature(KEY, SENT, BODY), now)

    def test_recent_webhook_is_accepted(self):
        self.assertTrue(self.check(SENT + 20))

    def test_wrong_signature_is_rejected(self):
        self.assertFalse(self.check(SENT + 20, "0" * 64))

    def test_old_webhook_is_rejected(self):
        self.assertFalse(self.check(SENT + 3600))


if __name__ == "__main__":
    unittest.main()
