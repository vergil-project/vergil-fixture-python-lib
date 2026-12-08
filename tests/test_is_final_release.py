"""Tests for :func:`vergil_fixture_python_lib.is_final_release`."""

import pytest
from packaging.version import InvalidVersion

from vergil_fixture_python_lib import is_final_release


@pytest.mark.parametrize("version", ["1.0", "2.0.0", "v3.1"])
def test_is_final_release_accepts_a_final_release(version: str) -> None:
    assert is_final_release(version) is True


@pytest.mark.parametrize("version", ["1.0a1", "1.0rc2", "1.0.dev3", "1.0.post1"])
def test_is_final_release_refuses_a_pre_post_or_dev_release(version: str) -> None:
    assert is_final_release(version) is False


def test_is_final_release_refuses_an_invalid_version() -> None:
    with pytest.raises(InvalidVersion, match="banana"):
        is_final_release("banana")
