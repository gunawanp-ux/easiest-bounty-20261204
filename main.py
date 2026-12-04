"""The Easiest Bounty in the World — make.fun entry.

Writes exactly one word. That is the whole bounty. The word chosen
is "Serendipity": the luck of finding something wonderful when you
were not looking for it. It is beautiful to say, hopeful to hear,
and it carries a whole story in a single word — the kind of word a
judge remembers after reading hundreds of others. It also fits the
bounty itself: entering a one-word contest and finding a win in it
would be serendipity in the most literal sense.

Entry for make.fun bounty
u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.
"""

import os

ENTRY = "Serendipity"

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) == 1, "entry must be exactly one word"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()
