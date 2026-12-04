"""Entry program for the make.fun bounty "Sum up 3 December's world news in one image".

Deterministically copies the bundled entry.png to /output/entry.png.
No network, no randomness: the same bytes every run.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
