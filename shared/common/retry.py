"""A small retry decorator shared across services."""

import time
from functools import wraps


def retry(times: int = 3, delay: float = 0.5):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:  # noqa: BLE001 - intentional broad retry
                    last_error = exc
                    time.sleep(delay)
            raise last_error

        return wrapper

    return decorator
