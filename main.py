#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner -- make.fun entry.

Brief: one text message (120 characters at most) from a mom who has
just learned to text. Judged head-to-head on: sounding like a real new
texter (fumbled punctuation, caps, autocorrect, wrong recipient), the
bigger laugh from a sharp surprising turn, instantly recognisable
specific detail, and saying more with less.

Three original candidates drafted for this entry:

1. CHOSEN:
   "HELLO DANIEL, THIS IS YOUR MOTHER. I FOUND CAPS LOCK AND READ
   RECEIPTS. Soup Sunday 6pm. I saw you saw this at 2:14."
   Caps lock is the classic first-week fumble, but the turn is that
   the same lesson taught her read receipts -- so the shouting mom
   is suddenly impossible to ignore. A named kid, a soup time and
   the exact minute he read it make it concrete, and "I saw you saw
   this" lands the surveillance joke in five words. Warm underneath:
   all this new power, used to get him to Sunday soup.

2. REJECTED:
   "Hi sweetie, it is Mom. I found the emojis. Your brother is
   grounded until 2047. Call me, do not text, my thumbs are tired."
   Over the 120-character cap as drafted, and the emoji-discovery
   gag is the expected one; the brother detail points away from the
   person actually being texted.

3. REJECTED:
   "This is Mom. Stop replying k. I raised you for 27 years, you can
   afford the other two letters. Also soup is ready."
   Witty, but it reads like a written joke about texting rather
   than a fumbled first text: no caps, no autocorrect, no sign she
   is still learning the phone.
"""

import os
import sys

LINE = (
    "HELLO DANIEL, THIS IS YOUR MOTHER. I FOUND CAPS LOCK AND READ "
    "RECEIPTS. Soup Sunday 6pm. I saw you saw this at 2:14."
)
MAX_CHARS = 120


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"entry is {len(LINE)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("entry must be one non-blank line", file=sys.stderr)
        return 1
    # The grader sets MAKEFUN_OUTPUT_DIR (its /output); fall back to a
    # local ./output so a plain `python3 main.py` also completes.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
