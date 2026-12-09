#!/usr/bin/env python3
"""Wi-Fi password joke entry for make.fun.

Selection rationale: the password itself is the joke — 'NoInternetForYou'
works as a self-fulfilling denial, so typing it in correctly still leaves
you refused. That makes the password both the setup and the punchline,
giving the shortest and most surprising turn among the candidates:
you succeed at entering it, and Dad is technically still right.
"""

import os

TEXT = "Dad set the Wi-Fi password to 'NoInternetForYou' — type it in and technically he's still right."
LINE = TEXT


def validate(text: str) -> str:
    """Validate the entry text and return it unchanged.

    Rules: must be a single line, 1 to 140 characters long, and must
    not consist only of whitespace.
    """
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry text must be between 1 and 140 characters")
    return text


def main() -> None:
    text = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
