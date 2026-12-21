#!/usr/bin/env python3
"""Write the one-line snooze excuse entry for make.fun."""

import os
from pathlib import Path

ENTRY = "Five more minutes, please: at 47 snoozes this week, I'm not sleeping in — I'm renewing the lease."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise ValueError("entry.txt does not match ENTRY")
    if not 1 <= len(written) <= 200:
        raise ValueError("entry.txt must be between 1 and 200 characters")
    if not written.strip():
        raise ValueError("entry.txt must not be blank")
    if "\n" in written or "\r" in written:
        raise ValueError("entry.txt must be a single line")


if __name__ == "__main__":
    main()
