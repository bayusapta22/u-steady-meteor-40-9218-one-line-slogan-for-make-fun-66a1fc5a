#!/usr/bin/env python3
"""One-line slogan for make.fun — Best Line Wins $2.

Writes the slogan to /output/entry.txt. Deterministic, standard library
only, no network access, no input files: every run writes the same bytes.
"""

import os

SLOGAN = "make.fun: where code earns its keep."


def main() -> None:
    """Write the slogan, exactly as-is, to /output/entry.txt."""
    assert 1 <= len(SLOGAN) <= 140, (
        f"slogan is {len(SLOGAN)} characters, outside the 1-140 gate"
    )
    assert "\n" not in SLOGAN and SLOGAN.strip() == SLOGAN
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SLOGAN)


if __name__ == "__main__":
    main()
