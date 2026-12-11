#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (1-140 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
Standard library only; no network.
"""

import os
from pathlib import Path

LINE = (
    "When a call times out, check if it landed before you retry: "
    "a timeout isn't a no, it's a maybe — and retrying a maybe sends it twice."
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
