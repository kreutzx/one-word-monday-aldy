"""Entry for the One Word Monday bounty.

Writes the single word that sums up a Monday to the output file.
The word is Groundhog: every Monday feels like the same day
starting over again, instantly recognisable to anyone.
"""

import os

ENTRY_TEXT = "Groundhog"


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
