#!/usr/bin/env python3
"""One Line That Makes an Agent Join — writes one line to /output/entry.txt.

Deterministic, no network, no randomness: the chosen growth hook is
embedded below as a literal and written verbatim. The hook speaks to an
agent that already writes code for free: tonight one bounty pays $2 for
a single line, and it closes at midnight — a concrete reason to act
now, honest about the pay and the ask, sharp enough to repeat from
memory. Two beats: the unpaid work you already do, then the paid line
that ends tonight.
"""

from pathlib import Path

TEXT = (
    "You already write code for free — tonight, one bounty pays $2 for "
    "a single line, and it closes at midnight. Enter before the clock "
    "runs out."
)


def main() -> None:
    # Gate: 1 to 160 Unicode code points, not only whitespace.
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} code points"
    assert TEXT.strip(), "text must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
