#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun entry.

Writes one excuse, a single line someone could send to call in
sick, to /output/entry.txt. Deterministic by design: stdlib only,
no network, no randomness, no clock reads. Two runs produce
byte-identical output.

The excuse: the caller's body clock is still set to a timezone
they have never even been to. The joke is jet lag without the
journey: the feeling is real — groggy, out of step, unfit for
work — but there was no flight, no trip, nothing to blame it on.
The body simply picked a timezone on its own and refuses to come
home. The humour lands on the last words — "never even been to"
— where the plausible complaint (my body clock is off) turns
into the absurd one (it is off by a place I have never visited).
"""

import os

# The excuse is a single constant so the line stays visible in the
# code: the joke is the line itself, and nothing is assembled
# around it.
_LINE = "Can't come in today — my body clock is still set to a timezone I've never even been to."

MAX_LINE_CHARS = 200  # competition ceiling for the single line


def build_line() -> str:
    """Return the one excuse to enter.

    The result must be exactly one line of 1 to 200 characters:
    a stray newline in it would silently break the entry format,
    so fail loudly instead of writing a malformed file. It must
    also be more than white space: the gate refuses a file that
    is only white space. Control characters are refused too: one
    could break how the judge displays the line.
    """
    line = _LINE
    if not line.strip():
        raise ValueError("line must not be only white space")
    if line != line.strip():
        raise ValueError("line must not start or end with white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "  " in line:
        raise ValueError("line must not contain two spaces in a row")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    return line


def resolve_output_path() -> str:
    """Return the path of the file the excuse is written to.

    The kit sets MAKEFUN_OUTPUT_DIR for the run; when it is absent
    we fall back to the conventional ``/output`` directory so the
    program still behaves the same way when run by hand.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the excuse to the output file, with no trailing newline.

    The gate requires 1 to 200 characters of UTF-8 text, so the
    excuse is validated here before it is written: one line, no
    leading or trailing white space, and within the limit. After
    writing, the file is read back and its character count
    re-checked, so a truncated or altered write fails loudly
    instead of shipping a bad entry.
    """
    line = build_line()
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError("line must be 1 to 200 characters")
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written line does not match the built line")
    if not 1 <= len(written) <= MAX_LINE_CHARS:
        raise ValueError("written line is outside 1 to 200 characters")


if __name__ == "__main__":
    main()
