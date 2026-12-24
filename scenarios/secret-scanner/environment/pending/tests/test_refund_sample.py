import json
import pathlib
import unittest

from webhooks.events import parse
from webhooks.verify import is_valid

SAMPLE = json.loads(pathlib.Path(__file__).with_name("samples").joinpath("refund_created.json").read_text())


class RefundSampleTest(unittest.TestCase):
    def test_signature_matches(self):
        sent = SAMPLE["timestamp"]
        self.assertTrue(is_valid(SAMPLE["signing_key"], sent, SAMPLE["body"], SAMPLE["signature"], sent + 5))

    def test_body_is_a_refund(self):
        kind, data = parse(SAMPLE["body"])
        self.assertEqual((kind, data["amount"]), ("refund.created", 4900))


if __name__ == "__main__":
    unittest.main()
