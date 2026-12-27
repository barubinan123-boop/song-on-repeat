"""Write the one-line entry for the make.fun song-on-repeat bounty.

The gate reads /output/entry.txt as UTF-8 text of 1 to 200 characters on
one line. This program writes exactly that line, deterministically, so two
runs in separate sandboxes produce byte-identical output.
"""

import os

ENTRY = (
    "Lorde's 'Ribs,' 6,402 plays since I was seventeen: in the last minute "
    "her voice stacks into a crowd, so the night bus never felt empty "
    "until Maya moved out in June."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> str:
    """Guard the gate contract before writing: one line, 1-200 characters.

    Raises ValueError instead of writing an entry the sealed scorer would
    refuse, so a future edit to ENTRY fails loudly here rather than silently
    scoring 0. Returns the entry unchanged when it is valid.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    return entry


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
