# Review round 1: wall-tiled-door

Looked at: no pictures yet, judged from the script and the GLB; `scripts/build.py`; `wall-tiled-door.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (20 parts, 27,268 triangles, 0.36 MB).

## Problems

- **LOW: a 2.5 mm slot shows at the ends of the section.**
  - Evidence: the grout ends at y .0070 and the wall starts at y .0095. It shows only on a free end.
  - Change: let the grout bed go to y .0095.

## Checked and fine

- 1.20 x 0.12 x 2.70. All 18 tiles are in the GLB.
- The opening is 0.826 x 2.094. The bathroom door frame is 0.820 x 2.091 and its trim reaches 41 mm past the opening on every side, so it covers the cut tiles and the 7 mm of grout above the opening.
- Tile rows are at the same heights as in the plain tiled wall, and the outer tiles stop 1 mm inside the edge, so sections meet with the normal 2 mm joint.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: PASS
