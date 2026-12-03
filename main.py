#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — entry program.

Writes one line, under 160 characters, to /output/entry.txt.
Hardened: validates the sealed gate locally (1-159 chars, UTF-8,
single clean line, no edge padding, first-person boss excuse), then
writes the line byte-exactly. Deterministic across runs.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my cat sat on my laptop and sent my resignation, "
    "so I spent the morning formally un-resigning."
)


def validate(line: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 159 characters, not only white space.
    data = line.encode("utf-8")
    assert data.decode("utf-8") == line
    assert 1 <= len(line) <= 159, f"char count {len(line)} outside 1..159"
    assert line.strip(), "line is only white space"
    # Single clean line: no newline, no edge padding.
    assert "\n" not in line and "\r" not in line
    assert line == line.strip(), "edge padding present"
    # Brief-specific: first-person late-to-work excuse addressed to a boss.
    assert line.startswith("Sorry I'm late"), "must open as a lateness excuse"
    assert "my cat" in line and "resignation" in line
    assert line.endswith("formally un-resigning.")
    return data


def main() -> None:
    data = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
