#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — v2 entry.

Writes one complete Thai crispy omelette (kai jeow) recipe as plain text
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, deterministic, no network.
"""

import os
import sys

RECIPE = """Golden Lace Thai Omelette

Ingredients: 2 large eggs; 1 tsp fish sauce; 1 tsp cornflour; 1 tbsp water; 3 tbsp neutral oil; 2 spring onions, sliced; chilli sauce to serve.

1. Whisk eggs, fish sauce, cornflour and water for 20 seconds until smooth.
2. Heat the oil in a wok over high heat for 1 minute until shimmering.
3. Pour the egg in a thin stream from 30 cm above the pan; it puffs into lace in 10 seconds.
4. Fry 60 seconds until the edges are crisp and deep golden, then fold in half.
5. Cook 20 seconds more, drain 10 seconds, serve over rice.

Variations: (1) Pork: stir 2 tbsp minced pork and 1 sliced shallot into the egg first. (2) Corn: add 2 tbsp sweetcorn and more spring onion for a sweet crunch.

Tips: (1) The oil must be truly hot: a drop of egg should sizzle and puff at once. (2) Pour from high so the egg spreads thin and turns to lace. (3) Pull it out while the centre is still soft; it sets on the plate, never rubbery.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print("wrote %s (%d characters)" % (path, len(RECIPE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
