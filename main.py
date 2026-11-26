#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers.

Writes one fortune-cookie line for engineers to entry.txt and prints it.
Deterministic: no network, no randomness, no clock.
"""

import os
import stat

ENTRY_TEXT = (
    "Your next deploy will pass on the first try \u2014 because you finally "
    "read the error message instead of just re-running it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
