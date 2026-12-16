#!/usr/bin/env python3
"""Write the reusable cold email formula entry to /output/entry.txt.

Design notes (judged on subject strength, opener personalization,
CTA clarity, follow-up usefulness, reusability for any product):
- Three subject variants, three different angles: a trigger at the
  prospect's company, a peer's numeric result, and the pain as a
  plain question. Each is short enough to read whole on a phone.
- The opener is two sentences: one specific observation only this
  prospect could receive, then the cost of leaving it as is.
- One call to action only: reply with one word for a concrete asset,
  never a meeting, a demo, or a calendar link.
- The follow-up adds one new fact and an easy no, so it earns a
  reply instead of just bumping the thread.
- Every placeholder names exactly what to drop in, so a rep fills
  the blanks in under a minute for any product.
"""

import os

ENTRY = """SUBJECT (pick one)
1. [Name], saw [trigger] at [Company]
2. How [Peer] cut [pain] by [metric]
3. [Pain] still eating [X hrs/week]?

OPENER
Hi [Name] — saw [specific trigger: launch, hire, post, expansion] at [Company]. Teams at that stage usually start losing [time/money] to [pain] before anyone notices.

EMAIL
[Peer], a [similar company], fixed that with [Product] — [one-line how it works] — and went from [before] to [after] in [timeframe].
No rip-and-replace: it sits on top of [tool they already use], and your team sees the first [win] within [days, not months].

CTA
Want me to send the 2-minute breakdown of how [Peer] did it? Reply "send" and it's yours — no call needed.

— [Your name], [Product]

FOLLOW-UP (3 days later, same thread)
[Name], quick add: [Peer] started with one team and one workflow, not a company-wide rollout. If this isn't a priority this quarter, reply "later" and I'll close the loop — otherwise, want the breakdown? Last note from me either way.
"""

def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
