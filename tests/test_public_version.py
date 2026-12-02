"""Tests for :func:`vergil_fixture_python_lib.public_version`."""

import pytest
from packaging.version import InvalidVersion

from vergil_fixture_python_lib import public_version


@pytest.mark.parametrize(
    ("version", "expected"),
    [
        ("1.2.0+local.1", "1.2.0"),
        ("1!2.0a1+x", "1!2.0a1"),
        ("v1.2.3", "1.2.3"),
        ("1.2.0rc1", "1.2.0rc1"),
        ("1.2.0.post3+build.7", "1.2.0.post3"),
        ("1.2.0.dev4", "1.2.0.dev4"),
        ("2!1.0", "2!1.0"),
    ],
)
def test_public_version_drops_only_the_local_segment(version: str, expected: str) -> None:
    assert public_version(version) == expected


def test_public_version_refuses_an_invalid_version() -> None:
    with pytest.raises(InvalidVersion, match="banana"):
        public_version("banana")
