#!/usr/bin/env python3
"""Write the competition entry: one excuse blurted out after wiping prod.

The entry is a single spoken line (139 characters, plain ASCII) that hits
the judge brief in order: on-subject excuse, comic surprise in the final
clause (the replica copied the empty), a real blurted voice, concrete
developer texture (migration, staging, prod, replica), and a joke that
finishes inside the line itself.

The program writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt and then
reads it back, verifying the gate: valid UTF-8, 1-140 characters, a single
line, and not whitespace-only.
"""

import os
import sys

ENTRY = (
    "It was just a migration, I ran it on staging first, I swear, "
    "except staging was pointing at prod and the replica already "
    "copied the empty."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    # Read-back verification against the gate in RULES.txt.
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()

    if text != ENTRY:
        print("verification failed: entry.txt does not match ENTRY", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 140:
        print(f"verification failed: length {len(text)} outside 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("verification failed: entry is whitespace-only", file=sys.stderr)
        return 1
    if text != text.strip():
        print("verification failed: entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        # The gate counts characters, but plain ASCII removes any
        # character-vs-byte ambiguity in the scorer entirely.
        print("verification failed: entry is not plain ASCII", file=sys.stderr)
        return 1
    if "\n" in text:
        print("verification failed: entry is not a single line", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
