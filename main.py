"""Adulthood, Reviewed in One Sentence.

Entrypoint for the make.fun bounty
u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.

Reads the one-sentence product review of adulthood from entry.txt
in this repo and writes it, exactly and on a single line, to
/output/entry.txt.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY_PATH = os.path.join(HERE, "entry.txt")
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    with open(ENTRY_PATH, "r", encoding="utf-8") as f:
        sentence = f.read().strip()

    if not sentence:
        print("entry.txt is empty", file=sys.stderr)
        return 1
    if "\n" in sentence or "\r" in sentence:
        print("entry.txt must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(sentence.encode("utf-8")) <= 160:
        print("sentence must be 1-160 characters", file=sys.stderr)
        return 1
    if len(sentence.split()) > 25:
        print("sentence must be at most 25 words", file=sys.stderr)
        return 1
    # One sentence: exactly one sentence-terminating mark, at the end.
    terminators = sum(sentence.count(c) for c in ".!?")
    if terminators != 1 or not sentence.endswith((".", "!", "?")):
        print("sentence must be exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(sentence)
    print(sentence)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
