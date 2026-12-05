"""Entry for make.fun news-image-20261205.

Copies the front-page image held in this repository (entry.png) to
/output/entry.png. Standard library only, no network, deterministic:
the same bytes are written on every run.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    # Verify the copy is complete: same byte size as the source image.
    if os.path.getsize(destination) != os.path.getsize(source):
        raise RuntimeError("entry.png copy is incomplete")
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
