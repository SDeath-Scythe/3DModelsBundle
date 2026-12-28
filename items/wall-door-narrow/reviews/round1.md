# Wall section for the bathroom door: review round 1

Reviewed: no pictures yet, so only the geometry was judged, `scripts/build.py`, `item.json`, `check_item.py`, and `wall-door-narrow.glb` measured on its own and together with `bathroom-door.glb`.

`check_item.py`: PASS (1 part, 44 triangles, 0.06 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. No pictures and no viewer yet.** Fix: make the 7 pictures and the viewer, and look at 02 and 03 for the corner and the side of the opening.

## Checked and fine

- 1.20 x 0.12 x 2.70 m, one step of the wall grid. Room face on y = 0, ends square and flush.
- The opening is 0.826 x 2.094 m, open down to the floor and in the middle. The bathroom door's frame is 0.820 x 2.0912, so there are 3 mm at each side and above.
- With the door in the middle of the wall, the two do not touch. The door's trim is 0.908 wide, covers the gap all round, and leaves 146 mm of wall on each side.
- `wall-tiled-door` has the same opening, so both can take the same door.
- The paint pattern runs on over the joint with `wall-plain` and `wall-door`. All shading is flat.

Verdict: PASS
