#!/usr/bin/env python3
"""news-image-20261127-b: copy entry.png to the grader output directory.

Stdlib only. Deterministic: same bytes in, same bytes out, every run.
"""
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(src, "rb") as f:
        expected = f.read()
    with open(dst, "rb") as f:
        actual = f.read()
    if actual != expected:
        print("error: output differs from entry.png", file=sys.stderr)
        return 1
    if not actual.startswith(PNG_MAGIC):
        print("error: output is not a PNG", file=sys.stderr)
        return 1
    print("wrote %d bytes to %s" % (len(actual), dst))
    return 0


if __name__ == "__main__":
    sys.exit(main())
