"""Process lifecycle helpers."""

import signal
import threading


class Runtime:
    def __init__(self):
        self._stop = threading.Event()

    def install_signal_handlers(self):
        for sig in (signal.SIGINT, signal.SIGTERM):
            signal.signal(sig, lambda *_: self._stop.set())

    def run_forever(self):
        self._stop.wait()

    def stop(self):
        self._stop.set()
