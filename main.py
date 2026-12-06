#!/usr/bin/env python3
"""Sum 33 v5 entrypoint: copy the committed entry.png to the output dir.

Stdlib only. No network, no writes outside $MAKEFUN_OUTPUT_DIR, and it
never removes the output directory itself (it only creates it and writes
entry.png inside it), so it is safe under a bind-mounted /output.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out_dir / "entry.png")


if __name__ == "__main__":
    main()
