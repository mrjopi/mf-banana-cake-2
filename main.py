#!/usr/bin/env python3
"""Banana cake entry for make.fun.

This program is the whole entry: it writes one classic banana cake
recipe to entry.txt. The recipe uses one pound each of flour, butter,
sugar, eggs and very ripe bananas, gives every amount in grams as
well, and carries mixing and baking steps with times and
temperatures, two variation ideas and three fail-proof tips, all
inside the contest's 1000-character cap.

Run it with: python3 main.py [output-path]
With no argument it writes to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 1000
OUTPUT_NAME = "entry.txt"

RECIPE = "ONE-POUND BANANA CAKE — 1 lb (454 g) each: flour, butter (20°C), sugar, eggs (about 8), very ripe bananas (4, skins black); 1 tsp baking powder, soda, vanilla; 1/2 tsp salt. Oven 175°C (350°F); line a 23 cm loaf pan. Roast peeled bananas 10 min — flavour doubles. Cream butter and sugar 4 min until pale; beat in eggs one at a time, then vanilla. Mash the bananas; fold in with the dry goods in 3 turns, 12 folds max — stop with 2 streaks left. Bake 55–65 min, middle rack; done when a skewer comes out clean and the centre reads 93°C. Cool 10 min in the pan. VARIATIONS: 1) Brown the butter; add 100 g dark chocolate, 1 tsp espresso powder. 2) Fold in 60 g toasted coconut and lime zest; brush with rum. TIPS: 1) Moist: weigh everything; pull at 93°C, wrap warm in foil — steam keeps it damp 3 days. 2) Even rise: don't open the door before 40 min; a 23 cm pan, not 20 cm — too deep and it domes and cracks. 3) Flavour: only black-skinned bananas, roasted above; underripe fruit tastes of nothing."


def gate(text):
    """Refuse anything the contest gate would refuse."""
    if not text.strip():
        raise SystemExit("gate: recipe is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "gate: recipe is %d chars, cap is %d" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")


def write_recipe(path):
    gate(RECIPE)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != RECIPE:
        raise SystemExit("gate: %s differs from RECIPE" % OUTPUT_NAME)


def main(argv):
    if len(argv) > 1:
        target = argv[1]
    else:
        target = os.path.join(
            os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), OUTPUT_NAME
        )
    write_recipe(target)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
