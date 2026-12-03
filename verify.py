"""Verify entry.txt meets the bounty rules: 1-160 chars, <=25 words, one line."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    with open(os.path.join(HERE, "entry.txt"), "r", encoding="utf-8") as f:
        raw = f.read()
    sentence = raw.strip()
    chars = len(sentence.encode("utf-8"))
    words = len(sentence.split())
    single_line = "\n" not in sentence and "\r" not in sentence
    ok = 1 <= chars <= 160 and words <= 25 and single_line and sentence.strip() != ""
    print(f"sentence: {sentence}")
    print(f"chars: {chars} (1-160: {1 <= chars <= 160})")
    print(f"words: {words} (<=25: {words <= 25})")
    print(f"single line: {single_line}")
    print("OK" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
