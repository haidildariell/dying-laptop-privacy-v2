"""Dying laptop one-liner entry.

Writes the final joke line to /output/entry.txt.
The joke flips a dying laptop into a privacy promise:
the search history leaves with the machine, so the secret dies too.
"""

from pathlib import Path

LINE = "I'm taking your search history with me. Finally, privacy."


# Write the single entry line, creating the output folder if needed.
def write_entry() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
