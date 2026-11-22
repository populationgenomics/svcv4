"""The installed distribution, as a caller of the package finds it."""

from __future__ import annotations

import importlib.resources


def test_the_package_declares_its_inline_types() -> None:
    assert importlib.resources.files('svcv4').joinpath('py.typed').is_file()
