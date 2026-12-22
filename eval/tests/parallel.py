"""Run the same tests as `python3 -m unittest discover eval/tests`, spread over the CPU cores.

Each worker is a process of its own, since some tests change the environment. Run: python3 eval/tests/parallel.py
"""
import sys
import time
import unittest
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def names(suite):
    """The id of every test in a suite."""
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from names(item)
        else:
            yield item.id()


def run(name):
    """Run one test: how many ran, and the trace of each failure."""
    result = unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromName(name).run(result)
    traces = [trace for _, trace in result.failures + result.errors]
    traces += ["passed, though it is marked as an expected failure" for _ in result.unexpectedSuccesses]
    return result.testsRun, traces


def main():
    start = time.monotonic()
    tests = list(names(unittest.defaultTestLoader.discover(str(HERE))))
    ran, failed = 0, 0
    with ProcessPoolExecutor() as pool:
        for name, (count, traces) in zip(tests, pool.map(run, tests)):
            ran += count
            failed += bool(traces)
            for trace in traces:
                print(f"FAIL: {name}\n{trace}")
    print(f"Ran {ran} of {len(tests)} tests in {time.monotonic() - start:.1f}s, {failed} failed")
    return 1 if failed or not tests or ran != len(tests) else 0


if __name__ == "__main__":
    sys.exit(main())
