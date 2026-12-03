"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single doomsday prediction line to /output/entry.txt.
The program writes only to the output directory and never reads or
writes any file in its working directory.
"""

import os

LINE = (
    "November 28, 2029: the day after Thanksgiving, the leftovers "
    "achieve sentience, unionise, and vote the world out of existence."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 200 characters.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
