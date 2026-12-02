#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun one-liner entry.

Writes the entry line (exactly, UTF-8, no trailing newline) to
/output/entry.txt, reads it back and verifies the bytes match.
Standard library only; deterministic. The line is a single sentence
that sells sunscreen as legal insurance for a vampire.
"""

import os
import sys

ENTRY = "The sun has killed every vampire it ever met and has never once been sued. One coat of SPF 50, and you'll be the first vampire in history with a lawyer — and a tan."

MIN_LEN = 1
MAX_LEN = 199

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not MIN_LEN <= len(ENTRY) <= MAX_LEN:
        raise ValueError(
            f"entry line must be {MIN_LEN}-{MAX_LEN} characters, got {len(ENTRY)}"
        )

    data = ENTRY.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    with open(OUTPUT_PATH, "rb") as f:
        read_back = f.read()
    if read_back != data:
        raise RuntimeError("verification failed: /output/entry.txt bytes differ")
    print(f"wrote {len(data)} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
