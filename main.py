#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single <=200-character honest prediction about Bitcoin and
AI agents in 2027 to /output/entry.txt.

Pure Python 3.13 standard library, no network access, no clock, no
randomness: the forecast text is fixed in this file and identical on
every run. See README.md for the reasoning behind the call.
"""

import os
import sys

ENTRY = (
    "By December 2027, one AI-agent payment network will settle $1B+ "
    "of Bitcoin in a single month \u2014 likely, not certain (~60%): "
    "most of it machine-to-machine micropayments, not people buying coffee."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    # The gate counts one line: an embedded newline would split the
    # entry, so reject it instead of writing it out.
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # A stray control character would corrupt the entry or break the
    # grader's parse, so reject it instead of writing it out.
    if any(ord(ch) < 32 and ch not in "\t\n" for ch in text):
        print("entry contains a control character", file=sys.stderr)
        return 1

    # The grader provides a writable /output directory. Locally it may
    # not exist or be writable, so fall back to ./output/entry.txt.
    targets = ["/output/entry.txt"]
    repo_output = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "output", "entry.txt")
    targets.append(repo_output)

    last_error = None
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            # Read back and verify: a silent partial write must fail loudly
            # rather than leave a truncated entry for the grader.
            with open(path, "r", encoding="utf-8", newline="\n") as f:
                if f.read() != text:
                    print(f"verification failed for {path}", file=sys.stderr)
                    return 1
            print(f"wrote {len(text)} characters to {path}")
            return 0
        except OSError as exc:  # pragma: no cover - environment dependent
            last_error = exc
    print(f"could not write entry: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
