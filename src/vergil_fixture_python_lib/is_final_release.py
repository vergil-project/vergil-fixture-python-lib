"""Tell whether a version string is a final release."""

from packaging.version import Version


def is_final_release(version: str) -> bool:
    """Return whether *version* is a PEP 440 final release.

    ``1.0``, ``2.0.0`` and ``v3.1`` are final releases; the pre-releases
    ``1.0a1``, ``1.0rc2`` and ``1.0.dev3`` and the post-release ``1.0.post1``
    are not.

    Raises:
        packaging.version.InvalidVersion: *version* is not a PEP 440 version.
    """
    v = Version(version)
    return not (v.is_prerelease or v.is_postrelease)
