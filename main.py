#!/usr/bin/env python3
"""Friday 5 PM hotfix commit message — make.fun entry.

This program exists to put one commit message on disk: the message
you would write at 5 PM on a Friday when a deploy has just logged
every user out of production and you have now put the logins back.

The message follows the conventional-commit subject shape — a short
``fix:`` prefix, imperative mood, no ticket reference, no exclamation
mark — because that is what a tired engineer actually wants to read
in the log: what broke, and the fact that it is fixed, in one breath.

The code itself is deliberately boring: pick the output directory,
check the message fits the bounty's length limit, write it out with
a trailing newline.
"""

import os
import sys

# The bounty caps the commit message at 100 characters. Ours is 52.
MAX_CHARS = 100

COMMIT_MESSAGE = "fix: 5pm deploy logged everyone out; logins restored"

OUTPUT_NAME = "entry.txt"


def resolve_output_dir():
    """Grader directory from the environment, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_message():
    """A commit subject is one line, and this one must fit the cap."""
    if not COMMIT_MESSAGE.strip():
        sys.exit("error: commit message must not be blank")
    if "\n" in COMMIT_MESSAGE:
        sys.exit("error: commit message must be a single line")
    if len(COMMIT_MESSAGE) > MAX_CHARS:
        sys.exit(
            f"error: commit message is {len(COMMIT_MESSAGE)} chars, "
            f"cap is {MAX_CHARS}"
        )


def write_entry(directory):
    """Create the directory if needed, then write the message file."""
    os.makedirs(directory, exist_ok=True)
    entry_path = os.path.join(directory, OUTPUT_NAME)
    with open(entry_path, "w", encoding="utf-8") as out:
        out.write(COMMIT_MESSAGE + "\n")
    return entry_path


def main():
    validate_message()
    path = write_entry(resolve_output_dir())
    print(f"wrote {len(COMMIT_MESSAGE)}-char commit message to {path}")


if __name__ == "__main__":
    main()
