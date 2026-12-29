# coffee-machine: review round 1

Verdict: **FIX**. The cup's handle shows inside the cup, and the grey back panel makes the machine look see-through.

Looked at: all draft renders, `item.json`, `scripts/build.py`, `check_item.py` (PASS), the Blender file measured, and close looks at the GLB in the real viewer. There is no photo, so it is judged against ordinary hotel pieces. Sizes are metres, Z up, as in `build.py`.

## Findings

1. **must: The cup handle comes through the cup wall.** A white knob shows above the coffee in the viewer. It starts at radius .0375 and the inner wall there is .0404: 2.9 mm inside, up to z .0516, over coffee at z .0460.
   - Fix, in the `cup_handle` path: the first two points become `(.0412, 0, .0480), (.0530, 0, .0488)` and the last becomes `(.0340, 0, .0190)`. Checked in a copy.
2. **should: The cup space looks like a hole through the machine.** `bay_back` is a flat, light grey sheet almost the colour of the background, so the sides look like two legs (pictures 01 and 03, viewer).
   - Fix: make `bay_back` `plastic_dark`. Tested in a copy: the machine reads as solid at once, and the cup and spouts stand out.
3. **could: The beans look like a brown block from the side.** Smooth sides, and loose beans only on top, with bare patches. Fix: about 700 beans instead of 420 on top, and a row pressed against the walls. The item has 51,285 triangles, so there is room.
4. **could: The back is a bare box.** Fix: add a panel of vent slots, 200 x 80 mm, at z .35.

## Checked and fine

- 320 x 471 x 679 mm with the hopper: right for this kind of machine.
- The lid opens from the front, hinges at the back, and touches nothing at 25, 50, 75 and 100% of the move.
- Both spouts are over the cup, with 125 mm of room. The text is readable and not mirrored.
- Head and body share their side planes for 15 mm, but in the same black. No flicker seen, only a natural seam line.
