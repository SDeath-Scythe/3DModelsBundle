# water-cooler: review round 1

Verdict: **FIX**. The bottle floats, and three smaller faults show close up.

Looked at: all renders, `item.json`, `scripts/build.py`, `check_item.py`, and `water-cooler.glb` measured in Blender. Compared with the reference. Sizes are metres with Z up, as in `build.py`, unless it says three.js.

`check_item.py`: PASS, 36 parts, 13,848 triangles, 0.48 MB, and a note of 112 open edges on `collar`.

## Findings

1. **must: The bottle floats above its collar.**
   - Where: The nearest point of `bottle` is 16 mm from `collar` and 10.5 mm from `top_cover`. In picture 03 the gap shows as dark patches round the neck.
   - Fix: Set `B = C - .0105`. Change the inside of the collar to follow the bottle: (.112, C+.022), (.106, C+.0255), (.085, C+.012), (.060, C+.003), (.060, C). Add a straight neck of radius .028 going .040 down, and a dark hole of radius .034 in `top_cover` for it. Measure again: the gap at the shoulder must be 0 to 1 mm.
2. **should: A cup does not fit under the taps.**
   - Where: The spouts end at z .702 and the drip grid is at z .628, so there is 74 mm. The matching `paper-cups` cup is 84 mm tall.
   - Fix: Lower the bottom of the bay: `Z1 = .540`, with `Z2` as it is. That gives 144 mm.
3. **should: The tap levers sink into the spouts when pressed.**
   - Where: Direction and pivot are right: turning +14 about three.js X moves the front tip down. But the lever starts only 0.5 mm above the spout, touches it at about 4 degrees and is 1.9 mm inside it at 14 degrees.
   - Fix: Raise both pivots by 2.5 mm, from `zt + .0185` to `zt + .0210`, and raise `child_catch` by the same. Add a short white stem of radius .005 between spout and lever, so that the lever does not seem to float.
4. **should: The white safety catch stays still while the hot lever turns through it.**
   - Where: `child_catch` hangs on the root. It cuts the hot lever at rest and at 14 degrees.
   - Fix: Make it a child of the `tap_lever_hot` pivot, at (0, -.0045, .0140) from the pivot.
5. **should: The finger groove on the lower door is a raised strip.**
   - Where: `panel_groove` stands 1.1 mm out from `lower_panel` (y -.1650 against -.1639).
   - Fix: Cut a real recess of .090 x .016 and 8 mm deep in the panel, with a dark grey back. Or drop the strip and leave an 8 mm finger gap along the top edge of the door.
6. **should: The collar is an open mesh with a seam on its inside edge.**
   - Where: The profile starts and ends at (.060, C) with two separate rings, which gives 112 open edges.
   - Fix: Merge the two rings by distance (1e-5) before `from_bm`.
7. **nice: There is no power cable.**
   - Where: Back of the cabinet, picture 07.
   - Fix: Add a dark cable of radius .0035 from (.10, .160, .07) to the floor, with a short coil or a plug end.
8. **nice: The bottle ribs are very soft.**
   - Where: The three grooves are 8.5 mm deep over 48 mm of height. The reference has flat bands with sharper steps.
   - Fix: Shorten the slope from 16 mm to 8 mm on each side of a groove and keep the depth.

## Checked and fine

- Size 0.31 x 0.34 x 1.40 m is right for a floor unit. The bottle, 270 mm wide and 417 mm tall, fits a 19 litre bottle.
- Tap colours match the marks above them. The text is true and plain.
