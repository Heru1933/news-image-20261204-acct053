#!/usr/bin/env python3
"""news-image-20261204 entrypoint (acct053).

The deliverable is a single pre-rendered 1024x1024 newspaper image,
``entry.png``, shipped next to this script. Running this file places an
exact byte copy of that image where the grader looks for it and exits 0.

Where the copy goes: ``$MAKEFUN_OUTPUT_DIR`` when that variable is set,
otherwise ``$TMPDIR/news-image-20261204-acct053`` (a folder outside this
repository, so the repo itself is never written to at run time).

Standard library only — no third-party imports, no network, no fonts.
"""

import hashlib
import os
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def _repo_dir():
    return Path(__file__).resolve().parent


def _dest_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return Path(wanted)
    base = os.environ.get("TMPDIR", "/tmp")
    return Path(base) / "news-image-20261204-acct053"


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run():
    source = _repo_dir() / IMAGE_NAME
    if not source.is_file():
        print("error: %s not found beside main.py" % IMAGE_NAME, file=sys.stderr)
        return 1
    target_dir = _dest_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / IMAGE_NAME
    data = source.read_bytes()
    if data[:8] != PNG_MAGIC:
        print("error: %s is not a PNG image" % IMAGE_NAME, file=sys.stderr)
        return 1
    target.write_bytes(data)
    if _sha256(target) != _sha256(source):
        print("error: copied image differs from source", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes) to %s" % (IMAGE_NAME, len(data), target))
    return 0


if __name__ == "__main__":
    sys.exit(run())
