"""Where the GPS Finally Gives Up — make.fun entry.

The GPS speaks for itself, in its own flat voice, and surrenders:
after exactly 47 recalculations it admits there was never a road here.
Writes the single entry line to /output/entry.txt.
"""

import os

ENTRY_LINE = (
    "After 47 recalculations, I give up: "
    "there has never been a road here, and you are in a field."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    # The sealed gate requires 1-200 characters of UTF-8 text; fail
    # loudly here rather than shipping an entry the judge never sees.
    assert 1 <= len(ENTRY_LINE) <= 200, "entry line outside 1-200 chars"
    # The grader collects outputs as another user: the file must be
    # world-readable. Never chmod the /output directory itself.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
