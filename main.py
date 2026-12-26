"""Hamster vs. Croissant: The Wordless Rescue - entry program.

The picture (entry.jpg, 1024x1024) tells its joke with no words at all: a
tiny hamster in a red scarf leans into a rope harness and hauls a croissant
many times its own size across a sunlit kitchen counter, leaving a trail of
crumbs and floury paw prints behind it, while a teacup and jam jar tower
over the scene for scale. There is deliberately no speech, no caption and
no lettering anywhere in the frame. This program copies those exact bytes
to /output/entry.png, so the output is deterministic - identical bytes on
every run, offline, with nothing left to chance.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
DESTINATION = "/output/entry.png"


def fingerprint(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def looks_like_jpeg(path):
    """Sanity-check the picture's magic bytes before publishing it."""
    with open(path, "rb") as handle:
        return handle.read(3) == b"\xff\xd8\xff"


def main():
    if not os.path.exists(SOURCE) or not looks_like_jpeg(SOURCE):
        print(f"artwork not found: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    print(f"wrote {DESTINATION} ({os.path.getsize(DESTINATION)} bytes, "
          f"sha256 {fingerprint(DESTINATION)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
