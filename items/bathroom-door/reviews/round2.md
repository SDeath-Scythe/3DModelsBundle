# Bathroom door: review round 2

Reviewed: the new pictures 00 to 07, `scripts/build.py`, `item.json`, `check_item.py`, and `bathroom-door.glb` measured on its own, with the leaf turned in steps of 2 degrees. Judged without the reference photos.

`check_item.py`: PASS (35 parts, 10,276 triangles, 0.57 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM no wall section it fits | Yes | `wall-door-narrow` is new, with an .826 x 2.094 opening. The frame is .820 x 2.0912, so there is 3 mm on each side and on top. The trim covers the edge of the opening by 41 mm. The bedrooms use it, and `wall-tiled-door` in the bathroom has the same opening. |
| LOW hinge line not on the pins | Yes | The pivot and all three hinge pins are at x = -0.377, y = 0.0552. |

## Findings

No new HIGH or MEDIUM.

- **LOW: no latch bolt.** Same as `room-door`: there is only `latch_plate`, but the comment in `build.py` says "latch bolt". Change: a bolt about .002 x .018 x .020 on the plate, or take the words out. The comment above the levers also still speaks of a "key card reader", which this door does not have.

## Checked and fine

- The door now opens away from the bedroom, into the bathroom, and the +80 degree turn in `item.json` goes that way.
- From 0 to 130 degrees no part of the leaf touches the frame, trim, stop or threshold. Only the pins sit in the jamb, as they should.
- The turn is on the bathroom side and the release slot on the bedroom side (02). Handle, roses, neck and turn all sit on the leaf, with nothing floating.
- Leaf .750 x 2.050, lever at 1.026.
- `twin-room.glb` and `bathroom.glb` were built before this fix and still hold the door that opens the other way, so those rooms need to be built again.
- The viewer file holds this same GLB.

Verdict: PASS
