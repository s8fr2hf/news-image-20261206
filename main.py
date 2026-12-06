#!/usr/bin/env python3
"""Copy the pre-rendered poster to the output path.

Pure standard library: the entry image is rendered at build time and
shipped in this repository as entry.png; this program only copies it
to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png when set).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DST = os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)


if __name__ == "__main__":
    main()
