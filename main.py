#!/usr/bin/env python3
"""Write one sentence that would make a complete stranger smile.

The sentence was written for the make.fun bounty
"One sentence that makes a stranger smile": a single warm, witty line,
short enough to land in a passing moment and strange enough to stick.
It is kept here as a plain constant so the program's output is exactly
the sentence, nothing more, and the gate can read it as UTF-8 text.
"""

import os
import sys


# One sentence, 83 characters: warmth first, wit second, and an image
# no one has quite heard before -- a laugh strong enough to make a bad
# day say sorry. A stranger reading it gets a compliment wrapped in a
# small, surprising joke, which is the fastest route to a smile.
SENTENCE = "You look like the kind of person whose laugh could talk a bad day into apologizing."


def main() -> int:
    text = SENTENCE.strip()
    if not text or len(text) > 280:
        print("sentence must be 1-280 characters", file=sys.stderr)
        return 1
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
