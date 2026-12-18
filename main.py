"""Write the funniest missing-meeting excuse to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a funny, sayable excuse for missing a meeting
# aimed at a boss; a twist that lands on the first read; fresh, not a
# recycled traffic or dog-ate-my-homework cliche; natural out loud;
# one crisp English sentence of at most 20 words. So the excuse is a
# concrete, believable habit -- writing the meeting on his hand -- and
# the punchline reframes ordinary hand-washing as the culprit: he
# erased his own reminder by being a responsible adult. Sixteen
# words, one sentence, addressed straight to the boss.
ENTRY = (
    "Sorry, boss, I wrote it on my hand, then washed my hands "
    "like a responsible adult."
)


def main():
    # Gate: UTF-8 text of 1 to 150 characters, not only white space;
    # the brief also caps the line at one sentence of 20 words.
    assert 1 <= len(ENTRY) <= 150, len(ENTRY)
    assert len(ENTRY.split()) <= 20, len(ENTRY.split())
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
