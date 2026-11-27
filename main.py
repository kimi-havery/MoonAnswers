#!/usr/bin/env python3
"""Write the Moon's comeback to the make.fun output file.

Entry: The Moon Finally Answers Back (u-mang-the-moon-finally-answers-back-781a7ec1).
The program is deterministic: it writes one fixed line of text to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).

Gate: entry.txt must be UTF-8 text of 1 to 240 characters, not only
whitespace. This entry is 95 characters.
"""

import os
import sys

ENTRY_TEXT = (
    'The moon finally replied: "Stop texting me at 3 a.m. '
    "\u2014 I'm literally just a rock with good PR.\""
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    # MAKEFUN_OUTPUT_DIR may be a directory or a full file path.
    if out_dir.endswith(".txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
