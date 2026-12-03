"""Deterministic sliding-window rate limiter designed for RL/eval verification."""

from collections import deque
import time
from typing import Callable


class RateLimiter:
    """Sliding-window rate limiter with injectable monotonic clock."""

    def __init__(
        self,
        max_calls: int,
        window_sec: float,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        if max_calls <= 0:
            raise ValueError("max_calls must be a positive integer")
        if window_sec <= 0:
            raise ValueError("window_sec must be greater than zero")

        self.max_calls = max_calls
        self.window_sec = window_sec
        self._clock = clock
        self._calls: deque[float] = deque()

    def allow(self) -> bool:
        """Return True if a call is allowed at the current timestamp, else False."""
        now = self._clock()
        while self._calls and (now - self._calls[0]) >= self.window_sec:
            self._calls.popleft()

        if len(self._calls) < self.max_calls:
            self._calls.append(now)
            return True
        return False
