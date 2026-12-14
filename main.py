#!/usr/bin/env python3
"""Write an inspired-by Coco Mademoiselle DIY perfume recipe to /output/entry.txt."""
import os

RECIPE = """Sunrise Over Grasse - inspired-by Coco Mademoiselle dupe (not the original), 10ml spray.

You need: 8ml perfumer's alcohol (or 190-proof vodka), 10ml dark spray bottle, dropper.

1. Base first: 4 drops patchouli, 2 vetiver, 3 vanilla extract, 4 white musk fragrance oil - the clean, earthy drydown.
2. Heart: 6 drops rose (May rose if you have it), 5 jasmine, 2 lychee fragrance oil. Lychee is my twist: just enough juicy lift so the rose never turns powdery.
3. Top: 8 drops sweet/Sicilian orange, 6 bergamot.
4. Top up with the alcohol, cap, shake 30 seconds. Rest in a dark drawer 48 hours, shaking daily; sprayable now, smoother by day 3 - no weeks-long maceration.

Patch-test first. Bergamot can sensitise skin in sun, so keep total oils around 15% and do not spray before sunbathing.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 800, f"gate: {len(text)} chars, need 1-800"
    assert text.strip(), "gate: whitespace only"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"OK gate: {len(text)} chars (1-800), UTF-8 -> {out}")


if __name__ == "__main__":
    main()
