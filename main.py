"""Late Again — the funniest one-line excuse for turning up late.

The excuse: a good deed that turns around on the teller. He stopped
to help a stranger find a lost car; the car was his.
"""

import os
from pathlib import Path

APOLOGY = "Sorry I'm late"
GOOD_DEED = "I stopped to help a man find his car"
REVERSAL = "it turned out we were both looking for mine"
LINE = f"{APOLOGY} — {GOOD_DEED}, and {REVERSAL}."


def main() -> None:
    if not (1 <= len(LINE) <= 159):
        raise SystemExit("line must be 1-159 characters")
    if "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("line must be a single clean line")
    # The reversal must stay intact: without it the excuse is only a delay.
    if REVERSAL not in LINE or GOOD_DEED not in LINE:
        raise SystemExit("line lost its reversal")
    # Byte budget: the artifact is the tie-break, keep it lean.
    if len(LINE.encode("utf-8")) > 120:
        raise SystemExit("line over byte budget")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    if target.read_text(encoding="utf-8") != LINE:
        raise SystemExit("read-back mismatch")
    print(LINE)


if __name__ == "__main__":
    main()
