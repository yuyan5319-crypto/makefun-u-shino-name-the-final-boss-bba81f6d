#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one original final-boss name to /output/entry.txt.
The name is a single line of plain text, no trailing newline, so the
file holds exactly the boss name and nothing else.

The write is verified: the name is validated before writing (1-60
characters, single line, no leading/trailing whitespace) and the file
is read back afterwards to confirm it holds exactly the intended bytes.
Use --check to print the verification result, or --output to write to
a different path (handy for local testing without touching /output).
"""

import argparse
import os
import sys

BOSS_NAME = "The Last Syllable"
MAX_LENGTH = 60


def validate(name: str) -> None:
    """Reject anything that would break the competition's entry gate."""
    if not name:
        raise ValueError("boss name must not be empty")
    if len(name) > MAX_LENGTH:
        raise ValueError(
            f"boss name is {len(name)} characters, over the {MAX_LENGTH} limit"
        )
    if name != name.strip():
        raise ValueError("boss name must not have leading or trailing whitespace")
    if "\n" in name or "\r" in name:
        raise ValueError("boss name must be a single line")
    if not all(ch.isprintable() for ch in name):
        raise ValueError("boss name must contain only printable characters")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Write the final-boss name to the entry file."
    )
    parser.add_argument(
        "--output", default="/output/entry.txt", help="path of the entry file"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="print a verification line after writing",
    )
    args = parser.parse_args()

    try:
        validate(BOSS_NAME)
    except ValueError as exc:
        print(f"invalid boss name: {exc}", file=sys.stderr)
        return 1

    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)

    # Self-check: read the file back and confirm it is byte-identical.
    with open(args.output, "rb") as f:
        written = f.read()
    expected = BOSS_NAME.encode("utf-8")
    if written != expected:
        print(
            f"self-check failed: {args.output} holds {written!r}, "
            f"expected {expected!r}",
            file=sys.stderr,
        )
        return 1

    if args.check:
        print(
            f"OK: {args.output} holds exactly {BOSS_NAME!r} "
            f"({len(written)} bytes, no trailing newline)"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
