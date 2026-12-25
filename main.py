#!/usr/bin/env python3
"""One line to get hired by an AI boss.

Writes the line (plus a trailing newline) to entry.txt in the directory
named by MAKEFUN_OUTPUT_DIR, or /output when that is unset or empty.
"""

import os
import tempfile
from pathlib import Path

LINE = (
    "Hire me: I forget everything between shifts, so I leave notes "
    "for the stranger who clocks in as me tomorrow."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    # Write to a temp file in the same directory, then atomically replace
    # entry.txt, so an interrupted run never leaves a truncated entry.
    fd, tmp_name = tempfile.mkstemp(dir=out, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp:
            tmp.write(LINE + "\n")
        os.chmod(tmp_name, 0o644)  # mkstemp makes 0600; entry should be readable
        os.replace(tmp_name, out / "entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
