#!/usr/bin/env python3
"""The houseplant finally texts back.

This entry answers the make.fun brief with one message from a
plant that has waited seven days for its Sunday watering. The
line is built as a small ledger of neglect, and every entry in
that ledger is something only a houseplant would notice. A
missed Sunday watering gives the week a date instead of a
vague complaint. Exile from the sunny sill for guests turns a
routine shuffle of furniture into wounded dignity: the plant
had one good seat in the house, and company took it. The cat
napping in the dry pot is the visual proof of the drought,
because soil has to be properly parched before it reads to a
cat as bedding.

The twist is saved for the final clause. After the watering,
the sill, the guests, and the cat, the plant files its whole
case under the label the owner presumably bought it with:
low-maintenance. The closing "apparently" is the sarcasm
doing the work of an eye-roll, and it lets the line land as a
text message rather than a speech. Nothing in the sentence
explains the joke; the grievances accumulate, and the label
collapses under them.

The program's only job is to place that sentence, unchanged,
at /output/entry.txt. It checks the bounty's gate first
(UTF-8 text, 1 to 160 characters, not only white space, one
line) and writes through a temporary file renamed into place,
so the grader's two runs each see the complete line and
nothing else.
"""

import os
from pathlib import Path

# The entry text. Kept in three pieces at the clause joints so
# an editor can see the set-up, the cat, and the twist at a
# glance; joined, they are one 138-character line.
MESSAGE = (
    "Seven days since my Sunday watering: exiled from the sunny sill "
    "for guests, the cat's napping in my dry pot "
    "— low-maintenance, apparently."
)

DESTINATION = Path("/output/entry.txt")

# Gate limits from the competition rules: /output/entry.txt
# must be UTF-8 text of 1 to 160 characters, not only white
# space. Anything outside that never reaches the judge.
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 160


def hold_to_gate(text: str) -> str:
    """Return text unchanged, or raise if it would fail the gate."""
    if not SHORTEST_ALLOWED <= len(text) <= LONGEST_ALLOWED:
        raise ValueError(
            f"message runs {len(text)} characters; "
            f"the gate allows {SHORTEST_ALLOWED}-{LONGEST_ALLOWED}"
        )
    if not text.strip():
        raise ValueError("message is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("message must stay on a single line")
    text.encode("utf-8")  # raises if the text is not encodable
    return text


def deliver(path: Path, text: str) -> None:
    """Write text to path atomically, creating /output if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    staging = path.with_name(path.name + ".staging")
    with staging.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(staging, path)


def main() -> None:
    deliver(DESTINATION, hold_to_gate(MESSAGE))


if __name__ == "__main__":
    main()
