#!/usr/bin/env python3
"""Petty line entry for make.fun (Python 3.13, standard library only).

Writes one line, the pettiest thing a piece of software ever did to a
person, to entry.txt in the harness output directory. No network, no
randomness, no input files: the text is a constant, so two runs write
identical bytes.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys
from pathlib import Path

LINE = "The 'forgot password' link emailed me a new password, then expired it for being too old."


def gate_problems(text: str) -> list[str]:
    """Every gate limit the line breaks, per the competition rules."""
    problems: list[str] = []
    if not 1 <= len(text) <= 140:
        problems.append(f"line is {len(text)} characters, outside 1-140")
    if not text.strip():
        problems.append("line is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("line is not a single line")
    return problems


def main() -> int:
    problems = gate_problems(LINE)
    if problems:
        for problem in problems:
            print(f"main.py: {problem}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8", newline="")
    print(f"main.py: wrote entry.txt ({len(LINE)} characters) to {target}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
