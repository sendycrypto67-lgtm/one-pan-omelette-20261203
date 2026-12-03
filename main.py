"""One Pan, One Perfect Omelette (u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93).

Writes one complete omelette recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, standard library only.
The text is fixed, so repeated runs are byte-identical.
"""
import os

ENTRY = """BROWN-BUTTER OMELETTE WITH CHEDDAR AND CHIVES (serves 1)
Beat 3 large eggs with 2 tbsp milk and 1/4 tsp salt for 15 seconds, just until the yolks break.
Melt 1 tbsp butter in an 8-inch nonstick pan over medium heat until it turns amber and smells like toasted hazelnuts, about 1 minute.
Pour in the eggs and stir with a spatula for 15 seconds, then stop and let the bottom set for 40 seconds. Add 1/4 cup grated sharp cheddar and 1 tbsp snipped chives to one half, fold over, and rest 30 seconds off the heat.
VARIATIONS: (1) Kimchi and cheddar: swap the chives for 2 tbsp chopped kimchi, squeezed dry. (2) Mushroom and thyme: saute 4 sliced mushrooms in the butter first, then pour the eggs over them.
TIPS: (1) Brown butter is the flavour; pale butter is just grease. (2) Stop stirring while the eggs still look wet: they set in the fold. (3) Medium heat, never high: high heat browns the eggs and turns them rubbery."""


def main():
    # Gate: UTF-8 text of 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    assert ENTRY.encode("utf-8")
    # Brief completeness: exact amounts, times and heat, two variations,
    # three tips — all must survive any future edit of ENTRY.
    assert "3 large eggs" in ENTRY and "1 tbsp butter" in ENTRY
    assert "medium heat" in ENTRY and "seconds" in ENTRY
    assert "VARIATIONS: (1)" in ENTRY and "(2)" in ENTRY
    assert "TIPS: (1)" in ENTRY and "(3)" in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY  # verify what the grader will read


if __name__ == "__main__":
    main()
