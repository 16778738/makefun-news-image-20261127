#!/usr/bin/env python3
"""news-image-20261127: copy the pre-rendered entry.png beside this
file into the make.fun output directory.

Standard library only (os, shutil, sys). No network, no Pillow,
no timestamps: the image is rendered ahead of time by draw.py, so
every run copies exactly the same bytes.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: %s" % message, file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    if not os.path.isfile(src):
        return fail("entry.png not found beside main.py: %s" % src)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output dir %s: %s" % (out_dir, exc))
    dst = os.path.join(out_dir, "entry.png")
    try:
        shutil.copyfile(src, dst)
        os.chmod(dst, 0o644)
    except OSError as exc:
        return fail("cannot write %s: %s" % (dst, exc))
    # post-copy checks: the output must be a complete copy of the
    # source, not a truncated or empty file, and a real PNG.
    try:
        src_size = os.path.getsize(src)
        dst_size = os.path.getsize(dst)
        with open(dst, "rb") as fh:
            header = fh.read(len(PNG_SIGNATURE))
    except OSError as exc:
        return fail("cannot stat output %s: %s" % (dst, exc))
    if dst_size == 0 or dst_size != src_size:
        return fail("output size mismatch: %s is %d bytes, expected %d"
                    % (dst, dst_size, src_size))
    if header != PNG_SIGNATURE:
        return fail("output %s is not a PNG file" % dst)
    print("wrote %s (%d bytes, PNG verified)" % (dst, dst_size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
