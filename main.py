"""Cutest Cat Picture Showdown — make.fun entry.

Writes one AI-generated picture of a cat to /output/entry.png.

The picture (cat.png, shipped in this repository) is an original
AI-generated image: a tiny orange tabby kitten caught mid-yawn, wedged
into a cardboard box in warm morning light.

This program is deterministic and offline: it only copies the bundled
image bytes to the output path. It uses the Python standard library
only, makes no network calls, and reads no file outside this repo.
"""

import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.png")


def main() -> int:
    out_dir = "/output"
    # Create the output directory if it is missing, but never remove it.
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as src, open(dest, "wb") as out:
        shutil.copyfileobj(src, out)
    print(f"Wrote {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
