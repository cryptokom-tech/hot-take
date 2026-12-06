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
    if not 1 <= len(text) <= 199:
        print(
            f"entry must be 1-199 characters, got {len(text)}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line without line breaks", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in text):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    except OSError as exc:
        print(f"failed to write entry to {path}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(path, encoding="utf-8") as f:
            raw = f.read()
    except OSError as exc:
        print(f"failed to read back entry from {path}: {exc}", file=sys.stderr)
        return 1
    lines = raw.splitlines()
    if len(lines) != 1 or lines[0] != text:
        print(
            "entry read-back mismatch: expected exactly one line "
            "matching the fixed entry text",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
