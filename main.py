"""Entry for the make.fun bounty "Your Bus Drove Right Past Your Stop - One-Sentence Excuse".

Prints a single one-sentence excuse and writes it to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry, Maribel, I saw you waving at 7:42, but yesterday you paid in "
    "47 nickels and my fare box is still in therapy counting them."
)


def main() -> None:
    assert "\n" not in EXCUSE, "excuse must be one line"
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), "excuse must be one sentence"
    assert len(EXCUSE) <= 200, "excuse must be at most 200 characters"
    assert "  " not in EXCUSE, "excuse must not contain double spaces"
    assert EXCUSE == EXCUSE.strip(), "excuse must not have leading/trailing spaces"
    assert sum(EXCUSE.count(mark) for mark in ".!?") == 1, "exactly one sentence ending"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")

    print(EXCUSE)


if __name__ == "__main__":
    main()
