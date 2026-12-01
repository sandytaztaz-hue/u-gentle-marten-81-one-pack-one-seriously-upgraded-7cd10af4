#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a mala peanut and black-vinegar upgrade recipe for one single
pack of instant noodles to /output/entry.txt. Deterministic: the same
text is written on every run.
"""

import os

ENTRY = """MALA PEANUT & BLACK-VINEGAR BOWL

BROTH: 1 tsp chilli crisp, 1 tbsp peanut butter, 1 tsp sesame oil, 1 tsp black vinegar, whisked into the pack seasoning with 350 ml hot water.
PROTEIN: 80 g thin-sliced pork, seared 2 min on high heat.
VEG: 1 small bok choy, halved; 2 spring onions, sliced.
EGG: 1 egg, boiled 6.5 min, peeled, halved.
TOPPINGS: 1 tsp crispy garlic, 1 tsp sesame seeds.

1. Boil 500 ml water; cook egg 6.5 min, cool. 2. Same pot: boil noodles 2 min on high, drain, rinse. 3. Whisk broth items into 350 ml hot water in the bowl. 4. Sear pork 2 min on high; blanch bok choy 30 sec. 5. Add noodles, then pork, bok choy, egg, spring onion, garlic, sesame.

VARIATIONS: swap pork for 100 g firm tofu, fried 3 min a side; or add 1 tsp Sichuan peppercorn oil for a tingle.
TIPS: cook noodles apart to keep the broth rich; pull noodles 30 sec early; they finish in the broth, never soggy; taste first, add vinegar last so the acid stays bright."""


def main():
    text = ENTRY
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry length %d outside the 1-1000 gate" % len(text))
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    # Write the entry verbatim: no trailing newline is added, so the
    # file holds exactly the ENTRY string, byte for byte.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
