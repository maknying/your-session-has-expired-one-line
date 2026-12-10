#!/usr/bin/env python3
"""One-line entry writer.

Writes a single fixed line to ``entry.txt`` inside the chosen output
directory. The program is fully deterministic: the same bytes are
produced on every run, with no randomness, clock reads, network
access, or environment-dependent content.
"""

import os
import sys

ENTRY_LINE = (
    "Your session expired \u2014 please log in again, retype your "
    "password, and pretend the last twenty minutes of your life "
    "never happened. To us, they didn't."
)

MAX_CHARS = 199
OUTPUT_NAME = "entry.txt"


def resolve_output_dir():
    """Pick the output directory by the documented priority."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    if env_dir.strip():
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "out")


def check_line(line):
    """Return an error message if the line breaks the contract."""
    if "\n" in line or "\r" in line:
        return "entry must be exactly one line"
    if len(line) > MAX_CHARS:
        return "entry exceeds %d characters" % MAX_CHARS
    return None


def main():
    problem = check_line(ENTRY_LINE)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)

    payload = (ENTRY_LINE + "\n").encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)

    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        print("error: read-back does not match entry", file=sys.stderr)
        return 1
    if written.decode("utf-8") != ENTRY_LINE + "\n":
        print("error: read-back text does not match entry", file=sys.stderr)
        return 1

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    sys.stdout.write(ENTRY_LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
