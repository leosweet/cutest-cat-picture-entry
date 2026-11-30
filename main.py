#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — stdlib-only entry point.

The sandbox runs with the Python standard library only (no Pillow), so
this program does not draw anything. It copies the already-committed
``entry.png`` (the 1024x1024 cat picture, shipped in this repository
next to this file) to ``$MAKEFUN_OUTPUT_DIR/entry.png``
(default ``/output``).

makefun anchor d7677262f73cfa7420de9896420da4318b40c9b1 round 34416383
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(SRC):
        print("error: entry.png not found next to main.py:", SRC, file=sys.stderr)
        return 1
    expected = os.path.getsize(SRC)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, dst)
    actual = os.path.getsize(dst)
    if actual != expected:
        print(
            "error: copied entry.png is %d bytes, expected %d bytes"
            % (actual, expected),
            file=sys.stderr,
        )
        return 1
    print("wrote %s (%d bytes)" % (dst, actual))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
