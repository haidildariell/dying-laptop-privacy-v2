"""Dying laptop one-liner entry.

Writes the single line to /output/entry.txt for the judge.
"""

import os

LINE = "I'm taking your search history with me. Finally, privacy."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
