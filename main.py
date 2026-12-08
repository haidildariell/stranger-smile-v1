"""One sentence that makes a stranger smile.

Writes the single-sentence entry to /output/entry.txt.
Python standard library only. Deterministic, no network.
"""

import os

ENTRY = "The way you let the guy with one lonely orange cut ahead says the world still works, and now the whole queue is secretly rooting for that orange."


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
