#!/usr/bin/env python3
"""make.fun entry: "Your Alarm Clock's Resignation Letter, In One Line"
(u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2).

Writes the one-line resignation letter to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
No network. The line is at most 199 characters per the bounty gate.
"""
import os
from pathlib import Path

ENTRY = "I hereby resign, effective immediately: after 4,000 snoozes, I refuse to keep waking a man who treats 6 a.m. like a rumor."

# The bounty gate rejects an entry that is empty or over 199 characters,
# so refuse to write one instead of shipping a bad file.
if not ENTRY or len(ENTRY) > 199:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 199")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY, encoding="utf-8")

# Self-check: the bytes just written must match the entry.txt shipped in
# this repository, so the program and the recorded entry can never drift.
recorded = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
if recorded != ENTRY:
    raise SystemExit("entry.txt in repo does not match ENTRY")
print(f"Wrote {len(ENTRY)} chars to {out_path}")
