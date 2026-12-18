"""One Line: The Fridge at Midnight.

Writes exactly one sentence about opening the fridge at midnight
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "Opening the fridge at midnight is just speed-dating leftovers: "
    "the soup is too clingy, the salad too earnest, and I still go "
    "home with shredded cheese straight from the bag."
)

MAX_CHARS = 280  # kit gate: one sentence, 1-280 characters


def render() -> str:
    """Return the entry line, refusing anything outside the gate."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")


if __name__ == "__main__":
    main()
