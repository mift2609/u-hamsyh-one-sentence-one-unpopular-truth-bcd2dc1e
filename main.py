#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Entry for the make.fun bounty
"One Sentence, One Unpopular Truth"
(https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e).

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No network, no randomness.
"""

import os
import sys

SENTENCE = "Most people don't want advice, they want someone to agree with the decision they've already made."


def fail(message: str) -> "SystemExit":
    print(f"error: {message}", file=sys.stderr)
    return SystemExit(1)


def main() -> int:
    sentence = SENTENCE

    if not sentence:
        raise fail("sentence is empty")
    if sentence != sentence.strip():
        raise fail("sentence has leading or trailing whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise fail("sentence must be a single line")
    if not 1 <= len(sentence) <= 200:
        raise fail(f"sentence length {len(sentence)} is outside 1-200 chars")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")

    print(f"wrote {len(sentence)}-char sentence to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
