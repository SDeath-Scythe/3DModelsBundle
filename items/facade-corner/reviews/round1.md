# Review round 1: facade-corner

Looked at: all 7 pictures, `scripts/build.py`, `item.json`, `check_item.py` (PASS, 8 parts, 544 triangles), the piece in the building GLB (measured, plus close pictures of my own) and in the page pictures. HIGH = must fix, MEDIUM = should fix, LOW = nice to have. Sizes in metres.

## Problems

- **HIGH: the long blocks on the side wall run over the first window.** The side leg is .62 on every other block, so on the building it reaches y -8.28. The white window surround starts at -8.478, its hood at -8.584 and the window opening at -8.308. The blocks lie over the surround, hide the dark window frame on that edge and cut the end off the vent under the window. It happens at every floor that has blocks, at both ends of both sides (page picture `e_sideR.jpg`, left column of windows).
  Change: make the side leg shorter than the .316 of free wall: `a1, b1 = (.62, .18) if i % 2 else (.38, .30)`. The local +Y leg is the side leg at all four corners, so one change is enough.
- **MEDIUM: 03_from_below is an empty grey picture.** The camera is under the studio floor.
  Change: give the build a `lift`, as the band has for its other views, and check that the camera ends above the floor, or use a `box` near the top.
- **MEDIUM: the viewer opens on the wrong side.** `hero` in `item.json` is x -0.7, but the second leg faces +X. The first view shows one flat leg and hides the turn round the corner.
  Change: `"hero": [0.8, 0.25, 1]`, as in the build script.
- **LOW: the side leg does not touch the side wall.** Its back is at x 13.191 and the wall at 13.190: a 1 mm gap. Change: inner face at -.012 instead of -.004.
- **LOW: the blocks look like cast foam.** One white, one soft bump on every block, beside walls that now have real stone. Change: the white stone picture without its joints, or two or three whites that differ a little from block to block.

## Checked and fine

Block height is .40, the same as one stone course, so the joints line up with the wall. Stacked floors keep the same joint of .022.

The missing blocks at two corners on the walkthrough page come from the page, not from this item. See `rooms/hotel-building/reviews/round-outside-walls.md`.

Verdict: FIX THEN PASS
