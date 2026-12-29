# covered-chair: review round 1

Verdict: **FIX**. The bow and sash are good. The cover needs to hang like cloth.

Looked at: all renders, `item.json`, `scripts/build.py`, `check_item.py`, and `covered-chair.glb` measured in Blender. Compared with the reference. Sizes are metres with Z up, as in `build.py`, unless it says three.js.

`check_item.py`: PASS, 7 parts, 75,754 triangles, 1.92 MB. The 260 open edges are the hem on the floor, which is right.

## Findings

1. **should: The back of the cover pinches in at seat height, as if it were a moulded shell.**
   - Where: Pictures 02, 05 and 07: the rear face is at y .266 at z .70, goes in to .220 at z .42, then out to .252 at the floor. The outline from behind also has a kink at z .46. Cloth held only by the sash would fall almost straight from there.
   - Fix: Below the sash (z under .65) keep the rear face at y .250 or more, easing to .262 at the floor. Do the same with the half width near the rear: .216 at z .65, growing evenly to .245 at the floor.
2. **should: The cover looks like smooth plastic, not satin.**
   - Where: Pictures 01 to 04: large even areas with no weave, creases or seams. The normal map strength is .06, so nothing of it shows.
   - Fix: Raise the normal strength to .20 with `uv=.10`. Add a stitched seam round the seat edge at z .488, about 1.5 mm proud, and one down each side of the back. Add three or four slanting pull creases 3 to 5 mm deep from each front seat corner. The present ones are only 2.2 mm.
3. **should: There is no hem at the floor.**
   - Where: Pictures 01 and 03: the cloth stops as a bare edge with no thickness.
   - Fix: Add a hem line: a 1 mm step 18 mm above the floor. Fold the edge 4 mm inwards, so that the cloth shows some thickness.
4. **nice: The top is a plain half round.**
   - Where: The reference has a crown shape with a soft peak in the middle and sloping shoulders.
   - Fix: Lift the middle of the crown by 12 to 15 mm and lower the shoulders by 10 mm.
5. **nice: The cover is a hair lower than the chair it is made for.**
   - Where: The cover's top is at .9348 and `banquet-chair` is .935 tall, so the two cannot be used together.
   - Fix: Make the cover .945 tall.
6. **nice: The satin looks close to leather on the sash.**
   - Where: Pictures 02 and 03: narrow, hard highlights on the band.
   - Fix: Raise the sash's roughness from .36 to .45, and make its pleats uneven: 1 to 4 mm deep instead of an even 2.2 mm.

## Checked and fine

- The sash sits on the cover all the way round and the cover does not show through it. The bow is at the rear, and its tails hang 11 mm or more clear of the cover.
- Size 0.55 x 0.62 x 0.94 m with the seat at 0.50 is right for a covered party chair. The text is true and plain.
