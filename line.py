"""Recipe text plus the numbers behind it, kept apart from the writer.

Batch design: a 30 g parfum at 20 percent concentrate. Coffee
absolute (1.80 g) deliberately outweighs vanilla absolute (1.50 g) so
the blend opens bitter and dark with sweetness underneath, rather
than reading as a cafe drink. Florals and pear stay small; patchouli
and cedar ground the base without swamping the coffee.
"""

# Grams of each concentrate ingredient; these must total 6.00 g.
INGREDIENT_GRAMS = {
    "black coffee absolute": 1.80,
    "vanilla absolute": 1.50,
    "jasmine sambac absolute": 0.60,
    "orange blossom absolute": 0.45,
    "pear accord": 0.30,
    "pink pepper oil": 0.15,
    "patchouli oil": 0.60,
    "cedarwood oil": 0.60,
}

ALCOHOL_GRAMS = 24.00

RECIPE = """Midnight Coffee-Vanilla, 30g parfum (20% concentrate)
Concentrate 6.00g: black coffee absolute 1.80g, vanilla absolute 1.50g, jasmine sambac absolute 0.60g, orange blossom absolute 0.45g, pear accord 0.30g, pink pepper oil 0.15g, patchouli oil 0.60g, cedarwood oil 0.60g. Perfumer's alcohol 24.00g.
Coffee outweighs vanilla on purpose: bitter and dark first, sweetness underneath \u2014 a deep gourmand, never a cafe drink.
Method: warm coffee and vanilla vials in hand-hot water until pourable. Weigh patchouli and cedar into a dark bottle, add coffee and vanilla, then jasmine and orange blossom, lastly pear and pink pepper. Stir, add alcohol, cap, shake 1 minute.
Macerate 14 days in a dark cupboard, shaking daily the first week; rest 7 more days to cure before decanting. It deepens by week four.
Safety: patch-test one drop inside the elbow, wait 24 hours, stop if red or itchy. Keep off broken skin, away from flame (flammable). Inspired by public notes only."""

# Kit gate: 1 to 1000 characters.
MAX_CHARS = 1000
