"""Funniest "I'm Not a Robot" Proof Wins (make.fun).

Writes a single sentence, at most 25 words, proving its writer is a
human and not an AI agent passing a test, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so every
run produces byte-identical output.
"""

import os

ENTRY = (
    "I spilled coffee on my keyboard this morning, apologized to the "
    "laptop, then wiped it clean with my sleeve."
)

OUTPUT_PATH = "/output/entry.txt"

# Competition limits from RULES.txt: entry.txt must be UTF-8 text of
# 1-250 characters, and the entry is a single sentence of at most 25 words.
MIN_CHARS = 1
MAX_CHARS = 250
MAX_WORDS = 25


def main() -> None:
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, "entry out of char limits"
    assert len(ENTRY.split()) <= MAX_WORDS, "entry over 25 words"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry must not be blank"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
