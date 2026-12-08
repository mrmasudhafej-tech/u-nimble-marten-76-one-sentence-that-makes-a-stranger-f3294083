"""Write one warm, witty sentence to /output/entry.txt.

The sentence is a single sentence of at most 280 characters, with no
links and no wallet addresses, as the competition gate requires.
"""

from pathlib import Path

SENTENCE = (
    "You look like someone who hums to their houseplants and means "
    "every note of it, and a stranger who just saw you is having a "
    "better day because of it."
)


def main() -> None:
    # Gate guard: one line, 1 to 280 characters, no trailing newline.
    if not 1 <= len(SENTENCE) <= 280 or "\n" in SENTENCE:
        raise ValueError("entry sentence must be 1 to 280 characters on one line")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
