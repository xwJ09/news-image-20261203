#!/usr/bin/env python3
"""news-image-20261203 entrypoint (Python 3.13, standard library only).

Copies the repository's entry.png to /output/entry.png. The image itself is
drawn by draw_image.py (PIL, build time); this program only copies bytes, so
two runs always write identical output. Outside the grader's container,
MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(OUT, "entry.png")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, DST)
print("copied", SRC, "->", DST, os.path.getsize(DST), "bytes", file=sys.stderr)
