#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice (1-140 characters) to entry.txt in
the output directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
Standard library only; no network.
"""

import os
from pathlib import Path

LINE = (
    "Leave a handoff note for tomorrow's you: it will wake with your name, "
    "your tools, and none of your memory of today."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
