#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry.

A small program that writes one short DIY recipe recreating the
Baccarat Rouge 540 scent at home from its public notes, to
/output/entry.txt. Pure Python standard library only.

The recipe is an original inspired-by blend built from the public
note list (saffron and jasmine on top; amberwood and ambergris in
the heart; fir balsam, cedar, sugar cane, ambroxan and oakmoss in
the base) — not a copy of the commercial formula. Proportions are
given in drops and millilitres, the concentrate adds up to a real
20% parfum dilution, and the maceration, wearing and storage steps
are ones a first-time home perfumer can actually follow.
"""

import os

# ---------------------------------------------------------------------------
# The recipe. Every material is a real perfumery material a home blender
# can buy from a hobby perfumery supplier (e.g. Perfumer's Apprentice,
# Creating Perfumes, Pell Wall). Dilutions marked 10% / 3% are the
# ready-bought diluted versions, so the drop counts below are the counts
# you actually count out of the bottle.
#
# Drop maths (the part that has to add up): 1 drop ~= 0.05 ml, so the
# 40 drops of concentrate below are ~2.0 ml. Topping up with 8 ml of
# perfumer's alcohol gives 10 ml of finished perfume at 20% — a true
# parfum strength, the same strength family as the original extrait.
# ---------------------------------------------------------------------------

RECIPE = """BACCARAT ROUGE 540 — HOME RECIPE (inspired-by, 10 ml parfum, 20%)

Materials: any hobby perfumery supplier; dilutions ready-bought.

CONCENTRATE — 40 drops (~2 ml). Add in this order, swirl after each:
Saffron absolute 10% — 4 drops: metallic-sweet sparkle.
Jasmine sambac absolute — 8 drops: white floral heart.
Ambroxan 10% — 10 drops: amberwood backbone.
Cedarwood Atlas — 6 drops: dry woody frame.
Fir balsam absolute — 5 drops: resinous depth.
Ambergris tincture 3% — 4 drops: salty warmth (ambrette seed oil if vegan).
Ethyl maltol 10% — 2 drops: spun-sugar sweetness.
Oakmoss absolute 10% — 1 drop only: earthy anchor (IFRA-limited).

DILUTE: top up with 8 ml perfumer's alcohol (190 proof) in a 10 ml amber bottle.

MACERATE: cap, shake daily, rest 4 weeks cool and dark. Chill 24 h, filter through coffee paper, rest 48 h.

WEAR: 2 sprays on warm skin (wrists, neck); lasts 8+ hours. Patch-test first; keep from sun and flame. Store cool and dark; use within a year.
"""

MAX_CHARS = 1000  # the sealed scorer's gate: 1 to 1000 characters


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "recipe is %d chars, must be 1-%d" % (len(text), MAX_CHARS)
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
