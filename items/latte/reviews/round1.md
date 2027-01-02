# Review round 1: latte
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, plus one extra view of the spoon

## Problems
1. (high) The rim of the saucer goes through the bowl of the spoon. Half of the spoon bowl hangs outside the saucer and below its edge. Evidence: 05_side, 06_top_down and 07_back (a line runs across the bowl); extra view from the right; spoon bowl reaches down to 10.5 mm, rim of the saucer at 16 mm. Change: move the spoon in so that its bowl lies on the saucer, with the middle of the bowl near (.055, .020), its lowest point on the saucer (for example the spoon at (.052, -.067, .0200), turned 1.51), and the handle resting on the rim at the front; then test that spoon, saucer and cup do not cross.
2. (low) The leaf looks printed, not poured, though the text says the opposite. It has thin straight stripes with hard edges, like a palm leaf, and two separate lobes at the top. Evidence: 02_closeup_leaf; the picture latte_leaf.jpg. Change: draw 5 or 6 wide, round, curved bands that sit close together, one heart at the top, and blur the edges by about 1 mm with a light brown between milk and coffee.

## Checked and fine
- Cup 9.6 cm wide and 6 cm high, saucer 14.9 cm, spoon 10.4 cm: real sizes for a latte bowl cup
- Cup stands in the ring of the saucer; coffee meets the cup all round and sits 6 mm under the lip
- Speckles are fine and even
- pieces.py line is correct; no moves

Verdict: FIX THEN PASS
