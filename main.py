#!/usr/bin/env python3
"""Entrypoint for the news-image-20261129 round-1 entry.

The graded program is stdlib-only: it takes the pre-rendered entry.png
(produced by draw_page.py at build time) and places an identical copy at
/output/entry.png. Pillow is not available in the grading environment,
so this file imports nothing beyond the standard library. The copy is
verified byte-for-byte before the program exits.
"""
import hashlib
import pathlib
import shutil
import sys

SOURCE_NAME = "entry.png"
DEST_DIR = pathlib.Path("/output")


def digest(path):
    """SHA-256 of a file, streamed in 64 KiB blocks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(65536)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def place_entry():
    here = pathlib.Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    target = DEST_DIR / SOURCE_NAME
    shutil.copyfile(source, target)
    before, after = digest(source), digest(target)
    if before != after:
        print("copy mismatch: source and target differ", file=sys.stderr)
        raise SystemExit(1)
    print(f"{SOURCE_NAME} -> {target} sha256 {after}")


if __name__ == "__main__":
    place_entry()
