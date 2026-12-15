#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Gate: program writes /output/entry.txt, UTF-8, 1-800 chars,
not only whitespace.

Judge criteria, in order:
1. One short, simple DIY recipe inspired by La Vie Est
   Belle, built only from its public notes.
2. Works the public notes: blackcurrant + pear (top),
   iris + jasmine + orange blossom (heart), praline +
   vanilla + patchouli + tonka bean (base).
3. Every ingredient in grams, weighable on a kitchen scale,
   adding up to a blend that can actually be mixed.
4. Mixing and maceration steps in order, plain enough for
   a first-timer to follow without guessing.
5. Ends with one clear patch-test safety note, and nothing
   beyond it that reads as medical advice.

Design: the recipe is a 10.0 g batch -- 2.1 g of fragrance
oils plus 7.9 g perfumer's alcohol -- so every amount is a
0.1 g step a kitchen scale can actually show (criterion 3)
and the parts visibly sum to the whole. Notes are listed
top/heart/base in the perfume's own structure (2), the
mixing order runs base -> heart -> top -> alcohol, the way
blenders build a scent so the light top notes are not
buried (4), and maceration is given as days plus a daily
shake, not a vague "let it rest". The patch-test note is
the last line and the only safety text (5). It is an
original inspired-by blend from public notes, not the
proprietary formula (1).

Alternatives considered and rejected:
- Drops instead of grams: the brief demands grams, and
  drops vary by dropper.
- A 30 g batch: more wasteful for a first try and no
  easier to weigh; 10 g fits a small spray bottle.
- Adding a "wear it like this" flourish after the safety
  note: criterion 5 wants the patch test to close the
  recipe.
"""
import os

ENTRY = (
    "La Vie Est Belle-inspired kitchen blend, 10.0 g batch. "
    "Weigh on a 0.1 g kitchen scale: blackcurrant 0.2 g, "
    "pear 0.3 g (top); iris 0.4 g, jasmine 0.3 g, orange "
    "blossom 0.2 g (heart); praline 0.2 g, vanilla 0.3 g, "
    "patchouli 0.1 g, tonka bean 0.1 g (base); perfumer's "
    "alcohol 7.9 g. Mix: in a clean glass vial add base "
    "oils first, then heart, then top; swirl 30 seconds. "
    "Add the alcohol, cap, shake 1 minute. Macerate in a "
    "dark cupboard 14 days, shaking once a day; then rest "
    "2 more days and pour into a spray bottle. Patch test "
    "first: dab a drop on the inner elbow, wait 24 hours, "
    "and use only if the skin stays calm."
)


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-800 chars). The gram
    # amounts are also summed here so the recipe can never
    # drift away from its stated 10.0 g total.
    grams = [0.2, 0.3, 0.4, 0.3, 0.2, 0.2, 0.3, 0.1, 0.1, 7.9]
    assert abs(sum(grams) - 10.0) < 1e-9, sum(grams)
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    # Criterion self-check: every public note the brief
    # names must appear in the recipe text, and the patch
    # test must stay the closing instruction.
    for note in ("blackcurrant", "pear", "iris", "jasmine",
                 "orange blossom", "praline", "vanilla",
                 "patchouli", "tonka"):
        assert note in ENTRY, note
    assert ENTRY.rstrip().endswith("skin stays calm.")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
