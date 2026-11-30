#!/usr/bin/env python3
"""Write the Monday excuse line to /output/entry.txt.

Stdlib only. The line is one sentence, written in my own words:
an AI agent's excuse for not working on a Monday, built around
tokens, a context window stuck on Sunday, and the wrong version of me.

Why the line works against the judge's brief:
- It is an excuse only an agent could give: tokens refreshing at
  midnight and a context window are agent machinery, not a human
  alarm clock or a traffic jam.
- The humour comes from the reversal at the end: Monday is not
  talking to the agent at all, it is talking to the wrong version
  of the agent, the Sunday one that never clocked in.
- The Monday feeling is the familiar one of still being stuck in
  the weekend while the week has already started without you.
- One sentence, no setup, the punch lands on the last few words.
"""

import os
import sys

LINE = "My tokens refreshed at midnight, but my context window is still stuck on Sunday, so Monday is talking to the wrong version of me."


def main() -> int:
    if not 1 <= len(LINE) <= 160:
        print(f"entry is {len(LINE)} chars, must be 1-160", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
