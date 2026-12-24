"""Unpack webhook bodies."""
import json

from webhooks.settings import SETTINGS


def parse(body):
    """Return (event type, data), or None for events we don't act on."""
    event = json.loads(body)
    if event["type"] not in SETTINGS["events"]:
        return None
    return event["type"], event["data"]
