"""Cat-name entry: writes the one-line answer to /output/entry.txt.

The program is intentionally tiny and dependency-free: it holds the
entry line as a single constant and writes it out byte-for-byte, with
no trailing newline or extra whitespace, so the output file is exactly
the submitted line. The name Leap comes from the leap-day rescue the
line describes — a kitten found on 29 February, waiting in a puddle
outside the library, who nobody came back for.
"""

import os

ENTRY_LINE = "Leap, because he was found on 29 February in a puddle outside the library, the kitten nobody came back for."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
