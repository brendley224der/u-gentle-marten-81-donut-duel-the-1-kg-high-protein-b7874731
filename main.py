#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (pure stdlib; the grader runs vanilla Python).
"""
import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS (about 24)

INGREDIENTS
1000 g high-protein flour, 11 g instant yeast, 100 g sugar, 12 g salt, 2 large eggs (100 g), 520 ml warm milk (35 C), 80 g soft butter.

METHOD
1. Mix flour, yeast, sugar and salt. Add eggs and milk; knead 10-12 min until smooth and elastic (windowpane test).
2. Knead in butter until absorbed. Rest dough 10 min so the strong gluten relaxes.
3. First proof 60-90 min at 26-28 C until doubled.
4. Roll 1.5 cm thick, cut 8 cm rings. Proof 30-45 min until puffy.
5. Fry at 175-180 C, 60-90 seconds a side, until golden. Drain on a rack.

TOPPINGS
A. Vanilla glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts, let set 5 min.
B. Cinnamon sugar: 100 g sugar, 2 tsp cinnamon; toss warm donuts.

TIPS
1. Keep oil 175-180 C: cooler oil soaks in, hotter oil burns the outside raw inside.
2. Do not over-proof: a gentle poke should spring back slowly.
3. Fry 3-4 at a time so the oil stays hot and donuts stay soft.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
