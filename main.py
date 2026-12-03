"""One Pan, One Perfect Omelette — entry program.

Writes one complete omelette recipe as plain text to entry.txt.
Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
Stdlib only. Output goes to MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR.
"""

import os

RECIPE = """CRISPY THAI OMELETTE (KAI JEOW)
2 large eggs, 1 tsp fish sauce, 1 tsp rice flour, 40 g pork mince, 1 spring onion, sliced, 2 tbsp oil, jasmine rice to serve.
1. Whisk eggs, fish sauce and rice flour 20 seconds; stir in mince and onion. 2. Heat oil in a 20 cm pan over high heat until it shimmers and a drop of egg sizzles instantly, about 90 seconds. 3. Pour the egg from 30 cm high so it splatters into lace; fry 60 seconds without touching it. 4. Fold in half, fry 15 seconds more, slide onto rice.
VARIATIONS: (1) Crab and white pepper: swap mince for 50 g crab meat and a pinch of white pepper. (2) Tomato and basil: swap mince for 1 diced tomato and torn Thai basil.
TIPS: (1) The oil must be truly hot — cool oil soaks in and the edge never crisps; a shimmering surface and instant sizzle are the test. (2) Rice flour is the crisp-maker: it fries into a lace edge while the centre stays custardy. (3) Never flip it — one fold only; flipping breaks the lace and dries the middle."""


def validate_length(text):
    """Gate: entry must be 1 to 1000 characters (RULES.txt)."""
    if not (1 <= len(text) <= 1000):
        raise ValueError("entry length %d outside 1-1000 characters" % len(text))
    return text


def validate_format(text):
    """Gate: entry must be UTF-8 text, not only whitespace, no trailing newline."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    text.encode("utf-8")
    return text


def main():
    text = validate_format(validate_length(RECIPE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise RuntimeError("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
