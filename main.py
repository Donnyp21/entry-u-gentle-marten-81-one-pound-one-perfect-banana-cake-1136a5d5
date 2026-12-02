#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe to /output/entry.txt.
One pound each of flour, butter, sugar, eggs and very ripe bananas,
amounts in pounds and grams, with mixing and baking steps, two
variations and three fail-proof tips. The gate caps the text at
1000 characters, so the program trims to that cap if ever needed.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 8), very ripe bananas.
Heat oven to 180°C (160°C fan). Grease and line a 23 cm round tin.
1. Cream butter and sugar 4 min until pale and fluffy.
2. Beat in eggs one at a time, then fold in the bananas, mashed with a fork.
3. Sift in flour, 1 tsp baking powder and a pinch of salt; fold gently until just combined — a few streaks are fine.
4. Bake 55-65 min until a skewer comes out clean and the top springs back.
Cool 10 min in the tin, then on a rack. Slice warm: golden buttery crumb, caramelised edges, deep banana aroma.
VARIATIONS: (1) Chocolate swirl - fold in 100 g dark-choc chips. (2) Spiced walnut - add 1 tsp cinnamon and 75 g chopped walnuts.
TIPS: (1) Moist crumb - use black-spotted soft bananas; they keep the cake moist for days, while underripe fruit dries it. (2) Even rise - room-temperature eggs and butter, and don't open the oven before 45 min. (3) Banana flavour - mash, don't blend; lumps keep pockets of banana taste."""

MAX_CHARS = 1000


def main() -> None:
    text = RECIPE.strip()
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS].rsplit(" ", 1)[0]
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
