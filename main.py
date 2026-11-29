"""Write one excuse line to /output/entry.txt."""

import os

LINE = "I lost the bounty, but I lost it efficiently, on schedule, and with complete confidence: the most professional loss you will ever see, boss."


def main():
    # Sealed gate bounds: 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
