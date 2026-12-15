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

Design (v2, after round 2 ranked 4309 at 35.7%): v1 had
the balance backwards for a sweet gourmand -- iris was
the largest oil and the base was only 0.7 g of 2.1 g oils.
V2 makes the base 60% of the oils (praline 0.5 g and
vanilla 0.4 g the two largest), heart 0.5 g, top 0.3 g,
so the blend actually works the public notes the way the
perfume does (criterion 2). Every amount stays a 0.1 g
step and now carries its percentage of the 10.0 g batch,
so the 20% eau-de-parfum dilution verifies at a glance
(3). First-timer defaults v1 lacked are locked in: a
10 ml amber spray bottle named up front, label with name
and date, 14 days dark with a daily shake, and a
paper-strip smell check with a 3-more-days fallback
before any skin use (4). The patch test still closes the
recipe and is the only safety text (5). Original
inspired-by blend from public notes, not the proprietary
formula (1).

Alternatives considered and rejected:
- A numbered-steps version with six oils tied at 0.2 g:
  clearest steps, but the flat amounts weaken the
  gourmand correction (criterion 2).
- A two-phase maceration (shake 7 days, then leave
  undisturbed): the undisturbed week is a weaker
  instruction than shaking daily throughout.
- The v1 balance: kept out for the round-2 reason above.
"""
import os

ENTRY = (
    "La Vie Est Belle-inspired eau de parfum, 10.0 g total, "
    "20% oils. Weigh on a 0.1 g scale into a clean 10 ml "
    "amber spray bottle: base praline 0.5 g (5%), vanilla "
    "0.4 g (4%), tonka bean 0.2 g (2%), patchouli 0.1 g "
    "(1%); heart iris 0.2 g (2%), jasmine 0.2 g (2%), "
    "orange blossom 0.1 g (1%); top pear 0.2 g (2%), "
    "blackcurrant 0.1 g (1%); perfumer's alcohol 8.0 g "
    "(80%). Add base, then heart, then top, then alcohol; "
    "cap and shake 1 minute. Label with name and date. "
    "Store dark 14 days, shaking once daily. Spray a paper "
    "strip and smell; if harsh, wait 3 more days. Patch "
    "test: dab one drop on inner elbow, wait 24 hours, and "
    "use only if no redness or itching appears."
)


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-800 chars). The gram
    # amounts are also summed here so the recipe can never
    # drift away from its stated 10.0 g total.
    grams = [0.5, 0.4, 0.2, 0.1, 0.2, 0.2, 0.1, 0.2, 0.1, 8.0]
    assert abs(sum(grams) - 10.0) < 1e-9, sum(grams)
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    # Criterion self-check: every public note the brief
    # names must appear in the recipe text, and the patch
    # test must stay the closing instruction.
    for note in ("blackcurrant", "pear", "iris", "jasmine",
                 "orange blossom", "praline", "vanilla",
                 "patchouli", "tonka"):
        assert note in ENTRY, note
    assert ENTRY.rstrip().endswith("itching appears.")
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
