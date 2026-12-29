FIX

Overall: believable size (0.84 x 0.56 x 0.86 m), good frame, hem and casters, nothing floats or cuts wrongly. The cloth is what gives it away. The repo check prints PASS.

## Must
None.

## Should
1. The bag looks like wicker, not canvas: about 40 threads over 0.35 m, so one thread is about 9 mm.
   Fix: `uv=.12` in place of `.35` on `bag` (3 mm), `nstr` .35.
2. The heap of sheets stands as a block with four sharp corners and a dark trench around it. From above, at z 0.70, the gap to the bag is 59 mm at the ends, 32 mm at the sides and 84 mm towards the corners, because the edge drops to z 0.59.
   Fix: `e = (1 - u**12) * (1 - v**12)`, edge drop `(1 - e) * .015` in place of `.05`, and in place of the two square roots: x = u * w / 2 * (1 - .046 * (u * v)**8), y = v * d / 2 * (1 - .072 * (u * v)**8), so the corners come 18 mm in and follow the bag. Bag inside is at x 0.391 and y 0.249 at the narrowest, so w = W - .066 and d = D - .072 still clear it. Not tried; check for `sheets` x `bag` afterwards.
3. The ridges have saw teeth along their crests, seen against the bag in the close-up. The crests are sharp folds from `abs()` on a 9 mm grid.
   Fix: `math.sqrt(n * n + .012)` in place of `abs(n)` in both `rid` and `fine`, and a grid of 130 x 90.

## Could
1. The heap reads as one lump. Two or three hems (a 3 mm raised strip, 25 mm wide, along a fold) or a sheet corner hanging 0.15 over the rim would say "sheets".
2. The bag bottom is 8 mm above the floor bars (0.166 against 0.158). A full bag would rest on them: lower the bottom rings by 7 mm.
