"""In-process event bus."""

from collections import defaultdict


class EventBus:
    def __init__(self):
        self._topics = defaultdict(list)

    def subscribe(self, topic, handler):
        self._topics[topic].append(handler)

    def publish(self, topic, payload):
        for handler in list(self._topics[topic]):
            handler(payload)
