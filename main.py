"""One Word for Monday: write the replacement name to entry.txt.

The word is "Firstday": a single word, no spaces, that reads as a real
weekday name. It says what Monday is -- the first day of the working
week -- in a brisk, easy-to-say form that drops straight into any
sentence where "Monday" would go: "See you on Firstday", "Firstday
morning", "Happy Firstday".

Pure Python standard library. Deterministic: the same word every run.
"""

import os

WORD = "Firstday"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
