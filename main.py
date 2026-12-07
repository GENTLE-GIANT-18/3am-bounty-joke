"""Write the entry stored in entry.txt out to /output/entry.txt.

The entry text is data, not code: it sits in entry.txt beside this
file, and this program hands it to the scorer untouched.
"""

import sys
from pathlib import Path


def gather():
    here = Path(sys.argv[0]).resolve().parent
    return (here / "entry.txt").read_text(encoding="utf-8")


def place():
    text = gather()
    out = Path("/output")
    out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(f"placed {len(text)} chars at /output/entry.txt")


if __name__ == "__main__":
    place()
