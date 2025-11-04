import time
from timer.core import Timer


def test_timer_context_manager():
    with Timer() as t:
        time.sleep(0.01)
    assert t.elapsed is not None
    assert t.elapsed >= 0
    assert t.elapsed < 1


def test_timer_start_stop():
    t = Timer()
    t.start_timer()
    time.sleep(0.001)
    elapsed = t.stop()
    assert elapsed is not None
    assert elapsed > 0
