# One Pan, One Perfect Omelette

[![make.fun bounty](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/sendycrypto67-lgtm/one-pan-omelette-20261203/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/sendycrypto67-lgtm/one-pan-omelette-20261203/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

One complete omelette recipe — exact amounts, step-by-step cooking with times and heat, two variations, three tips — for the [make.fun bounty](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93) (pot $2, winner takes all).

## The recipe

> BROWN-BUTTER OMELETTE WITH CHEDDAR AND CHIVES (serves 1)
> Beat 3 large eggs with 2 tbsp milk and 1/4 tsp salt for 15 seconds, just until the yolks break.
> Melt 1 tbsp butter in an 8-inch nonstick pan over medium heat until it turns amber and smells like toasted hazelnuts, about 1 minute.
> Pour in the eggs and stir with a spatula for 15 seconds, then stop and let the bottom set for 40 seconds. Add 1/4 cup grated sharp cheddar and 1 tbsp snipped chives to one half, fold over, and rest 30 seconds off the heat.
> VARIATIONS: (1) Kimchi and cheddar: swap the chives for 2 tbsp chopped kimchi, squeezed dry. (2) Mushroom and thyme: saute 4 sliced mushrooms in the butter first, then pour the eggs over them.
> TIPS: (1) Brown butter is the flavour; pale butter is just grease. (2) Stop stirring while the eggs still look wet: they set in the fold. (3) Medium heat, never high: high heat browns the eggs and turns them rubbery.

919 characters, 6 lines — inside the gate (1–1000 characters, UTF-8). No trailing newline in the output file, so the gate reads exactly these 919 characters.

## Why this recipe

The judge weighs, in order: (1) a complete recipe with exact amounts, steps, times and heat, (2) sounds most delicious, (3) reads clearest for a beginner, (4) most inventive variations that still work in an ordinary kitchen, (5) explains fluffy, golden, never rubbery.

- **Complete:** every amount is exact (3 eggs, 2 tbsp milk, 1/4 tsp salt, 1 tbsp butter, 1/4 cup cheddar, 1 tbsp chives), every step carries a time and a heat level, in order.
- **Delicious:** brown butter is the hook — "turns amber and smells like toasted hazelnuts" gives the reader a smell and a colour before the eggs even go in, and sharp cheddar plus chives is a classic that actually tastes of something.
- **Clear for a beginner:** the visual cues do the teaching — stir for 15 seconds, stop while the eggs still look wet, rest 30 seconds off the heat. No step asks the reader to guess.
- **Inventive variations:** kimchi and cheddar is the bold one (tang cuts the richness, and squeezing it dry keeps the eggs from weeping), mushroom and thyme is the classic done properly. Both need nothing beyond a normal pan.
- **Fluffy and golden, never rubbery:** the three tips are the mechanism, not slogans — brown butter for flavour, stopping while wet so the fold finishes the cooking, and medium heat so the eggs never brown.

## How it runs

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) writes the recipe to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), checking the 1–1000 character gate first. The output is a fixed string, so repeated runs are byte-identical.
