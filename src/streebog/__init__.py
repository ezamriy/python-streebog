# Copyright (c) 2026 Eugene Zamriy <eugene@zamriy.ru>
# SPDX-License-Identifier: BSD-2-Clause OR GPL-2.0-or-later

"""Python ctypes wrapper for GOST R 34.11-2012 (RFC 6986) hash function.

Uses the streebog C library by Alexey Degtyarev.

References:
    * streebog: https://github.com/adegtyarev/streebog
"""

import importlib.metadata

try:
    __version__ = importlib.metadata.version("streebog")
except importlib.metadata.PackageNotFoundError:
    __version__ = "0.0.0-dev"

from ._streebog import DIGEST_SIZE_256, DIGEST_SIZE_512, Streebog, new

__all__ = ["DIGEST_SIZE_256", "DIGEST_SIZE_512", "Streebog", "new"]
