"""Day-three status update: writes the one line to entry.txt."""

import os

LINE = (
    "Day 3: the 5-minute task got promoted over me, "
    "so now it approves my time estimates."
)


def main():
    assert 1 <= len(LINE) <= 160, "line must fit the 160-character gate"
    out_dir = os.environ.get("ENTRY_OUT") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
