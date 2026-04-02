# python-streebog

Python ctypes wrapper for the GOST R 34.11-2012 (RFC 6986) hash function.
Internally, it uses the [streebog](https://github.com/adegtyarev/streebog) C
library developed by Alexey Degtyarev.

## Prerequisites

To use this Python module, you need to install the
[streebog](https://github.com/adegtyarev/streebog) shared library on your
system. You can do this in two ways:

1. Install pre-built RPM packages from my OBS repository. See the
   [README.md](https://github.com/r3xdw-rpms/gost3411-2012/blob/master/README.md)
   in the corresponding repository (Gitverse mirror:
   [README.md](https://gitverse.ru/r3xdw-rpms/gost3411-2012/content/master/README.md))
   for detailed instructions.
2. Build and install the library manually. The upstream project's build scripts
   do not support this out of the box, but you can find the required patches in
   [my fork](https://github.com/adegtyarev/streebog/compare/master...ezamriy:streebog:ez-add-shared-lib).

## Installation

Use the following commands to install `python-streebog` using `pip`:

```shell
# From Github mirror:
$ pip install git+https://github.com/ezamriy/python-streebog.git@0.1.0

# From Gitverse mirror:
$ pip install git+https://gitverse.ru/ezamriy/python-streebog.git@0.1.0
```

## Usage

See the `tests` directory for usage examples.

## License

This project is dual-licensed. You may choose to use it under either:

* [BSD 2-Clause](LICENSE), OR
* [GNU General Public License v2.0 or later](LICENSE.GPL2),

at your option.

`SPDX-License-Identifier: BSD-2-Clause OR GPL-2.0-or-later`

`python-streebog` uses [streebog](https://github.com/adegtyarev/streebog)
by Alexey Degtyarev, which is licensed under the same dual terms. See its
repository for details.

## Authors

* [Eugene Zamriy](mailto:eugene@zamriy.ru)
