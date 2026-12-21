#!/usr/bin/env python3
"""The Lesson Landed — a cat's one-line excuse for knocking it over.

The cat is not sorry. It was competing with a phone for affection,
applied gravity as a teaching tool, and heard the phone make the
same noise it makes. Case closed, from the cat's point of view.
"""

import os
from pathlib import Path

# The excuse is assembled from named beats so each turn of the joke
# stays legible in isolation: what happened, why, what proved the
# point, and the cat's self-satisfied conclusion. Keeping the beats
# separate (rather than one opaque literal) makes the comic timing
# auditable -- setup, motive, evidence, punchline -- and lets the
# length gate below report against the assembled line, not a guess.
BEAT_CRIME = "I knocked your phone off the desk"
BEAT_MOTIVE = "because you kept petting it instead of me."
BEAT_EVIDENCE = "It made the same noise when it hit the floor,"
BEAT_VERDICT = "so I think the lesson landed."

# Canonical reading order. build_line() joins exactly this tuple, so
# reordering the joke is a one-line, reviewable change here instead
# of a string edit buried inside a format expression.
BEATS: tuple[str, ...] = (
    BEAT_CRIME,
    BEAT_MOTIVE,
    BEAT_EVIDENCE,
    BEAT_VERDICT,
)

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def build_line(beats: tuple[str, ...] = BEATS) -> str:
    """Assemble the single excuse line from its ordered beats.

    Beats are joined with exactly one space each; the beats
    themselves carry their own terminal punctuation, so no
    punctuation is added, removed, or normalised here. Accepting
    ``beats`` as a parameter (defaulting to the canonical tuple)
    keeps the assembly unit-testable without monkeypatching module
    constants, while production behaviour stays identical.
    """
    return " ".join(beats)


def validate(line: str) -> str:
    """Enforce the submission gate and return ``line`` unchanged.

    The gate is deliberately strict and side-effect free: the entry
    must be a non-empty, single physical line (no embedded CR/LF),
    with no leading/trailing whitespace to surprise a judge-side
    parser, and at most ``MAX_CHARS`` characters. Validation never
    rewrites the line -- it either passes it through byte-for-byte
    or raises, so a passing run proves the printed/filed text is
    exactly the text that was checked.
    """
    if not isinstance(line, str):
        raise TypeError(f"entry must be str, got {type(line).__name__}")
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )
    return line


def resolve_output_path() -> Path:
    """Return where the entry file should be written.

    ``ENTRY_OUTPUT`` overrides the default (used by local runs and
    tests to avoid writing to ``/output``); an empty override is
    treated as unset rather than as a path to the current directory.
    """
    override = os.environ.get("ENTRY_OUTPUT", "").strip()
    return Path(override) if override else Path(DEFAULT_OUTPUT)


def main() -> None:
    """Build, validate, write, and echo the one-line excuse."""
    line = validate(build_line())
    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
