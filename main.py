"""make.fun entry: writes the entry text to /output/entry.txt."""
import os

ENTRY = 'I told my manager I was blocked, and he scheduled a meeting to discuss the blockage, which is how I learned that in this company, even the obstacles need a calendar invite.'

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
