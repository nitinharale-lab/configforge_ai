from __future__ import annotations

import time
from contextlib import contextmanager


@contextmanager
def stage_timer():
    start = time.perf_counter()
    payload = {"latency_ms": 0}
    try:
        yield payload
    finally:
        payload["latency_ms"] = int((time.perf_counter() - start) * 1000)
