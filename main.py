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


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
