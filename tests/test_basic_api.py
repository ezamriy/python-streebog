"""Tests for the Streebog basic APIs."""

import pytest

from streebog import DIGEST_SIZE_256, DIGEST_SIZE_512, Streebog


def test_init_fails_on_invalid_digest_size() -> None:
    """Streebog.__init__ should fail on invalid digest size."""
    with pytest.raises(ValueError, match="digest_size must be"):
        Streebog(132)


@pytest.mark.parametrize("digest_size", [DIGEST_SIZE_256, DIGEST_SIZE_512])
def test_block_size(digest_size: int, block_size: int) -> None:
    """Streebog.block_size should be 64."""
    assert Streebog(digest_size).block_size == block_size


@pytest.mark.parametrize("data", [10, "string", True])
def test_update_fails_on_non_bytes(data: int | str | bool) -> None:  # noqa: FBT001
    """Streebog.update should fail on non-byte data."""
    with pytest.raises(TypeError, match="data should be bytes"):
        Streebog(DIGEST_SIZE_256).update(data)  # pyright: ignore[reportArgumentType]


def test_update_fails_after_cleanup() -> None:
    """Streebog.update should fail if hasher is cleaned up."""
    h = Streebog(DIGEST_SIZE_512)
    h.update(b"test")
    h.cleanup()
    h._cleaned_up = False  # noqa: SLF001  # pyright: ignore[reportPrivateUsage]
    with pytest.raises(ValueError, match="can not update hash after finalization"):
        h.update(b"")


def test_digest_fails_after_cleanup() -> None:
    """Streebog.digest should fail if hasher is cleaned up."""
    h = Streebog(DIGEST_SIZE_256)
    h.update(b"test")
    h.cleanup()
    with pytest.raises(
        ValueError, match="can not return hash digest after cleaning it up"
    ):
        h.digest()
