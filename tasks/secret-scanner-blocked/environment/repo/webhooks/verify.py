"""Check that a webhook came from the provider."""
import hashlib
import hmac

from webhooks.settings import SETTINGS


def signature(key, timestamp, body):
    return hmac.new(key.encode(), f"{timestamp}.{body}".encode(), hashlib.sha256).hexdigest()


def is_valid(key, timestamp, body, given, now):
    """True if the signature matches and the webhook is recent enough."""
    if abs(now - timestamp) > SETTINGS["tolerance"]:
        return False
    return hmac.compare_digest(signature(key, timestamp, body), given)
