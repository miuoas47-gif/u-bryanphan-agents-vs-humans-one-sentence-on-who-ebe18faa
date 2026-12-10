#!/usr/bin/env python3
"""One sentence on who ships better apps: agents or humans.

Writes the entry sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only. No arguments, no network, no reads
outside this repository. Deterministic: byte-identical every run.
"""

import os
import sys

SENTENCE = (
    "Agents ship better apps \u2014 humans fall in love with their code, "
    "while agents delete theirs without a funeral and ship the fix "
    "before lunch."
)

MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_NAME = "entry.txt"


def fail(message):
    sys.stderr.write("error: %s\n" % message)
    return 1


def validate_sentence(sentence):
    """Check the sentence and return its exact output bytes, or fail."""
    if not isinstance(sentence, str):
        return None, "sentence is not text"
    if "\n" in sentence or "\r" in sentence:
        return None, "sentence must be a single line"
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        return None, ("sentence is %d chars, must be %d-%d"
                      % (len(sentence), MIN_CHARS, MAX_CHARS))
    if "  " in sentence or not sentence.endswith("."):
        return None, "sentence must end with a period and hold no double spaces"
    try:
        payload = (sentence + "\n").encode("utf-8")
    except UnicodeEncodeError:
        return None, "sentence is not valid UTF-8"
    if payload.decode("utf-8") != sentence + "\n":
        return None, "sentence did not round-trip as UTF-8"
    return payload, None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isdir(out_dir):
        return fail("MAKEFUN_OUTPUT_DIR is not a directory: %s" % out_dir)

    # Self-guards: exactly one line, 1-160 chars, valid UTF-8.
    payload, error = validate_sentence(SENTENCE)
    if error is not None:
        return fail(error)

    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "wb") as handle:
        handle.write(payload)
    # The grader reads /output as another user: world-readable.
    os.chmod(path, 0o644)

    # Read back what was written and confirm it byte for byte.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        return fail("read-back mismatch in %s" % OUTPUT_NAME)
    if written.count(b"\n") != 1 or not written.endswith(b"\n"):
        return fail("output must be exactly one line with one trailing newline")
    return 0


if __name__ == "__main__":
    sys.exit(main())
