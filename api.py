"""Public identity API surface."""

from shared.common.logging_utils import get_logger

log = get_logger(__name__)


def create_session(user_id: str, scopes: list[str]) -> dict:
    log.info("creating session for %s", user_id)
    return {"user_id": user_id, "scopes": scopes, "refresh": True}


def revoke_session(session_id: str) -> bool:
    log.info("revoking session %s", session_id)
    return True
