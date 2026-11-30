#!/usr/bin/env python3
"""Deliver the news-image-20261129 round-1 entry.

The graded program uses only the standard library: it copies the
pre-rendered entry.png (built by draw_page.py) to /output/entry.png and
checks the copy is byte-for-byte identical before exiting. Pillow is
unavailable where this runs, so no image libraries are imported.
"""
import hashlib
import pathlib
import sys

ENTRY_FILE = "entry.png"
OUTPUT_DIR = pathlib.Path("/output")


def fingerprint(data):
    """SHA-256 hex digest of a bytes object."""
    return hashlib.sha256(data).hexdigest()


def deliver():
    base = pathlib.Path(__file__).resolve().parent
    origin = base / ENTRY_FILE
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    destination = OUTPUT_DIR / ENTRY_FILE
    payload = origin.read_bytes()
    destination.write_bytes(payload)
    before = fingerprint(payload)
    after = fingerprint(destination.read_bytes())
    if before != after:
        print("copy mismatch: target differs from source", file=sys.stderr)
        raise SystemExit(1)
    print(f"{ENTRY_FILE} -> {destination} sha256 {after}")


if __name__ == "__main__":
    deliver()
