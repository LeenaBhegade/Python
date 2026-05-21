"""
Pendo Track Event utility for server-side event tracking.
Sends track events to Pendo via HTTP POST.
"""
import time

PENDO_DATA_HOST = "data.pendo-dev.pendo-dev.com"
PENDO_TRACK_URL = "https://{}/data/track".format(PENDO_DATA_HOST)
PENDO_INTEGRATION_KEY = "171f34bc-1d91-4034-859e-2076c57cfa30"


def track(event_name, properties=None, visitor_id="system", account_id="system"):
    """
    Send a track event to Pendo.

    :param event_name: Descriptive event name
    :param properties: Optional dict of event properties
    :param visitor_id: Unique user identifier
    :param account_id: Unique account identifier
    """
    try:
        import requests
        payload = {
            "type": "track",
            "event": event_name,
            "visitorId": visitor_id,
            "accountId": account_id,
            "timestamp": int(time.time() * 1000),
            "properties": properties or {}
        }
        headers = {
            "Content-Type": "application/json",
            "x-pendo-integration-key": PENDO_INTEGRATION_KEY
        }
        requests.post(PENDO_TRACK_URL, json=payload, headers=headers, timeout=5)
    except Exception:
        pass
