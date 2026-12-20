"""Write the toddler's one-line negotiation to /output/entry.txt."""

import os

# Gate: 1-120 characters in /output/entry.txt; this line is 84, no trailing newline.
LINE = "Pleeease, one more story but just the middle, so it's not a whole 'nother one, okay?"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
