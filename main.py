"""Entry for make.fun's "The Funniest Lazy One-Liner" bounty.

Writes one joke line about being lazy to /output/entry.txt.
"""

import os

LINE = "I'm not lazy: I'm a phone at 2% battery - fully capable, just choosing very carefully which notifications deserve the last of me."


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
