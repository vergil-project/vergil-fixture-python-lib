"""Strip a version string down to its public part."""

from packaging.version import Version


def public_version(version: str) -> str:
    """Return the public part of PEP 440 version *version*.

    The public part drops only the local segment: the epoch, release,
    pre-release, post-release and development segments are kept, and any
    leading ``v`` is dropped. ``1.2.0+local.1`` gives ``1.2.0``, ``1!2.0a1+x``
    gives ``1!2.0a1`` and ``v1.2.3`` gives ``1.2.3``.

    Raises:
        packaging.version.InvalidVersion: *version* is not a PEP 440 version.
    """
    return Version(version).public
