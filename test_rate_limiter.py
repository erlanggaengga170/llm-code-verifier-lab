"""Deterministic pytest verifier suite for RateLimiter."""

import pytest
from rate_limiter import RateLimiter


class FakeClock:
    def __init__(self, start: float = 0.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


def test_allows_up_to_max_calls_within_window():
    clock = FakeClock(100.0)
    limiter = RateLimiter(max_calls=3, window_sec=10.0, clock=clock)

    assert limiter.allow() is True
    assert limiter.allow() is True
    assert limiter.allow() is True
    assert limiter.allow() is False


def test_exact_window_boundary_recovers_slot():
    clock = FakeClock(0.0)
    limiter = RateLimiter(max_calls=2, window_sec=5.0, clock=clock)

    assert limiter.allow() is True   # t = 0.0
    clock.advance(2.0)
    assert limiter.allow() is True   # t = 2.0
    clock.advance(2.99)
    assert limiter.allow() is False  # t = 4.99 (still inside window)
    clock.advance(0.01)
    assert limiter.allow() is True   # t = 5.00 (t=0.0 expired)


def test_rejects_invalid_constructor_args():
    with pytest.raises(ValueError):
        RateLimiter(max_calls=0, window_sec=1.0)
    with pytest.raises(ValueError):
        RateLimiter(max_calls=2, window_sec=-5.0)
