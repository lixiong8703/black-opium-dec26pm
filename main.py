#!/usr/bin/env python3
"""Write the perfume recipe, after proving its numbers agree.

The checks mirror the judge brief: all eight public notes present,
grams that add up to the stated concentrate, a 20 percent finished
strength, coffee outweighing vanilla, and the maceration, curing and
patch-test passages all in place inside 1000 characters.
"""

import os
import sys
from pathlib import Path

# Safe-path runs (python3 -P) drop the script directory, so add it back
# explicitly before importing the sibling module.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from line import ALCOHOL_GRAMS, INGREDIENT_GRAMS, MAX_CHARS, RECIPE

REQUIRED_PHRASES = (
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
    "Macerate 14 days",
    "cure",
    "patch-test",
    "24 hours",
    "flammable",
)


def verify() -> None:
    concentrate = round(sum(INGREDIENT_GRAMS.values()), 2)
    assert concentrate == 6.00, f"concentrate adds to {concentrate}g, not 6.00g"
    total = concentrate + ALCOHOL_GRAMS
    assert total == 30.00, f"batch totals {total}g, not 30g"
    strength = concentrate / total
    assert abs(strength - 0.20) < 1e-9, f"strength is {strength:.1%}, not 20%"
    coffee = INGREDIENT_GRAMS["black coffee absolute"]
    vanilla = INGREDIENT_GRAMS["vanilla absolute"]
    assert coffee > vanilla, "coffee must outweigh vanilla to stay bitter"
    for name, grams in INGREDIENT_GRAMS.items():
        assert f"{grams:.2f}g" in RECIPE, f"{name} grams missing from recipe text"
    lowered = RECIPE.lower()
    for phrase in REQUIRED_PHRASES:
        assert phrase.lower() in lowered, f"recipe is missing {phrase!r}"
    assert 1 <= len(RECIPE) <= MAX_CHARS, f"recipe is {len(RECIPE)} characters"


def main() -> None:
    verify()
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(RECIPE + "\n", encoding="utf-8")
    print(f"recipe ok: {len(RECIPE)} characters -> {destination}")


if __name__ == "__main__":
    main()
