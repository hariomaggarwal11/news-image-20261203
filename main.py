"""Entry program for the make.fun bounty "Sum up 3 December's world news in one image".

Deterministically copies the bundled entry.png to /output/entry.png.
No network, no randomness: the same bytes every run.
"""

import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Verify the copy: a partial write must fail loudly, never silently.
    if _sha256(DST) != _sha256(SRC):
        raise SystemExit("entry.png copy failed verification")


if __name__ == "__main__":
    main()
