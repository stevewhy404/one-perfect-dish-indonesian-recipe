#!/usr/bin/env python3
"""One Perfect Dish: Ayam Goreng Lengkuas (Galangal Fried Chicken).

Writes one concrete Indonesian recipe to /output/entry.txt.
Honours $OUTPUT_DIR / $MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

RECIPE = """AYAM GORENG LENGKUAS - Galangal Fried Chicken (Serves 4)

Golden, shatteringly crisp chicken buried under crunchy fried galangal crumbs you will eat straight off the plate.

Blend to a smooth paste: 150 g galangal, 6 garlic cloves, 4 candlenuts, 1 tsp turmeric, 1 tsp ground coriander, 2 tsp salt.

Rub the paste over 1 kg chicken pieces with 2 bruised lemongrass stalks, 3 bay leaves and 200 ml water. Simmer covered on medium-low heat for 25 minutes, until the chicken is tender and the liquid has nearly gone; the kitchen should smell warm and peppery.

Lift out the chicken and the spice crumbs; keep them separate. Heat oil to 175 C and fry the chicken 4-5 minutes until deep gold and crisp, the juices running clear when the thickest piece is pierced. Fry the crumbs 1-2 minutes until dry and crackling. Rest the chicken 2 minutes so the crust stays crisp.

Pile the chicken high, shower it with the crumbs, and serve hot with steamed rice and sambal."""

MAX_CHARS = 1000


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(text)} chars, outside 1-1000")
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    ) or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
