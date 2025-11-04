"""Simple CLI for demoing the timer."""
import argparse
import time
from .core import Timer


def main() -> None:
    parser = argparse.ArgumentParser(prog="timer")
    parser.add_argument("--sleep", type=float, default=0.1, help="sleep seconds to demo")
    args = parser.parse_args()

    with Timer() as t:
        time.sleep(args.sleep)

    print(f"Elapsed: {t.elapsed:.6f}s")
