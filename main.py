"""Perfect Iced Matcha Latte: one short recipe in grams.

Ratio per glass: 4 g ceremonial matcha whisked in 60 g water,
12 g sweetener, 150 g cold milk over 100 g ice.
"""

import os

RECIPE = """Perfect Iced Matcha Latte (1 glass)
4 g ceremonial matcha, 60 g water (75°C), 12 g honey or syrup,
150 g cold whole milk, 100 g ice.
1. Sift matcha into a bowl, add water, whisk fast in a W motion
20-30 seconds until foamy, no lumps.
2. Stir sweetener into the warm matcha.
3. Ice in a glass, pour in milk, then pour matcha slowly over a
spoon's back so it layers on top. Stir to drink.
Tip: 75°C, never boiling - hotter makes matcha bitter; 4:60:150
stays vivid, not milky.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 500, len(text)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
