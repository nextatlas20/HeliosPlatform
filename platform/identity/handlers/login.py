"""Login request handler."""

from platform.identity.api import create_session


def handle_login(payload: dict) -> dict:
    user_id = payload["user_id"]
    scopes = payload.get("scopes", ["profile"])
    return create_session(user_id, scopes)
