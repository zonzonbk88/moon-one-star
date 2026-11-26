"""Entry for make.fun bounty "The Moon Gets One Star".

Writes one one-star review of the Moon (<= 120 characters, one line)
to /output/entry.txt, no trailing newline.
"""

import os

ENTRY = "One star. The Moon moved the entire ocean onto my driveway and didn't even leave a note."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
