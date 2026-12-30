"""Entry for the make.fun bounty: Your Bus Drove Right Past Your Stop.

Writes a one-sentence excuse, in the voice of the bus itself, to
/output/entry.txt.
"""

import os

LINE = (
    "Sorry, Maribel, I saw you waving at 7:42, but yesterday you paid "
    "in 47 nickels and my fare box is still in therapy counting them."
)


def main() -> None:
    # Exactly one line, one sentence, no stray whitespace, within budget.
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert "  " not in LINE, "no double spaces"
    assert 0 < len(LINE) <= 200, f"length {len(LINE)} out of range"
    assert LINE.endswith("."), "sentence must end with a period"
    assert LINE.count(".") == 1, "must be exactly one sentence"
    assert "!" not in LINE and "?" not in LINE, "no extra sentence enders"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
