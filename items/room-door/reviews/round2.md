# Room door: review round 2

Reviewed: the new pictures 00 to 07, `scripts/build.py`, `item.json`, and `room-door.glb` measured on its own. Judged without the reference photos.

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM older build | Yes | Both wood textures are now the same files as in `bathroom-door.glb`. The front and back of `leaf_panel` are shaded flat (0 degrees off, was up to 14.7). |
| LOW hinge line not on the pins | Yes | The `door_leaf` pivot and the hinge pins are both at z = 0.0552 in the GLB. |
| LOW no latch bolt | No | There is still only `latch_plate`. |

## Findings

- **MEDIUM: the door opens out into the corridor.** Views 01, 03, 04, 07 and the "Open door" button: the hinges and the leaf are on the card reader side, so the leaf swings towards the guest standing outside. Hotel room doors nearly always open into the room, and hinge pins on the corridor side are a security problem. A hotel owner is likely to notice. Round 1 missed this. Change: put the leaf, hinges and pivot at the room side of the frame, with the stop and seals on the corridor side of the leaf, and turn it the other way in `item.json`. Then check any room that places this door open. If the photos do show corridor-side hinges, keep it and say so in `NOTES.md`.
- **LOW: no latch bolt (still open).** Seen only with the door open. Change: a steel bolt about .012 x .018 x .020 in the plate, standing out less than the 3 mm gap, or take "latch bolt" out of the comment.

## Checked and fine

- Leaf 0.90 x 2.05, handle at 0.99, peephole at 1.50: all normal. Whole frame with trim 1.06 x 2.135.
- Lock plate, card reader, lever, thumb turn and trim look right (02, 07). The frame stands open at the sides and top (05, 06) because the wall fills it.

Verdict: FIX THEN PASS
