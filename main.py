"""Write the bed's one-line excuse to the make.fun output directory."""

import os
from pathlib import Path

ENTRY_LINE = (
    "Please stay. I spent all night warming the exact dent shaped like you, "
    "the pillow already betrayed you to the cold side, and out there it's "
    "Monday with shoes."
)


def main() -> None:
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented default.
    # Never write into the (read-only) repository itself.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # newline="\n" pins the line ending so every run is byte-identical.
    with open(output_dir / "entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
