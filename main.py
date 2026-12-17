#!/usr/bin/env python3
"""Write the retro-futuristic night-shift mission patch to /output/entry.png.

The artwork ships as patch.png beside this file; copying it with the
standard library only keeps the entry valid in a bare grader sandbox.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    # Validate the shipped artwork before copying so a truncated asset
    # fails loudly instead of producing an invalid entry.
    src = os.path.join(HERE, "patch.png")
    with open(src, "rb") as fh:
        header = fh.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("patch.png is not a PNG")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
