"""Tests for the new() factory function."""

import pytest

from streebog import DIGEST_SIZE_256, DIGEST_SIZE_512, Streebog, new

from .vectors import VECTORS_256, VECTORS_512

STREEBOG_256_ALIASES = [
    "streebog256",
    "streebog-256",
    "gost3411-2012-256",
    "Streebog256",
    "Streebog-256",
    "Gost3411-2012-256",
]

STREEBOG_512_ALIASES = [
    "streebog512",
    "streebog-512",
    "gost3411-2012-512",
    "Streebog512",
    "Streebog-512",
    "Gost3411-2012-512",
]


@pytest.mark.parametrize("name", STREEBOG_256_ALIASES)
def test_new_256_aliases(name: str) -> None:
    """new() should create correct hasher for Streebog-256 aliases."""
    h = new(name)
    assert isinstance(h, Streebog)
    assert h.digest_size == DIGEST_SIZE_256 // 8
    assert h.name == "streebog256"


@pytest.mark.parametrize("name", STREEBOG_512_ALIASES)
def test_new_512_aliases(name: str) -> None:
    """new() should create correct hasher for Streebog-512 aliases."""
    h = new(name)
    assert isinstance(h, Streebog)
    assert h.digest_size == DIGEST_SIZE_512 // 8
    assert h.name == "streebog512"


@pytest.mark.parametrize("name", ["md5", "sha256", "gost"])
def test_new_unknown_algorithm(name: str) -> None:
    """new() should raise exception for unknown algorithm."""
    with pytest.raises(ValueError, match="unknown hash algorithm"):
        new(name)


@pytest.mark.parametrize(
    ("data", "hexdigest"),
    [(b"test", VECTORS_256[b"test"]), (b"", VECTORS_256[b""])],
)
def test_new_256_data(data: bytes, hexdigest: str) -> None:
    """new() should update hasher with data for Streebog-256."""
    assert new("streebog256", data).hexdigest() == hexdigest


@pytest.mark.parametrize(
    ("data", "hexdigest"),
    [(b"test", VECTORS_512[b"test"]), (b"", VECTORS_512[b""])],
)
def test_new_512_data(data: bytes, hexdigest: str) -> None:
    """new() should update hasher with data for Streebog-512."""
    assert new("streebog512", data).hexdigest() == hexdigest
