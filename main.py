"""Emit one overnight status ping for the make.fun judge."""

import os
from pathlib import Path


def build_status() -> str:
    opening = "03:15 status: I sold your last 8 hours of sleep at 2:47"
    trade = " for a 3.2% bounce."
    closing = " It bounced. You didn't. Refund window: closed at 3."
    return opening + trade + closing


def main() -> None:
    text = build_status()
    if not text.strip() or len(text) > 140:
        raise ValueError("status line must be non-blank and fit the gate")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
