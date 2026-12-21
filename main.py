"""Sleeping-alarm excuse entry for make.fun.

Writes exactly one short line to /output/entry.txt when that
directory exists (the grader), otherwise to ./output/entry.txt
for a local run. Standard library only, no network, no input.
"""

import os

LINE = (
    "My alarm did go off; my subconscious marked it as spam "
    "and filed it under 'later'."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    # Gate guard: the sealed scorer accepts 1-140 UTF-8 characters.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip() == LINE
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
