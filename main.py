#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 submission (account 79).

What this program does, in one sentence: it hands the grader the
finished newspaper picture, ``entry.png``, which ships in this same
directory.

The picture itself is pre-rendered (1024x1024, a one-page newspaper
summarising Friday 4 December 2026 in 42 stories: 15 illustrated
heroes plus 27 stories in brief, a world map with numbered pins, a
numbers strip and a UTC timeline). This script draws nothing; it only
delivers the file, so the run is deterministic — the bytes the grader
receives are exactly the bytes in this repository.

Only the standard library is used. Nothing is written inside the
repository: the copy lands in ``$MAKEFUN_OUTPUT_DIR`` when that
variable is set, and otherwise in a scratch directory under the
system temporary directory.
"""

import hashlib
import os
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
FALLBACK_DIR_NAME = "news-image-20261204-acct079-out"


def repo_dir() -> Path:
    """Directory holding this script (and therefore entry.png)."""
    return Path(__file__).resolve().parent


def destination_dir() -> Path:
    """Where the grader wants the output image."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(os.environ.get("TMPDIR", "/tmp")) / FALLBACK_DIR_NAME


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run() -> int:
    source = repo_dir() / IMAGE_NAME
    if not source.is_file():
        print("error: %s not found beside main.py" % IMAGE_NAME, file=sys.stderr)
        return 1

    target_dir = destination_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / IMAGE_NAME

    with source.open("rb") as src, target.open("wb") as dst:
        while True:
            block = src.read(1 << 20)
            if not block:
                break
            dst.write(block)

    if sha256_of(source) != sha256_of(target):
        print("error: copied file does not match the source", file=sys.stderr)
        return 1

    print("sha256: %s" % sha256_of(target))
    print("wrote %s (%d bytes) to %s" % (IMAGE_NAME, target.stat().st_size, target))
    return 0


if __name__ == "__main__":
    sys.exit(run())
