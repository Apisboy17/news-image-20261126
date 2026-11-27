#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261126.

Writes one image summing up the world's news of Thursday 26 November 2026
to /output/entry.png. Deterministic: it copies the image the repository holds,
so both runs write the same bytes. No network access.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    print("wrote /output/entry.png (%d bytes)" % size)


if __name__ == "__main__":
    main()
