#!/usr/bin/env python3
"""The Solana One-Liner Open — make.fun bounty entry.

Prints the one-line entry for the Solana network to stdout.
The entry text lives in the ENTRY constant below; when an
``entry.txt`` file sits next to this script, its contents are
used instead so the printed line always matches the entry file.
"""

from __future__ import annotations

import os
import sys

# One line of copy, max 200 characters, promoting Solana.
ENTRY = (
    "Solana is the internet's fast lane: apps that settle in under "
    "a second and cost less than a text message, built for everyone, "
    "not just traders."
)


def _entry_from_file() -> str | None:
    """Return the entry text from entry.txt next to this file, if any."""
    candidate = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    try:
        with open(candidate, "r", encoding="utf-8") as handle:
            text = handle.read().strip()
    except OSError:
        return None
    return text or None


def get_entry() -> str:
    """Return the entry text, preferring entry.txt over the constant."""
    return _entry_from_file() or ENTRY


def main() -> int:
    """Print exactly the entry line to stdout and nothing else."""
    sys.stdout.write(get_entry() + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
