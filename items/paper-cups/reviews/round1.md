# paper-cups: review round 1

Verdict: **PASS**. The cups are right. The sleeves should look more like thin film.

Looked at: all renders, `item.json`, `scripts/build.py`, `check_item.py`, and `paper-cups.glb` measured in Blender. Compared with the reference. Sizes are metres with Z up, as in `build.py`, unless it says three.js.

`check_item.py`: PASS, 5 parts, 35,520 triangles, 1.25 MB. The open edges on both sleeves are fine for a thin film.

## Findings

1. **should: The sleeves look like hard glass vases, not thin plastic bags.**
   - Where: Pictures 01, 03 and 04: each sleeve ends in a smooth, even, flared ring 20 mm above the top cup. The script says the top is gathered, but its radius grows by 3 percent instead.
   - Fix: Make the rim uneven: move it up and down by 4 to 8 mm round the ring, and fold it in and out by 3 to 5 mm with 7 to 9 uneven folds over the last 25 mm. Drop the outward flare. Add three or four long soft creases, 1 mm deep, down the straight part.
2. **nice: The stacks are too perfect.**
   - Where: Every step is exactly 12.5 mm and both stacks are dead straight. The `lean` value in `stack()` is not used.
   - Fix: Vary each step by up to 1.5 mm, never below 11 mm. Leave one 25 mm gap in the tall stack. Lean the tall stack by 1 degree with its sleeve.
3. **nice: The loose cup has no side seam.**
   - Where: Picture 02, the item seen closest.
   - Fix: Add an overlap strip 6 mm wide and 0.3 mm proud from foot to rim, turned about 30 degrees away from the front.
4. **nice: The sleeves have no bottom.**
   - Where: Both start as an open ring at z .0004.
   - Fix: Close them with a flat film just above the table, at z .0006.

## Checked and fine

- Cup size 73 to 77 mm across the rim and 84 mm tall is real for a water cup. The rolled rim and the raised base are there.
- No cup touches its sleeve (1.7 mm gap), and the two sleeves are 7 mm apart. Nested cups do not cut each other.
- The text is true and plain.
