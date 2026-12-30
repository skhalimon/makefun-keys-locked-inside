#!/usr/bin/env python3
# Entry: Your Keys Locked Themselves Inside - one-sentence excuse.
# Coat pocket, latch, spare under the mat: the keys snitch.
import os
import sys
from pathlib import Path

LINE = (
    "We didn't lock you out; we were asleep in your coat pocket when "
    "the latch clicked, and honestly the spare under the mat has been "
    "freeloading for years."
)


def emit() -> None:
    if "\n" in LINE or not (1 <= len(LINE) <= 200):
        raise SystemExit("bad line")
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
