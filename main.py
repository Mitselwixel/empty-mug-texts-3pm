#!/usr/bin/env python3
"""Write the empty desk mug's 3 PM text message to its drinker.

Candidate notes (self-refine critic gate, subjective entry):
- Finalists weighed: a mug threatening to become a pen holder, a mug
  noting it is ceramic and only the drinker can be fixed by coffee,
  and a mug tired of being lifted by someone hoping coffee respawned.
- Critic defects: the pen-holder line alone was a familiar threat with
  a generic setup; the ceramic line explained its own joke; the
  respawn line had the specific desk behaviour but a flat ending.
- Repair kept the observed behaviour (lifting an empty mug twice,
  hoping) and paid it off with the career-change threat as the last
  words, so the twist lands at the end with no filler before it.
"""

import os

# One text message, first person, from the empty mug at 3 PM.
# Gate: 1 to 160 characters, single line.
LINE = (
    "hey, it's 3pm. you've lifted me twice hoping coffee respawned. "
    "refill me or i retire as a pen holder."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
