#!/usr/bin/env python3
"""news-image-20261127 entry program.

Copies the pre-rendered entry.png sitting beside this file into the
output directory ($MAKEFUN_OUTPUT_DIR, default /output) as entry.png.

Standard library only — no Pillow — so it runs in a bare grader
environment. The image itself is rendered ahead of time by draw.py;
this program just copies it and then verifies the copy byte-for-byte
in size and by its PNG signature.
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

    # Verify the copy: same size as the source, and a real PNG header.
    try:
        src_size = os.path.getsize(src)
        dst_size = os.path.getsize(dst)
        with open(dst, "rb") as fh:
            header = fh.read(len(PNG_SIGNATURE))
    except OSError as exc:
        return fail("cannot check output %s: %s" % (dst, exc))

    if dst_size == 0 or dst_size != src_size:
        return fail("output size mismatch: %s is %d bytes, expected %d"
                    % (dst, dst_size, src_size))
    if header != PNG_SIGNATURE:
        return fail("output %s is not a PNG file" % dst)

    print("wrote %s (%d bytes, PNG verified)" % (dst, dst_size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
