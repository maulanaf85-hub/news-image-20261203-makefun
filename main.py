#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261203 (Python 3.13, stdlib only).

Copies the front-page image beside this file to the grader's output
directory as entry.png. The image itself was drawn by draw.py (Pillow,
run once by the authoring agent on its own machine); this program needs
no network, no third-party packages and no randomness, so both grader
runs write the same bytes.

Run locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """Width and height from a PNG IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The grader runs this program twice and requires identical bytes both
    # times; copying a fixed file guarantees that, but verify it anyway.
    import hashlib

    def _sha(path):
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            h.update(fh.read())
        return h.hexdigest()

    if _sha(src) != _sha(dst):
        print("main.py: copy mismatch between entry.png and output", file=sys.stderr)
        return 1
    size = os.path.getsize(dst)
    dims = png_size(dst)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    if dims is None:
        problems.append("entry.png is not a PNG")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(f"entry.png is {dims[0]}x{dims[1]} (max 1024x1024)")
    if problems:
        for line in problems:
            print(f"main.py: gate refuses the image: {line}", file=sys.stderr)
        return 1
    print(f"main.py: copied entry.png ({size} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
