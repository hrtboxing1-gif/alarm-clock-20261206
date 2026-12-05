#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Alarm Clock's Resignation Letter".

The program has one job: place the alarm clock's one-line resignation
letter into /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when
that is set). Standard library only; it talks to no network.
"""
import os
import sys
from pathlib import Path

LETTER = "I hereby resign, effective immediately: after 4,000 snoozes, I refuse to keep waking a man who treats 6 a.m. like a rumor."
LIMIT = 199


def die(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate(line):
    if not line.strip():
        die("the resignation letter is empty")
    if "\n" in line or "\r" in line:
        die("the resignation letter must fit on one line")
    if len(line) > LIMIT:
        die(f"the letter is {len(line)} characters; the limit is {LIMIT}")


def main():
    validate(LETTER)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LETTER, encoding="utf-8")
    if target.read_text(encoding="utf-8") != LETTER:
        die("the file just written does not round-trip")
    shipped = Path(__file__).resolve().parent.joinpath("entry.txt")
    if shipped.read_text(encoding="utf-8") != LETTER:
        die("entry.txt in this repository does not match the letter")
    print(f"wrote the {len(LETTER)}-character letter to {target}")


if __name__ == "__main__":
    main()
