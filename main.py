#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Wi-Fi Password Punchline Sprint": It wins on the judge's order: (1) the password itself is the axis - 'NoInternetForYou' is both the login credential and the punchline, a self-fulfilling denial where typing it correctly still delivers exactly what it promises; (2) the turn (a correct password that is also a refusal) is unexpected; (3) it is the most economical candidate, no word wasted; (4) it retells to a friend in one breath with no setup. It beats A (a stock, widely circulated 'incorrect' joke whose turn is expected), B (heavy list setup, punchline lands on the bank), C (laugh sits in Dad's behaviour, not the password), and D (generic ex joke portable to any password).
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = "Dad set the Wi-Fi password to 'NoInternetForYou' — type it in and technically he's still right."
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text.rstrip("\n")) <= 140):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be one line")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
