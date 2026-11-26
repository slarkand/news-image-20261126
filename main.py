#!/usr/bin/env python3
"""news-image-20261126: write the entry image to /output/entry.png.

The entry is a newspaper front page summing up the world's news of
Thursday, November 26, 2026. The image is held in this repository as
base64 text (entry.png.b64); decoding it is deterministic, so two runs
write identical bytes.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png.b64")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(SRC, "r", encoding="ascii") as f:
        data = base64.b64decode(f.read())
    with open(OUT, "wb") as f:
        f.write(data)
    print(f"wrote {OUT} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
