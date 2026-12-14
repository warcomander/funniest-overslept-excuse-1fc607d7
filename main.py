"""The Funniest Excuse You Overslept With: write the one-line excuse to /output/entry.txt."""

import os

ENTRY = "I set my alarm to vibrate; it massaged me back to sleep like a tiny, traitorous spa."


def main():
    assert 1 <= len(ENTRY) <= 120 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
