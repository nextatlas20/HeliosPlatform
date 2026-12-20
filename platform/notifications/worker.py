"""Notification dispatch worker."""

from shared.common.logging_utils import get_logger
from shared.common.retry import retry

log = get_logger(__name__)


@retry(times=3, delay=0.2)
def deliver(channel: str, recipient: str, body: str) -> bool:
    log.info("delivering %s message to %s", channel, recipient)
    return bool(body)
