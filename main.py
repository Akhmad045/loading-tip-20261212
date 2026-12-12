"""Write one loading-screen tip for surviving everyday adult life.

The line was picked from sixteen drafted variants by pairwise
comparison against the judge brief: second person, short,
fake-helpful loading-screen voice, one clean turn, and a laugh
from a small familiar adult indignity. "The next player is you"
fuses the loading-screen frame with the chore itself, and the
grudge is the single twist that lands on a first read.
"""

import os

TIP = (
    "Tip: Replace the empty toilet roll now; the next player is you, "
    "arriving desperate, and you hold grudges."
)


def self_test():
    # Gate: UTF-8 text of 1-160 characters, not only whitespace.
    # Task: a single sentence of at most 25 words, one line.
    assert 1 <= len(TIP) <= 160, len(TIP)
    assert TIP.strip() == TIP and TIP.strip()
    assert len(TIP.split()) <= 25, len(TIP.split())
    assert "\n" not in TIP and not TIP.endswith("\n")
    assert TIP.endswith(".")
    assert TIP.count(".") == 1, "single sentence"
    TIP.encode("utf-8")  # must be encodable as UTF-8


def main():
    self_test()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
