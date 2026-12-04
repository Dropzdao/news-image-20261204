#!/usr/bin/env python3
"""Copy the pre-drawn news image to the harness output directory.

The entry image (entry.png, a 1024x1024 newspaper-style front page summing
up the world's news of Friday 4 December 2026) is stored in this repository
next to this script. This program copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), so the two
harness runs produce identical output.
"""

import os
import shutil
import sys

# Gate limits for this bounty: whole PNG, at most 1 MiB and 1024x1024 px.
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    """Copy entry.png to the output directory, validating it first."""
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"missing image: {src}", file=sys.stderr)
        return 1
    with open(src, "rb") as f:
        header = f.read(len(PNG_MAGIC))
    if header != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    if os.path.getsize(src) > MAX_BYTES:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
