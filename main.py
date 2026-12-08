#!/usr/bin/env python3
"""Entri make.fun: Viral AI One-Line Jokes (joke Python).

Program ini menulis satu baris joke ke /output/entry.txt.
Gate bounty: isi file harus 1-280 karakter, satu baris.
Joke di bawah ini 138 karakter.
"""

from pathlib import Path

JOKE = "Python is the only language where I can write a program in ten lines, spend three days fixing the indentation, and still call it readable."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
