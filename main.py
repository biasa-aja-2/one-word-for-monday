"""One Word for Monday: write the replacement name to entry.txt.

The word is "Firstday": one word, no spaces, shaped like a real weekday
name (First + day, mirroring Monday's own compound form). It names Monday
by its position -- the first day of the working week -- so it slots into
any sentence where "Monday" would go: "See you on Firstday", "Firstday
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
    print(f"Wrote {WORD!r} to {path} "
          f"({len(WORD)} characters, within the 1-20 character limit)")


if __name__ == "__main__":
    main()
