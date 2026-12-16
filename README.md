# Linux System Observer

[![PyPI version](https://img.shields.io/pypi/v/linux-system-observer)](https://pypi.org/project/linux-system-observer/) [![Package checks](https://github.com/kimtanong/linux-system-observer/actions/workflows/package.yml/badge.svg?branch=main)](https://github.com/kimtanong/linux-system-observer/actions/workflows/package.yml)

[![Tests](https://github.com/kimtanong/linux-system-observer/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/kimtanong/linux-system-observer/actions/workflows/tests.yml)

A read-only Linux resource snapshot tool with threshold evaluation and machine-readable JSON output. No root privileges or third-party packages required.

## Install from PyPI

```sh
python -m pip install linux-system-observer
```

[Public PyPI distribution](https://pypi.org/project/linux-system-observer/) · Initial published version: 0.2.0.

## Try it in a minute

On Linux, run a local snapshot without root privileges:

```sh
linux-system-observe --path / --interval 1 --warn 85
```

Exit code 1 indicates a threshold was reached; it does not mean the tool failed. See the measurement limitations below.

## Install from source

On Linux, in a cloned repository and preferably in a virtual environment:

```sh
python -m pip install .
linux-system-observe --path / --interval 1 --warn 85
```

Download versioned distributions from [GitHub Releases](https://github.com/kimtanong/linux-system-observer/releases).

## Usage

Python 3.9+ on Linux.

```sh
python observer.py --path / --interval 1 --warn 85
python -m unittest -v
```

CPU activity uses the difference between two aggregate /proc/stat samples, excluding guest fields from the total to avoid double counting, and treating iowait as idle. It is an estimate, not a per-process or load-average measurement. Memory is estimated from MemTotal minus MemAvailable. Disk reports the filesystem containing the supplied path, using shutil.disk_usage. Container metrics may reflect host-wide rather than cgroup limits.

The warning threshold applies to all three rounded percentages; unavailable measurements are unknown, not zero. Exit status 0 = OK, 1 = threshold reached, 2 = unknown or invalid input. Designed for local diagnostic use and integration into custom scripts. No persistent service, telemetry upload or automatic remediation.

Malformed, duplicate, incorrectly scaled or out-of-range memory counters are reported as unknown, without discarding otherwise available CPU and disk measurements. See the live CI badges for test and package verification results.

## Tutorial

[Reading Linux resource usage without root privileges](docs/linux-resource-measurements.md)

## Contribute

Issues and focused pull requests welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

Maintainer: Kim Angelo Tanong (Kim Tanong) — https://kimangelotanong.pages.dev/

[MIT License](LICENSE).
