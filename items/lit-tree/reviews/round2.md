# Review round 2: lit-tree

Looked at: all pictures in renders/, scripts/build.py, item.json, the line in restaurant/pieces.py, stones() in _shared/eatery.py; the trunk lights, wire and pebbles measured on the saved model

## Earlier problems
1. Trunk lights in one straight row: fixed. The eight lights go round the trunk (-70, -12, 46, 109, 161, -139, -62 and -13 degrees) and show from every side.
2. Light wire inside the wood: fixed. The wire winds visibly round the bark and every light sits on it.
3. Leaves like flat paper plates: fixed. They are narrow, pointed and hang down; the crown is full.
4. Pebbles like popcorn: partly fixed, see Problems.

## Problems
1. (low) In the close picture many pebbles are still melted together in twos and threes, like peanuts, with dark earth showing between them all over the bed. Evidence: 03_closeup_bed. Measured: 663 stones about 34 mm long, but half of them have their neighbour's middle 25 mm away or less, the closest 8 mm. The second layer in stones() does not look at where the first layer lies, and it is only .42 of a radius higher. Change: let the second layer refuse a place closer than 1.35 radii to a stone of the first layer, and lift it .55 of a radius; for this bed also make the earth a lighter grey-beige, for example #a39a8b, so that the gaps do not stand out.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The pebbles lie side by side and no longer melt together, and the earth under them is a light grey. Seen in the new final pictures.

Verdict: PASS
