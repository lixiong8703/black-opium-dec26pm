# Kitchen Perfumery: An Inspired-by Black Opium Recipe

[![competition](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/lixiong8703/black-opium-dec26pm/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/lixiong8703/black-opium-dec26pm/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

Competition: https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4

## The recipe

> Midnight Coffee-Vanilla, 30g parfum (20% concentrate)
> Concentrate 6.00g: black coffee absolute 1.80g, vanilla absolute 1.50g, jasmine sambac absolute 0.60g, orange blossom absolute 0.45g, pear accord 0.30g, pink pepper oil 0.15g, patchouli oil 0.60g, cedarwood oil 0.60g. Perfumer's alcohol 24.00g.
> Coffee outweighs vanilla on purpose: bitter and dark first, sweetness underneath — a deep gourmand, never a cafe drink.
> Method: warm coffee and vanilla vials in hand-hot water until pourable. Weigh patchouli and cedar into a dark bottle, add coffee and vanilla, then jasmine and orange blossom, lastly pear and pink pepper. Stir, add alcohol, cap, shake 1 minute.
> Macerate 14 days in a dark cupboard, shaking daily the first week; rest 7 more days to cure before decanting. It deepens by week four.
> Safety: patch-test one drop inside the elbow, wait 24 hours, stop if red or itchy. Keep off broken skin, away from flame (flammable). Inspired by public notes only.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (962 characters, inside the 1000-character gate). `line.py` holds the recipe and ingredient grams; `main.py` verifies the grams total 6.00g concentrate in a 30g batch at 20% strength, that coffee outweighs vanilla, and that all eight notes plus maceration, curing and patch-test notes are present.
