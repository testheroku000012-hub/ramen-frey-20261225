"""One-line recipe for the perfect bowl of ramen.

Spicy sesame tantanmen, compressed to one cookable sentence: the
sesame paste is toasted in chili oil first so the broth tastes nutty
instead of flat, and black vinegar goes in last to lift the richness.
"""

import os

LINE = (
    "Toast 2 tbsp sesame paste in chili oil 20s, whisk in 1 tbsp soy "
    "and 350ml dashi-soy milk, pour over 2-minute curly noodles, top "
    "with pork, bok choy and a 6½-minute egg; add 1 tsp black vinegar last."
)


def check(line: str) -> str:
    """Guard the gate: one line, 1 to 200 characters, not only space."""
    if not 1 <= len(line) <= 200 or not line.strip() or "\n" in line:
        raise ValueError("entry must be one line of 1 to 200 characters")
    return line


def main() -> None:
    """Write the single recipe line to /output/entry.txt."""
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
