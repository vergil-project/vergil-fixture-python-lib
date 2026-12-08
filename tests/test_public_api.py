"""The package's public API is exactly what ``__all__`` names."""

import vergil_fixture_python_lib


def test_public_api_names() -> None:
    assert sorted(vergil_fixture_python_lib.__all__) == [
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


def test_public_api_names_resolve() -> None:
    for name in vergil_fixture_python_lib.__all__:
        assert callable(getattr(vergil_fixture_python_lib, name))
