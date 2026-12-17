# SPDX-License-Identifier: MIT
"""Midnight Pantry Rescue Recipe Card.

Writes one structured recipe card to /output/entry.txt.
"""
import os

CARD = """Crispy Chilli-Garlic Pantry Noodles (1 serving, 12 min)
Need: 80g noodles, 2 tbsp oil, 3 garlic cloves sliced thin, 1 tsp chilli flakes, 1 tbsp soy sauce, 1 tsp sugar, 1 tsp vinegar/lime, 1 egg, 2 tbsp peas/spring onion, pinch salt.
Ratio: oil:soy:sugar:acid = 2 tbsp:1 tbsp:1 tsp:1 tsp.
1. Boil noodles in salted water 1 min under packet time. Save 60ml noodle water; drain.
2. Cold pan + oil + garlic, medium heat 2-3 min to pale gold (not brown). Chilli flakes, 15 sec.
3. Off heat: soy, sugar, vinegar + 30ml noodle water. It should sizzle gently.
4. Noodles in; toss 60 sec on low, splashing water till glossy, not soupy. Peas in last 30 sec.
5. Push noodles aside, fry egg in same pan 90 sec; slide on top, spring onion over.
Pro tip: garlic from cold oil = sweet, not bitter. Too salty? +1 tsp sugar/lime, never more water.
Swap: 1 tbsp peanut butter (rich) or canned tuna (protein)."""


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(CARD)
    except OSError:
        # Fallback for local runs where /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(CARD)
    print(CARD)
    print(f"\n[{len(CARD)} characters]")


if __name__ == "__main__":
    main()
