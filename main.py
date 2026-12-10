"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem
to /output/entry.txt (and entry.txt beside this file when run locally).

The joke: walking into a room and instantly forgetting why you went
there — a universal, instantly recognisable failure, delivered as a
deadpan system dialog. Error 409 (conflict) fits the clash between
you and your own memory; the punchline lands on the last words.

Stdlib only. Deterministic: every run writes identical bytes.
"""

import os
import sys

MESSAGE = (
    "Error 409: Brain.exe stopped responding \u2014 you walked into this "
    "room for a reason, and that reason has left the building."
)

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> int:
    text = MESSAGE
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry length {len(text)} out of range 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if len(text.split()) > MAX_WORDS:
        print(f"entry has {len(text.split())} words, over {MAX_WORDS}",
              file=sys.stderr)
        return 1
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
