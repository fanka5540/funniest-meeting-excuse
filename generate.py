"""make.fun contest entry: "The Funniest Excuse for Skipping a Meeting".

When run, this program writes the entry's one-line excuse into
/output/entry.txt, creating the /output directory if needed.
Only the Python 3 standard library is used.
"""

import os

LINE = "Sorry, my calendar just tested positive for meetings, I have to quarantine."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
