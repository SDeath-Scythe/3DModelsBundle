# wall-hanging-red: review round 1

Verdict: **FIX**. The frame and the weave hold up close, but the hanger is hidden and the colours or pattern are off.

Looked at: all renders, `item.json`, `scripts/build.py`, `check_item.py`, and `wall-hanging-red.glb` measured in Blender. Compared with the reference. Sizes are metres with Z up, as in `build.py`, unless it says three.js.

`check_item.py`: PASS, 6 parts, 3,248 triangles, 0.56 MB. The 144 open edges on `woven_panel` are fine for a flat sheet.

## Findings

1. **should: The hanger is buried inside the wood, so the back shows none.**
   - Where: `hanger_plate` is at z .751 to .761 and y -.0018 to -.0004. That is inside the solid top corner of the frame, whose back face is y 0. Picture 07 shows a bare back.
   - Fix: In `_shared/hanging.py` move the plate and ring down onto the back board: plate centre at z .715, y -.0011, and the ring just above it. Both then sit in the 1.8 mm recess and show. One change fixes both hangings.
2. **should: Orange stands out, and there is too little cream for a panel called red and cream.**
   - Where: Pictures 01 and 04. In the texture about 54 percent is red or near black, 28 percent cream and 18 percent orange. The reference has a pale cream and pink ground with red drawn on it, and no orange.
   - Fix: In `make_weaves.py` change the wide orange band to cream (#d6c5a6) and its dark flowers to red (#832325). Change the small orange diamonds to a soft pink (#c48a78). Aim for at least 50 percent cream.
3. **should: The frame corners have no joint, so the frame looks cast in one piece.**
   - Where: Picture 03: the colour and shine run round the corner without a line.
   - Fix: Build the frame as four bars cut at 45 degrees with a .3 mm bevel at each joint, or add a groove .4 mm wide and deep at each corner.
4. **nice: The wood shows no grain.**
   - Where: Pictures 02 and 03: a plain colour with a shine.
   - Fix: Use the walnut normal map at strength .15, with the grain along each bar. Each bar then needs its own texture direction, because the frame is turned 45 degrees.

## Checked and fine

- Sides of 0.56 m and 0.79 m from corner to corner match the reference. It hangs on its corner, with its back on y 0.
- The weave stays 7 mm or more behind the front of the frame. No faces flicker.
- The text is true and plain.
