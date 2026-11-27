"""Entry program for the news-image-20261127 bounty.

Copies the pre-rendered entry.png beside this file into the output
directory, byte for byte, so both grading runs write identical bytes.
The image is checked for a valid PNG signature first, so a corrupted
or missing file fails loudly instead of producing a silent bad output.
Python 3.13, standard library only: no network, no extra packages.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        head = fh.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        print("entry.png is not a valid PNG file", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
