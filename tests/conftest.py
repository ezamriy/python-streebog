"""Common Pytest fixtures."""

import pytest

from .vectors import VECTORS_256


@pytest.fixture
def empty_hash_256() -> str:
    """Streebog-256 hash for an empty string."""
    return VECTORS_256[b""]


@pytest.fixture
def block_size() -> int:
    """Streebog algorithm block size."""
    return 64
