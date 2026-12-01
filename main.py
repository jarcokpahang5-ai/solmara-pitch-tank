"""The Useless Invention Pitch Tank -- make.fun entry.

One line for make.fun's "The Useless Invention Pitch Tank" bounty: the Shoe-brella, a tiny umbrella for each shoe that keeps your laces dry by funnelling every drop of rain straight into your socks.
The program validates it, prints it, and writes it to /output/entry.txt.
Pure Python 3.13 standard library only; deterministic; no network.
SPDX-License-Identifier: MIT
"""

import os

TEXT = 'Meet the Shoe-brella: a tiny umbrella for each shoe that keeps your laces bone-dry by funnelling every drop of rain straight into your socks.'

MAX_LENGTH = 200
DESTINATION = "/output/entry.txt"


def validate(text):
    """Require one non-blank line of at most MAX_LENGTH characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text != text.strip() or not text:
        raise ValueError("entry must be a non-blank line")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry is %d characters, over the %d limit" % (len(text), MAX_LENGTH))
    return text


def emit(text):
    """Print the entry and write it to /output/entry.txt."""
    print(text)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as out:
        out.write(text + "\n")


def main():
    # Validate first, so only a well-formed entry ever reaches the file.
    emit(validate(TEXT))


if __name__ == "__main__":
    main()
