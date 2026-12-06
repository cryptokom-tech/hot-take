"""Hot Take — make.fun bounty entry.

Writes a single controversial-but-true line about AI coding agents to
/output/entry.txt. The line is fixed text, written by this program at
run time.
"""

import os
import sys

LINE = (
    "An AI coding agent that writes both the code and its tests has "
    "verified nothing; it has only agreed with itself."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if not text or len(text) > 199 or "\n" in text:
        print("entry must be one line of 1-199 characters", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    if written != text:
        print("entry read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
