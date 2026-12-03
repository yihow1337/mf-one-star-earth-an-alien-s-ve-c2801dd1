#!/usr/bin/env python3
"""Write the competition artifact: a one-star review of Earth by an alien tourist.

entry.txt beside this file is the single source of truth for the review, so the
artifact is the same bytes on every run. The gate wants UTF-8 text of 1 to 250
characters that is not only white space; main() asserts that before writing.
"""

import os
import pathlib

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.txt"
MAX_CHARS = 250


def review() -> str:
    """Return the review exactly as written, no trailing newline."""
    text = SOURCE.read_text(encoding="utf-8").strip("\n")
    assert text.strip(), "review is empty or only white space"
    assert len(text) <= MAX_CHARS, f"review is {len(text)} characters"
    return text


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(review(), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
