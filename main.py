"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Writes a short DIY perfume recipe to /output/entry.txt. The blend is an
original kitchen-scale interpretation built only from the fragrance's
publicly listed notes; it is not the proprietary formula.
"""

import os

RECIPE = """Kitchen Perfumery: Inspired by La Vie Est Belle (original blend, not the proprietary formula)
Makes 30.00 g.
Top: blackcurrant absolute 0.30 g, pear accord 0.60 g.
Heart: iris butter 0.45 g, jasmine absolute 0.75 g, orange blossom absolute 0.60 g.
Base: praline accord 1.05 g, vanilla absolute 1.20 g, patchouli oil 0.45 g, tonka bean absolute 0.60 g.
Carrier: perfumer's alcohol 24.00 g.
1. On a 0.01-gram scale, weigh base, heart, then top into a clean glass bottle; stir gently.
2. Add alcohol, cap, shake 30 seconds.
3. Macerate 14 days in a dark cupboard, shaking daily; rest 48 hours, then decant into a spray bottle.
Safety: patch-test on inner elbow for 24 hours; stop if irritation occurs."""


def validate(text: str) -> str:
    """Return text unchanged if it fits the 1-800 character gate."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(RECIPE))


if __name__ == "__main__":
    main()
