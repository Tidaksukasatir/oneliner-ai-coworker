"""AI Coworker One-Liner Sprint entry.

Writes the one-liner to /output/entry.txt, as the competition harness
expects. The gate allows 1 to 120 UTF-8 characters; this line is 79.
"""

import os

LINE = 'My AI coworker doesn\'t gossip; it just CCs the entire company "for visibility."'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
