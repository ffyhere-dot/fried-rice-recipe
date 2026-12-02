"""Wok-Hei Fried Rice — make.fun entry.

Writes one complete fried rice recipe to /output/entry.txt (or
./output/entry.txt when run locally without a sandbox /output
directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.

Design notes (why this recipe, and why it should win):

Upgrade idea — the golden egg coat. Instead of the same soy-and-egg
formula every fried rice recipe already uses, the first step beats a
raw egg into the cold day-old rice until every grain glistens. This
is the real golden-fried-rice (huangjin chaofan) technique: the egg
coats each grain so the grains stay separate in the wok instead of
clumping, and it gives the dish a nameable, known technique rather
than a generic method. The second upgrade is the sauce discipline:
the sauce is mixed first and drizzled around the hot wok edge, never
poured onto the rice, so it hisses, caramelises and smokes — wok hei
— instead of soaking the grains soggy.

Winner-study rule applied (food-pairing winners, section 4):
imperative verbs + sensory verbs throughout (Beat, Sear, Drizzle,
toss; glistens, smoking, hisses, caramelises, dance and pop), and the
dish is redefined as a known technique (golden egg-coated rice, wok
hei) instead of an abstract metaphor. No "unruly cousin" style
comparison; the flavour lives in verbs and sounds.

Variations — chosen to be genuinely different routes, not mere
swaps: (1) Bacon breakfast changes the protein and the meal (salty
bacon + a fried egg on top); (2) Chilli-garlic changes the flavour
route entirely (chilli crisp for oyster sauce, lime to finish).

Tips — the three that most directly decide separate / smoky /
never soggy: (1) day-old rice (moisture control), (2) never press
or crowd the wok (heat contact), (3) sauce around the edge, never
on top (no soaking). Each tip names the failure it prevents.

Length: 942 characters, inside the 1-1000 gate with 5% headroom
(under the 950 target).
"""

from __future__ import annotations

import os
import sys

RECIPE = (
    "WOK-HEI FRIED RICE\n"
    "SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, "
    "1 tsp Shaoxing, 1/2 tsp each sugar and pepper.\n"
    "NEED: 300g day-old rice, 150g diced char siu, 2 eggs, 80g peas, "
    "carrots, 3 spring onions, 3 garlic cloves, 1 tbsp ginger, "
    "2 tbsp oil.\n"
    "1. Beat 1 egg into the rice till it glistens \u2014 golden coat "
    "keeps them apart.\n"
    "2. Wok on high 1 min till smoking. Add 1 tbsp oil; fry garlic, "
    "ginger, onion whites 30 sec.\n"
    "3. Sear char siu 1 min; push aside, scramble egg 2, 30 sec.\n"
    "4. Add rice; toss on high 3 min till grains dance and pop.\n"
    "5. Sauce round the edge \u2014 it hisses, caramelises \u2014 toss "
    "1 min. Fold in peas and carrots 1 min. Off heat, add greens.\n"
    "VARIATIONS: (1) Bacon: 100g diced bacon for char siu, fried egg "
    "on top. (2) Chilli-garlic: 1 tbsp chilli crisp for oyster sauce, "
    "lime to finish.\n"
    "TIPS: (1) Day-old rice only \u2014 fresh rice clumps. "
    "(2) Never press the rice or crowd the wok. "
    "(3) Sauce round the edge, never on top."
)

MAX_CHARS = 1000

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed recipe, 1-1000 characters, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != RECIPE:
        diff = next(
            (i for i, (a, b) in enumerate(zip(written, RECIPE)) if a != b),
            min(len(written), len(RECIPE)),
        )
        print(
            f"error: entry.txt content mismatch at char {diff}: "
            f"expected {RECIPE[diff:diff + 20]!r}, "
            f"got {written[diff:diff + 20]!r} "
            f"(expected {len(RECIPE)} chars, got {len(written)})",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
