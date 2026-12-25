"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import committag


def test_version_is_set() -> None:
    assert committag.__version__
