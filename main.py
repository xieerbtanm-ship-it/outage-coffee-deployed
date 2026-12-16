#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes the single calm status line for this make.fun bounty entry
to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Service is down, engineers are awake, coffee is deployed, "
    "and updates will arrive faster than excuses."
)


def output_dir() -> Path:
    """Resolve the output directory, falling back to /output.

    A whitespace-only MAKEFUN_OUTPUT_DIR is treated as unset so a
    stray blank value never scatters entry.txt into a relative path.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured).expanduser() if configured else Path("/output")


def main() -> None:
    # Guard the bounty limit locally so an accidental edit that
    # pushes the line over 140 characters fails loudly, not silently.
    assert len(ENTRY_TEXT) <= 140, "entry exceeds the 140-character limit"
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    # Write the exact line with no trailing newline added.
    (target_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
