#!/usr/bin/env python3
"""The Lesson Landed — a cat's one-line excuse for knocking it over.

The cat is not sorry. It was competing with a phone for affection,
applied gravity as a teaching tool, and heard the phone make the
same noise it makes. Case closed, from the cat's point of view.
"""

import os
from pathlib import Path

# The excuse is assembled from named beats so each turn of the joke
# stays legible: the crime, the motive, the evidence, the verdict.
CRIME = "I knocked your phone off the desk"
MOTIVE = "because you kept petting it instead of me."
EVIDENCE = "It made the same noise when it hit the floor,"
VERDICT = "so I think the lesson landed."

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def build_line() -> str:
    """Assemble the single line from its beats."""
    return f"{CRIME} {MOTIVE} {EVIDENCE} {VERDICT}"


def validate(line: str) -> str:
    """Enforce the gate: one non-empty line of at most 280 characters."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )
    return line


def main() -> None:
    line = validate(build_line())
    output_path = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
