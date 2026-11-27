"""Copy the pre-rendered entry.png into the grader output directory.

No rendering happens at grade time: the image is already finished, so
this program only copies bytes with the standard library.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
