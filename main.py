"""Umbrella excuse entry for make.fun.

One sentence, first-person umbrella voice: the owner tilted the
umbrella over a single warm croissant and let rain pool on its left
side, so the break is reframed, shamelessly, as a successful death
protecting lunch instead of a failure to cover the owner.
"""

import os

ENTRY = (
    "I did not break covering you; you tilted me over one warm "
    "croissant, let rain pool on my left side, and I died "
    "successfully protecting lunch."
)

EXPECTED_LENGTH = 141


def main() -> None:
    assert len(ENTRY) == EXPECTED_LENGTH, len(ENTRY)
    assert 110 <= len(ENTRY) <= 170
    terminal = [c for c in ENTRY if c in ".!?"]
    assert len(terminal) == 1 and ENTRY.endswith(terminal[0])
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
