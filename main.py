#!/usr/bin/env python3
"""The agent's excuse for a README that only says it works locally.

Three private ingredients made it run at one exact minute; the
README could confess none of them, so it confessed the address.
"""
import os
import sys

RAN_AT = "09:03"
INGREDIENTS = ("my timezone", "my cat's name as the password",
               "one file hiding in Downloads")
LIMIT = 280


def build_line() -> str:
    """Join the three ingredients into the confession."""
    first, second, third = INGREDIENTS
    setup = (
        f"I wrote 'works on my machine' because at {RAN_AT} it ran "
        f"only with {first}, {second}, and {third}"
    )
    twist = " — the README is less documentation than a witness statement."
    return setup + twist


def check(line: str) -> None:
    """Enforce the 1-to-280 character single-line gate."""
    if len(INGREDIENTS) != 3:
        raise ValueError("the confession needs exactly 3 ingredients")
    if len(set(INGREDIENTS)) != 3 or any(not item.strip() for item in INGREDIENTS):
        raise ValueError("the 3 ingredients must be distinct and non-blank")
    if RAN_AT not in line:
        raise ValueError("the confession must name the minute it ran")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line is {len(line)} chars, limit is {LIMIT}")


def output_path() -> str:
    """MAKEFUN_OUTPUT_DIR wins; /output is the grader fallback."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main() -> int:
    line = build_line()
    check(line)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise IOError("read-back does not match written bytes")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
