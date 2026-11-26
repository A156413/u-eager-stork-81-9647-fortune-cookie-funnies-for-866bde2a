#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers.

Writes a single deterministic fortune-cookie line for engineers to
entry.txt and prints it. Stdlib only; no network, randomness, or clock.
"""

import os
import stat

ENTRY_TEXT = (
    "Your next deploy will pass on the first try \u2014 because you finally "
    "read the error message instead of just re-running it."
)

assert len(ENTRY_TEXT) <= 120, "entry text exceeds the 120-character limit"


def write_entry(text: str, out_dir: str) -> str:
    """Write ``text`` to ``entry.txt`` under ``out_dir`` (mode 0644)."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY_TEXT, output_dir)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
