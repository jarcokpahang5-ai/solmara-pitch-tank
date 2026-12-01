"""The Useless Invention Pitch Tank -- make.fun entry.

The pitch: the Shoe-brella, a tiny umbrella for each shoe.

Why it is a joke worth pitching: an umbrella is supposed to keep you
dry, and the Shoe-brella does exactly what it promises -- it keeps your
laces bone-dry. The catch is *how*: it does not shelter the shoe at all,
it funnels every drop of rain straight into your socks. The product
solves the stated problem perfectly while making the real problem --
wet feet -- much worse, which is the whole point of the Pitch Tank:
an invention that is useless precisely because it works as advertised.

The entry line (141 characters, one line, one sentence of pitch):

    Meet the Shoe-brella: a tiny umbrella for each shoe that keeps your
    laces bone-dry by funnelling every drop of rain straight into your
    socks.

This program validates the line (one non-blank line, at most 200
characters), prints it to stdout, and writes it plus a trailing newline
to /output/entry.txt so the harness can grade it.

Pure Python 3.13 standard library only; deterministic; no network;
no input, no randomness, no side effects beyond the single output file.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import os
import sys

ENTRY = (
    "Meet the Shoe-brella: a tiny umbrella for each shoe that keeps "
    "your laces bone-dry by funnelling every drop of rain straight "
    "into your socks."
)

MAX_LENGTH = 200
DESTINATION = "/output/entry.txt"


class EntryError(ValueError):
    """Raised when the entry line fails the bounty format rules."""


def _check_single_line(text: str) -> None:
    """Reject blanks, surrounding whitespace, and embedded newlines.

    A pitch is one line: any leading/trailing space or hidden newline
    would make the harness read something other than the pitch itself.
    """
    if not text:
        raise EntryError("entry must not be empty")
    if text != text.strip():
        raise EntryError("entry must not start or end with whitespace")
    if any(ch in text for ch in ("\n", "\r")):
        raise EntryError("entry must be exactly one line")


def _check_length(text: str) -> None:
    """Enforce the bounty limit of MAX_LENGTH characters."""
    if len(text) > MAX_LENGTH:
        raise EntryError(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_LENGTH)
        )


def validate(text: object) -> str:
    """Return *text* unchanged if it is a valid one-line entry."""
    if not isinstance(text, str):
        raise EntryError("entry must be text, got %s" % type(text).__name__)
    _check_single_line(text)
    _check_length(text)
    return text


def write_entry(text: str) -> None:
    """Write the entry plus a trailing newline to DESTINATION."""
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main() -> int:
    # Validate before emitting anything, so a malformed line can never
    # reach stdout or the output file.
    entry = validate(ENTRY)
    print(entry)
    write_entry(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
