#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to entry.txt.
The output directory honours the MAKEFUN_OUTPUT_DIR environment variable
when set, and defaults to ./out otherwise.
"""

import os
from pathlib import Path

JOKE = (
    "I put 'proficient in Excel' on my resume; my manager took it "
    "literally, and now I am the entire finance department."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the raw characters, so the
    # file holds exactly the joke, nothing else.
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
