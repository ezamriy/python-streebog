"""Tests for compatibility with hashlib APIs."""

import hashlib
from functools import partial
from pathlib import Path

import pytest

from streebog import new

from .vectors import LONG_TEXT, VECTORS_256, VECTORS_512


@pytest.mark.parametrize(
    ("name", "expected"),
    [("streebog256", VECTORS_256[LONG_TEXT]), ("streebog512", VECTORS_512[LONG_TEXT])],
)
def test_hashlib_file_digest(tmp_path: Path, name: str, expected: str) -> None:
    """Streebog should work with hashlib.file_digest."""
    input_file = tmp_path / "test-file.txt"
    input_file.write_text(LONG_TEXT)
    with input_file.open("rb") as fd:
        digest = hashlib.file_digest(fd, partial(new, name))  # pyright: ignore[reportArgumentType]
        assert digest.hexdigest() == expected
