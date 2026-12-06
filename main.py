#!/usr/bin/env python3
"""Copy the committed entry.png to the output directory.

Standard library only. Reads MAKEFUN_OUTPUT_DIR (default "out"),
creates the output directory if needed, and copies entry.png from
the directory containing this script to <output>/entry.png.
It never removes the output directory itself.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"error: entry.png not found next to {__file__}", file=sys.stderr)
        return 1
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
