"""Read the release numbers of a version string."""

from packaging.version import Version


def release_version(version: str) -> tuple[int, ...]:
    """Return the release numbers of PEP 440 version *version*.

    The release numbers are the dot-separated numbers after any epoch and
    leading ``v``, with whatever follows them dropped: ``1.2.3``, ``v1.2.3rc1``
    and ``1!1.2.3`` give ``(1, 2, 3)``, and ``1!2.0`` gives ``(2, 0)``.

    Raises:
        packaging.version.InvalidVersion: *version* is not a PEP 440 version.
    """
    return Version(version).release
