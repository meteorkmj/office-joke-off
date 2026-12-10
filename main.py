"""make.fun entry: The One-Sentence Office Joke-Off.

Writes the entry text (one original office-life joke, a single
sentence under 200 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""
import os

ENTRY = (
    "I told my manager I was blocked, and he scheduled a meeting to "
    "discuss the blockage, which is how I learned that in this company, "
    "even the obstacles need a calendar invite."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    assert 1 <= len(ENTRY) <= 199, "entry must fit the 1-199 character gate"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
