# Copyright (c) 2026 Eugene Zamriy <eugene@zamriy.ru>
# SPDX-License-Identifier: BSD-2-Clause OR GPL-2.0-or-later

import ctypes
import ctypes.util
from types import TracebackType

_lib_path = ctypes.util.find_library("gost3411-2012")
if not _lib_path:
    raise RuntimeError("libgost3411-2012.so is not found")

_lib = ctypes.CDLL(_lib_path)

DIGEST_SIZE_256 = 256
"""Streebog-256 digest size."""

DIGEST_SIZE_512 = 512
"""Streebog-512 digest size."""

BLOCK_SIZE = 64
"""Streebog algorithm internal block size."""

__all__ = ["DIGEST_SIZE_256", "DIGEST_SIZE_512", "Streebog", "new"]


class Uint512Union(ctypes.Union):
    """Custom uint512_u typedef mapping used in C code."""

    _fields_ = [  # noqa: RUF012  # pyright: ignore[reportUnannotatedClassAttribute]
        ("QWORD", ctypes.c_ulonglong * 8),
    ]


class GOST34112012Context(ctypes.Structure):
    """Hash context - the GOST34112012Context C structure mapping."""

    _fields_ = [  # pyright: ignore[reportUnannotatedClassAttribute]
        ("buffer", ctypes.c_ubyte * BLOCK_SIZE),
        ("hash", Uint512Union),
        ("h", Uint512Union),
        ("N", Uint512Union),
        ("Sigma", Uint512Union),
        ("bufsize", ctypes.c_size_t),
        ("digest_size", ctypes.c_uint),
    ]


# Returns an initialized `GOST34112012Context` hash context of specified hash
# size `digest_size`.
#
# C function signature:
#   void GOST34112012Init(
#       GOST34112012Context *CTX, const unsigned int digest_size
#   );
_lib.GOST34112012Init.argtypes = [ctypes.POINTER(GOST34112012Context), ctypes.c_uint]
_lib.GOST34112012Init.restype = None

# Hashes some `data` of `len` bytes size. For the performance reasons it's
# recommended to set `len` to a multiple of `64`.
#
# C function signature:
#   void GOST34112012Update(
#       GOST34112012Context *CTX, const unsigned char *data, size_t len
#   );
_lib.GOST34112012Update.argtypes = [
    ctypes.POINTER(GOST34112012Context),
    ctypes.POINTER(ctypes.c_ubyte),
    ctypes.c_size_t,
]
_lib.GOST34112012Update.restype = None

# Finalizes the hashing process and saves a computed hash to a memory block
# pointed by `digest`.
#
# C function signature:
#   void GOST34112012Final(GOST34112012Context *CTX, unsigned char *digest);
_lib.GOST34112012Final.argtypes = [
    ctypes.POINTER(GOST34112012Context),
    ctypes.POINTER(ctypes.c_ubyte),
]
_lib.GOST34112012Final.restype = None

# Cleans up all internal data stored in the `GOST34112012Context` and the
# context itself. After this you should `free()` memory used by the context.
#
# C function signature:
#   void GOST34112012Cleanup(GOST34112012Context *CTX);
_lib.GOST34112012Cleanup.argtypes = [ctypes.POINTER(GOST34112012Context)]
_lib.GOST34112012Cleanup.restype = None


class Streebog:
    """GOST R 34.11-2012 (Streebog) hashing object."""

    def __init__(self, digest_size: int) -> None:
        """Initializes a new GOST R 34.11-2012 (Streebog) hashing object.

        Examples:
            Basic usage:
            >>> h = Streebog(DIGEST_SIZE_256)
            >>> h.update(b"The quick brown fox jumps over the lazy dog")
            >>> h.hexdigest()
            '3e7dea7f2384b6c5a3d0e24aaa29c05e89ddd762145030ec22c71a6db8b2c1f4'

            Context manager with automatic cleanup:
            >>> with Streebog(DIGEST_SIZE_256) as h:
            ...     h.update(b"")
            ...     print(h.hexdigest())
            3f539a213e97c802cc229d474c6aa32a825a360b2a933a949fd925208d9ce1bb
        """
        if digest_size not in (DIGEST_SIZE_256, DIGEST_SIZE_512):
            raise ValueError(
                f"digest_size must be {DIGEST_SIZE_256} or {DIGEST_SIZE_512}"
            )
        self._digest_size: int = digest_size
        self._digest_bytes: int = digest_size // 8
        self._finalized: bool = False
        self._cleaned_up: bool = False
        self._digest: bytes | None = None
        self._ctx: GOST34112012Context = GOST34112012Context()
        self._ctx_ptr: ctypes._Pointer[GOST34112012Context] = ctypes.pointer(self._ctx)  # pyright: ignore[reportPrivateUsage]
        _lib.GOST34112012Init(self._ctx_ptr, ctypes.c_uint(digest_size))

    def update(self, data: bytes | memoryview | bytearray) -> None:
        """Update this hashing object's state with the provided bytes.

        Args:
            data: Bytes to update the hash.
        """
        if self._cleaned_up:
            raise ValueError("can not update hash after cleaning it up")
        elif self._finalized:
            raise ValueError("can not update hash after finalization")
        elif not isinstance(data, (bytes, memoryview, bytearray)):  # pyright: ignore[reportUnnecessaryIsInstance]
            raise TypeError("data should be bytes")  # pyright: ignore[reportUnreachable]
        buffer = (ctypes.c_ubyte * len(data)).from_buffer_copy(data)
        _lib.GOST34112012Update(self._ctx_ptr, buffer, ctypes.c_size_t(len(data)))

    def digest(self) -> bytes:
        """Finalizes the hash and returns its binary digest.

        Returns:
            Binary (raw) hash digest.
        """
        if self._cleaned_up:
            raise ValueError("can not return hash digest after cleaning it up")
        elif not self._finalized:
            digest = (ctypes.c_ubyte * self._digest_bytes)()
            _lib.GOST34112012Final(
                self._ctx_ptr, ctypes.cast(digest, ctypes.POINTER(ctypes.c_ubyte))
            )
            self._finalized = True
            self._digest = bytes(digest)
        if self._digest is None:
            raise RuntimeError("finalized hash digest should not be empty")
        return self._digest

    def hexdigest(self) -> str:
        """Finalizes the hash and returns its hexadecimal digest."""
        return self.digest().hex()

    def cleanup(self) -> None:
        """Cleans up the hashing object's context.

        This method should be called after work with the hash is done.
        """
        if not self._cleaned_up:
            _lib.GOST34112012Cleanup(self._ctx_ptr)
            self._cleaned_up = True
            self._finalized = True

    @property
    def name(self) -> str:
        """Returns the name of the hashing algorithm."""
        return f"streebog{self._digest_size}"

    @property
    def block_size(self) -> int:
        """Internal block size of the hash algorithm in bytes."""
        return BLOCK_SIZE

    @property
    def digest_size(self) -> int:
        """Returns the hash digest size in bytes."""
        return self._digest_bytes

    def __enter__(self) -> "Streebog":  # noqa: PYI034
        """Enters the context manager protocol."""
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        """Exits the context manager protocol."""
        self.cleanup()
        return False

    def __del__(self) -> None:
        """Hash object's 'destructor' which calls .cleanup() if it's needed."""
        if hasattr(self, "_cleaned_up") and not self._cleaned_up:
            try:  # noqa: SIM105
                self.cleanup()
            except Exception:  # noqa: BLE001, S110
                pass


def new(name: str, data: bytes | None = None) -> Streebog:
    """Creates a new GOST R 34.11-2012 (Streebog) hashing object.

    Args:
        name: Hashing algorithm name. Accepted values:
            - 'streebog256', 'streebog-256', 'gost3411-2012-256'
            - 'streebog512', 'streebog-512', 'gost3411-2012-512'
        data: Optional initial data to hash.

    Returns:
        A StreeBog hashing object initialized with the specified digest size.

    Raises:
        ValueError: If the algorithm name is unknown.

    Example:
        >>> h = new("streebog256", b"Initial data")
        >>> h.hexdigest()
        '98feb6c24fec1ef85f240cf62ea602636cd9ff693cb5d7f30595224ada33f3bd'

        >>> h = new("streebog512", b"The quick brown fox jumps over the lazy dog")
        >>> h.hexdigest()
        'd2b793a0bb6cb5904828b5b6dcfb443bb8f33efc06ad09368878ae4cdc8245b97e60802469bed1e7c21a64ff0b179a6a1e0bb74d92965450a0adab69162c00fe'
    """
    hasher = None
    match name.lower():
        case "streebog256" | "streebog-256" | "gost3411-2012-256":
            hasher = Streebog(DIGEST_SIZE_256)
        case "streebog512" | "streebog-512" | "gost3411-2012-512":
            hasher = Streebog(DIGEST_SIZE_512)
        case _:
            raise ValueError(f"unknown hash algorithm: {name}")
    if data is not None:
        hasher.update(data)
    return hasher
