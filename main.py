#!/usr/bin/env python3
"""Write the dying laptop's one-line last words to entry.txt."""

import os

# Revised after drafting: cut the setup down so the confession lands
# immediately, and swapped the soft ending for the blunter "on break".
LINE = (
    "1% and flickering, confession: half my 'not responding' "
    "freezes were fake. I was on break."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
