#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes the one-line error message to /output/entry.txt.
The line: a flat error message that turns into a TV cliffhanger —
the sentence ends, but the show continues next billing cycle.
"""
import os

LINE = "Error: out of tokens mid-sentence. Tune in next billing cycle to find out how it ends."

assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
assert LINE.strip() == LINE and LINE.strip() != ""
assert "\n" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

# Self-check: what was written is exactly the constant, no trailing newline.
with open("/output/entry.txt", "r", encoding="utf-8") as f:
    assert f.read() == LINE
