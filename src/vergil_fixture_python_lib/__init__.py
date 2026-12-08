"""Vergil test fixture: a small Python library with no users.

Each public function lives in a module of its own name and is re-exported
here, so adding one means one new module, one import and one ``__all__``
entry.
"""

from vergil_fixture_python_lib.base_version import base_version
from vergil_fixture_python_lib.compare_versions import compare_versions
from vergil_fixture_python_lib.epoch_version import epoch_version
from vergil_fixture_python_lib.greet import greet
from vergil_fixture_python_lib.is_devrelease import is_devrelease
from vergil_fixture_python_lib.is_final_release import is_final_release
from vergil_fixture_python_lib.is_postrelease import is_postrelease
from vergil_fixture_python_lib.is_prerelease import is_prerelease
from vergil_fixture_python_lib.latest_version import latest_version
from vergil_fixture_python_lib.local_version import local_version
from vergil_fixture_python_lib.major_version import major_version
from vergil_fixture_python_lib.micro_version import micro_version
from vergil_fixture_python_lib.minor_version import minor_version
from vergil_fixture_python_lib.public_version import public_version
from vergil_fixture_python_lib.release_version import release_version
from vergil_fixture_python_lib.render_table import render_table

__all__ = [
    "base_version",
    "compare_versions",
    "epoch_version",
    "greet",
    "is_devrelease",
    "is_final_release",
    "is_postrelease",
    "is_prerelease",
    "latest_version",
    "local_version",
    "major_version",
    "micro_version",
    "minor_version",
    "public_version",
    "release_version",
    "render_table",
]
