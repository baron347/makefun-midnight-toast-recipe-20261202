"""The Midnight Toast Recipe Contest - make.fun entry (program/v1).

Writes a single 446-character toast recipe to /output/entry.txt.
Deterministic: no time, no randomness, no network, no environment input.
The output file holds exactly the recipe text, with no trailing newline,
so its character count is the recipe length (446, inside the 1-600 gate).

Recipe: one slice of bread + 4 ordinary pantry ingredients
(butter, soy sauce, honey, sesame seeds) + quick pan-fried steps.
"""

import os

RECIPE = (
    "Soy-Honey Butter Toast. Melt a knob of butter in a pan with a "
    "teaspoon of soy sauce and a teaspoon of honey until it foams and "
    "smells like caramel. Lay in one thick slice of white bread and fry "
    "one minute a side until lacquered and golden. Lift onto a plate, "
    "scatter a pinch of sesame seeds over the glaze, and eat at once "
    "while the edges are still crackling. Salty-sweet, buttery, faintly "
    "smoky - like the best corner of a midnight street stall."
)


assert 1 <= len(RECIPE) <= 600, "recipe must fit the 1-600 character gate"

# Brief compliance, checked at import time so a bad edit fails loudly
# instead of shipping an invalid entry: exactly one slice of bread and
# exactly four ordinary pantry ingredients (butter, soy sauce, honey,
# sesame seeds) named in the recipe text.
assert RECIPE.count("slice") == 1, "recipe must name exactly one slice of bread"
for _ingredient in ("butter", "soy sauce", "honey", "sesame seeds"):
    assert _ingredient in RECIPE, f"missing pantry ingredient: {_ingredient}"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
