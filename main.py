"""Write the make.fun entry text to entry.txt.

Entry: Baccarat Rouge 540: Write the Home Recipe
(https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

The entry is an original inspired-by home recipe built only from the public
notes listed in the brief — saffron, jasmine, amberwood, ambergris, fir
balsam, cedar, sugar cane, ambroxan, oakmoss — plus perfumer's alcohol as
the neutral carrier. It gives materials and sources, proportions in drops,
the blending order, dilution to a wearable eau de parfum strength, a
maceration time, and apply/store notes.
"""

import os

ENTRY = """Baccarat Rouge 540 at home — an inspired-by blend (makes 10 ml)

What you need: saffron absolute, jasmine absolute, amberwood accord, ambergris accord, fir balsam absolute, cedarwood oil, sugar cane absolute, ambroxan (10% dilution), oakmoss absolute (10% dilution), and perfumer's alcohol. All are sold as small bottles by DIY perfumery suppliers such as Eden Botanicals, Creating Perfume, Perfumer's Apprentice, or Etsy and Amazon sellers.

Blend, base first, in a clean 10 ml glass bottle:
- Cedarwood oil, 5 drops
- Fir balsam absolute, 3 drops
- Oakmoss absolute 10%, 2 drops
- Ambroxan 10%, 3 drops
Then the heart:
- Amberwood accord, 6 drops
- Ambergris accord, 4 drops
- Sugar cane absolute, 2 drops
Then the top:
- Saffron absolute, 3 drops
- Jasmine absolute, 4 drops
Swirl gently, then top up with perfumer's alcohol to 10 ml — about 20% fragrance, a true eau de parfum strength.

Macerate: cap, label, and rest 4 weeks in a cool, dark place. Shake gently once a day for the first week, then leave it alone.

Apply: one or two sprays on pulse points (wrists, neck). Don't rub — let it dry on its own. Store upright, away from heat and light; use within 12 months. Patch-test on skin first, and keep oakmoss low: a little goes a long way."""


def emit() -> None:
    """Write ENTRY (plus a trailing newline) to entry.txt.

    The output is deterministic: the same bytes on every run, so two runs
    into different directories produce byte-identical entry.txt files.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    emit()
