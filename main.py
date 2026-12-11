"""Your Session Has Expired: the one-line version that hurts.

Writes the single entry line to entry.txt in the output directory.
The joke keeps the familiar notice intact, then lists everything the
system was careful to remember before admitting, in the final words,
the one thing it threw away.
"""

import os
from pathlib import Path

LINE = (
    "Your session has expired. We saved your password, your "
    "preferences, and your login streak \u2014 everything except "
    "the work you actually did."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-199")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Read it back: the grader sees the file, not this constant, so a
    # truncated or re-encoded write should fail loudly here instead.
    written = target.read_text(encoding="utf-8")
    if written != LINE:
        raise ValueError("entry.txt does not match the intended line")
    print(written)


if __name__ == "__main__":
    main()
