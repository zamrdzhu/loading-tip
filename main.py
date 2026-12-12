#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

Writes one loading-screen tip for surviving everyday adult life
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
"""

import os

TIP = (
    "Tip: Never sit on your bed 'for one minute' in work clothes; "
    "that's not resting, that's accepting the quest of waking at "
    "9pm dressed."
)


def main() -> None:
    # Gate self-check: sealed scorer requires 1-160 characters and
    # the brief asks for one sentence of at most 25 words.
    assert 1 <= len(TIP) <= 160, f"tip is {len(TIP)} chars"
    assert len(TIP.split()) <= 25, f"tip is {len(TIP.split())} words"
    assert TIP.strip(), "tip must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TIP)
    print(TIP)


if __name__ == "__main__":
    main()
