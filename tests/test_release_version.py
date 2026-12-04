"""Tests for :func:`vergil_fixture_python_lib.release_version`."""

import pytest
from packaging.version import InvalidVersion

from vergil_fixture_python_lib import release_version


@pytest.mark.parametrize(
    ("version", "expected"),
    [
        ("1.2.3", (1, 2, 3)),
        ("0.1.5", (0, 1, 5)),
        ("v1.10.12rc1", (1, 10, 12)),
        ("1.2", (1, 2)),
        ("3", (3,)),
        ("1!2.0", (2, 0)),
        ("4.7.9.1", (4, 7, 9, 1)),
        ("4.7.2.post2+local.1", (4, 7, 2)),
    ],
)
def test_release_version_reads_the_release_numbers(version: str, expected: tuple[int, ...]) -> None:
    assert release_version(version) == expected


def test_release_version_refuses_an_invalid_version() -> None:
    with pytest.raises(InvalidVersion, match="banana"):
        release_version("banana")
