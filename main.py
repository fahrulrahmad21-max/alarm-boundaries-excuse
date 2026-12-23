"""One-line excuse for being late (max 160 characters)."""

import os

APOLOGY = "Sorry I'm late — "
SETUP = "my alarm and I had a long talk about boundaries, "
PUNCHLINE = "and it finally respected mine."

LINE = APOLOGY + SETUP + PUNCHLINE


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
