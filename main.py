"""Apakah semua air sama? — one-line text entry for make.fun.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output)
with no trailing newline, and prints the text to stdout.
"""

import os
import sys

ENTRY = "Tidak: es batu warteg mencair di teh manis tukang ojek, es batu kafe mencair di kopi susu — yang satu diminum, yang satu dipamerkan."


def main() -> None:
    # Gate: one line, 1-140 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 140:
        sys.exit(f"entry length {len(ENTRY)} outside 1-140")
    if ENTRY != ENTRY.strip():
        sys.exit("entry must not have surrounding whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        sys.exit("entry must be a single line")
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in ENTRY):
        sys.exit("entry must not contain control characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Never write into the repo itself: the output dir must not resolve
    # inside this program's directory.
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.commonpath([os.path.abspath(out_dir)]) == repo_dir or os.path.abspath(
        out_dir
    ).startswith(repo_dir + os.sep):
        sys.exit("MAKEFUN_OUTPUT_DIR must not point inside the repo")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
