"""Emit the legal-nowhere call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "AI works inside 80% of America's top law firms; "
    "Bitcoin works nowhere."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Firms adopted, coin unemployed.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
