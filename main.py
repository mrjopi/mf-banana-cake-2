#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- entry program (Python standard library only).

Writes one complete classic banana cake recipe to /output/entry.txt:
one pound each of flour, butter, sugar, eggs and very ripe bananas,
every amount repeated in grams, mixing and baking steps with times and
temperatures, two variation ideas and three fail-proof tips. 998 chars,
under the 1000 cap.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
"""
import os
import sys

ENTRY = "ONE-POUND BANANA CAKE — 1 lb (454 g) each: flour, butter (20°C), sugar, eggs (about 8), very ripe bananas (4, skins black); 1 tsp baking powder, soda, vanilla; 1/2 tsp salt. Oven 175°C (350°F); line a 23 cm loaf pan. Roast peeled bananas 10 min — flavour doubles. Cream butter and sugar 4 min until pale; beat in eggs one at a time, then vanilla. Mash the bananas; fold in with the dry goods in 3 turns, 12 folds max — stop with 2 streaks left. Bake 55–65 min, middle rack; done when a skewer comes out clean and the centre reads 93°C. Cool 10 min in the pan. VARIATIONS: 1) Brown the butter; add 100 g dark chocolate, 1 tsp espresso powder. 2) Fold in 60 g toasted coconut and lime zest; brush with rum. TIPS: 1) Moist: weigh everything; pull at 93°C, wrap warm in foil — steam keeps it damp 3 days. 2) Even rise: don't open the door before 40 min; a 23 cm pan, not 20 cm — too deep and it domes and cracks. 3) Flavour: only black-skinned bananas, roasted above; underripe fruit tastes of nothing."


def check_entry(entry):
    """Gate self-check: ENTRY must be 1-1000 chars, UTF-8, non-empty."""
    if not entry or not entry.strip():
        raise SystemExit("GATE FAIL: ENTRY is empty")
    if len(entry) > 1000:
        raise SystemExit("GATE FAIL: ENTRY is %d chars, cap is 1000" % len(entry))
    entry.encode("utf-8")
    return True


def main(argv):
    check_entry(ENTRY)
    if len(argv) > 1:
        out = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(out, encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise SystemExit("GATE FAIL: entry.txt does not match ENTRY")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
