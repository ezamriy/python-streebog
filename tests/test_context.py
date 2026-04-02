"""Tests for the Streebog context manager."""

import pytest

from streebog import DIGEST_SIZE_256, DIGEST_SIZE_512, Streebog


def test_context_manager_returns_self() -> None:
    """Streebog.__enter__ should return self."""
    with Streebog(DIGEST_SIZE_512) as h:
        assert isinstance(h, Streebog)


def test_context_manager_cleanup(empty_hash_256: str) -> None:
    """Streebog.__exit__ should clean up hasher."""
    digest = ""
    with Streebog(DIGEST_SIZE_256) as h:
        h.update(b"")
        digest = h.hexdigest()
        assert digest == empty_hash_256
    assert digest == empty_hash_256
    with pytest.raises(ValueError, match="can not update hash after cleaning it up"):
        h.update(b"more")
