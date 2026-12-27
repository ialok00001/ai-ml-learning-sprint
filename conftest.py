"""Test setup for the whole repository.

- A test that reaches a `raise NotImplementedError` stub is reported as skipped,
  so "skipped" means "still to do" and "failed" means "written, but wrong".
- Each day has its own `src` (or `app`) package. Before a day's tests are
  imported, that day is put first on sys.path and other days' copies are dropped.
"""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent


def pytest_collectstart(collector):
    if not isinstance(collector, pytest.Module):
        return
    relative = collector.path.relative_to(ROOT)
    if not relative.parts[0].startswith("day-"):
        return
    day_dir = str(ROOT / relative.parts[0])
    for name in list(sys.modules):
        if name.split(".")[0] in {"src", "app"}:
            del sys.modules[name]
    sys.path[:] = [day_dir] + [p for p in sys.path if p != day_dir]


@pytest.hookimpl(wrapper=True)
def pytest_runtest_call(item):
    try:
        return (yield)
    except NotImplementedError as error:
        pytest.skip(f"TODO: {error}")
