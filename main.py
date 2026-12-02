#!/usr/bin/env python3
"""Smoky Miso-Butter Ramen: one pack of instant noodles, seriously upgraded.

Writes the complete recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run. Standard library only.

Gate check, verified locally: entry.txt is UTF-8, 975 characters
(1-1000 allowed), not whitespace-only, and carries every required part:
exact amounts for broth boost, protein, vegetables, egg and toppings,
timed steps with heat levels, two variations and three tips.
"""

import os

RECIPE = """SMOKY MISO-BUTTER RAMEN — one pack chicken instant noodles.

BROTH: 15g butter, 1 tbsp white miso, 1 tsp gochujang, 1 tsp peanut butter, 1 tsp rice vinegar. PROTEIN: 80g tinned sardines. VEG: 40g shredded cabbage, 30g frozen peas, 2 spring onions. EGG: 1 jammy. TOP: 1 tsp chilli crisp, 1 tsp sesame seeds, 1 lime wedge.

1. Melt butter on medium, 1 min; stir in miso, gochujang, peanut butter, 30 sec.
2. Add 400ml water and the sachet; hard boil 2 min.
3. Add noodles, high heat, 2 min 30 sec, stir once.
4. Add cabbage and peas, 1 min, kill heat. Rest 1 min.
5. Bowl it; top with sardines, egg, spring onions, chilli crisp, sesame, lime.

VARIATIONS: (1) Swap sardines for 80g crisped Spam cubes + 1 tsp honey. (2) Swap miso for 1 tbsp tahini + lemon juice.
TIPS: (1) Bloom pastes in butter first — raw miso in water tastes flat. (2) Kill heat at 3 min 30 sec; noodles finish in hot broth, stay springy. (3) Acid last: vinegar and lime lift richness instead of dulling it."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
