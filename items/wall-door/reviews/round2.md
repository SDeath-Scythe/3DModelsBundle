# Wall section with a door opening: review round 2

Reviewed: pictures 01 and 02 (small test pictures, 512 x 320), `scripts/build.py`, `check_item.py`, and `wall-door.glb` measured on its own and together with `room-door.glb`.

`check_item.py`: PASS (1 part, 44 triangles, 0.06 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM: no section for the bathroom door | Yes | `wall-door-narrow` is now an item of its own, with a 0.826 x 2.094 opening. See its own review. |

## New findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. Only two small test pictures.** Fix: make all 7 at full size, and the viewer.

## Checked and fine

- The section is now 1.20 m wide instead of 1.80, one step of the wall grid. 1.20 x 0.12 x 2.70 m, room face on y = 0, ends square and flush.
- The opening is 0.976 x 2.094 m. The room door's frame is 0.970 x 2.0912, so there are 3 mm at each side and above, and door and wall do not touch.
- The door's trim is 1.058 wide. It covers the gap and still leaves 71 mm of wall on each side, so it clears a side wall in a corner.
- 01 and 02: clean corners and a straight opening. The paint pattern runs on over the joint with `wall-plain`.

Verdict: PASS
