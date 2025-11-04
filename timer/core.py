import time
from typing import Optional

class Timer:
    """A tiny timer utility that can be used as a context manager or manually started/stopped.

    Usage:
        with Timer() as t:
            do_work()
        print(t.elapsed)

        t = Timer(); t.start_timer(); ...; t.stop(); print(t.elapsed)
    """

    def __init__(self) -> None:
        self.start: Optional[float] = None
        self.end: Optional[float] = None
        self.elapsed: Optional[float] = None

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.end = time.perf_counter()
        self.elapsed = self.end - self.start

    def start_timer(self) -> None:
        """Start or restart the timer."""
        self.start = time.perf_counter()
        self.end = None
        self.elapsed = None

    def stop(self) -> float:
        """Stop the timer and return elapsed seconds.

        Raises:
            RuntimeError: if the timer was not started.
        """
        if self.start is None:
            raise RuntimeError("Timer has not been started")
        self.end = time.perf_counter()
        self.elapsed = self.end - self.start
        return self.elapsed

    def seconds(self) -> Optional[float]:
        """Return the measured elapsed seconds, or None if not available."""
        return self.elapsed

    def setStart(self, start_time: float) -> None:
        """Set the start time of the timer."""
        self.start = start_time
        return self
    
    def setEnd(self, end_time: float) -> None:
        """Set the end time of the timer."""
        self.end = end_time
        if self.start is not None:
            self.elapsed = self.end - self.start
        return self

    def elapsed(self) -> Optional[float]:
        """Return the elapsed time in seconds."""
        self.elapsed = self.end - self.start
        return self.elapsed

    def diff(self) -> Optional[float]:
        """Return the difference between end and start times."""
        if self.start is not None and self.end is not None:
            return self.end - self.start
        return None
    
    def __toString(self) -> 'Timer':
        """Return the time instance itself."""
        str = ""
        if years := self.elapsed // 31536000:
            str += f"{int(years)}y "
        if months := self.elapsed // 2592000:
            str += f"{int(months)}mo "
        if weeks := self.elapsed // 604800:
            str += f"{int(weeks)}w "
        if days := self.elapsed // 86400:
            str += f"{int(days)}d "
        if hours := self.elapsed // 3600:
            str += f"{int(hours)}h "
        if minutes := (self.elapsed % 3600) // 60:
            str += f"{int(minutes)}m "
        if seconds := self.elapsed % 60:
            str += f"{seconds:.6f}s"
            
        return str.strip()