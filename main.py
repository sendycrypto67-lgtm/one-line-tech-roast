#!/usr/bin/env python3
"""One-line tech roast entry.

Running this program drops a single roast line about autocomplete
into entry.txt. The roast is one escalating sentence: autocomplete
finishes a sentence, then a thought, then a career, and the ending
"in that order" presents the whole takeover as already decided.

The bounty wants exactly one UTF-8 line between 1 and 180
characters, with no trailing newline. This script uses only the
Python standard library, touches no network, and always produces
the same bytes.
"""

import os
import sys

ROAST = "Autocomplete finished my sentence, my thought, and my career, in that order."
CHAR_LIMIT = 180


def fail(message):
    """Print an error and return a failing exit code."""
    print("error: " + message, file=sys.stderr)
    return 1


def problems(line):
    """Collect every way the line could break the bounty's gate."""
    found = []
    if not line.strip():
        found.append("entry is empty")
    if line != line.strip():
        found.append("entry has surrounding whitespace")
    if "\r" in line or "\n" in line:
        found.append("entry spans more than one line")
    if len(line) > CHAR_LIMIT:
        found.append("entry is %d chars, over the %d cap" % (len(line), CHAR_LIMIT))
    return found


def main():
    """Validate ROAST, write it, then prove the write is exact."""
    bad = problems(ROAST)
    if bad:
        return fail("; ".join(bad))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    payload = ROAST.encode("utf-8")
    with open(target, "wb") as stream:
        stream.write(payload)

    with open(target, "rb") as stream:
        on_disk = stream.read()
    if on_disk != payload:
        return fail("entry.txt does not match ROAST")

    print("wrote %d bytes (%d chars) to %s" % (len(payload), len(ROAST), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
