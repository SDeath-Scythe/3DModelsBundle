# Room door: review round 3

Reviewed: the new pictures 00 to 07, `scripts/build.py`, `item.json`, `check_item.py`, and `room-door.glb` measured on its own, with the leaf turned in steps of 2 degrees. Judged without the reference photos.

`check_item.py`: PASS (38 parts, 11,156 triangles, 0.60 MB).

## Round 2 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM door opens out into the corridor | Yes | The card reader is on the front (y = -0.0148). The leaf (y = 0.0047 to 0.0487), the hinges and the pivot (y = 0.0552) are on the room side, and the stop is on the corridor side of the leaf. The +80 degree turn in `item.json` swings the leaf away from the front, into the room. No hinges can be seen from the corridor (01, 04). |
| LOW no latch bolt | No | There is still only `latch_plate`, and the comment in `build.py` still says "latch bolt". |

## Findings

No new HIGH or MEDIUM.

- **LOW: no latch bolt (still open).** Seen only with the door open. Change: a steel bolt about .002 x .018 x .020 on the plate (only 1.2 mm is free between the plate and the frame), or take "latch bolt" out of the comment.

## Checked and fine

- All three hinge pins lie exactly on the pivot (x = -0.452, y = 0.0552), so they turn on the spot.
- From 0 to 130 degrees no part of the leaf touches the frame, trim, stop or threshold. Only the pins sit in the jamb, as they should, and closed the leaf presses 0.3 mm into the soft seals.
- Closed, there is 3 mm between leaf and frame all round and 6 mm under the leaf.
- The frame, .970 x 2.0912, fits the .976 x 2.094 opening of `wall-door`. The wood textures are the same files as in `bathroom-door`.
- `twin-room.glb` was built before this fix and still holds the door that opens out, so that room needs to be built again. The other rooms have the new pivot.
- The viewer file holds this same GLB.

Verdict: PASS
