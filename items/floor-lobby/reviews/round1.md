# Review round 1: floor-lobby

Looked at: pictures 01 and 02; `scripts/build.py`; `floor-lobby.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (10 parts, 984 triangles, 0.13 MB).

## Problems

None found.

## Checked and fine

- 2.40 x 2.40 with nine 0.80 tiles. The walking surface is exactly z = 0.
- Joints are 2.5 mm, and the outer tiles stop 1.25 mm inside the edge, so two sections meet with the same joint as inside.
- The grout lies 1.6 mm below the tiles, far enough apart not to flicker. Each tile shows another part of the stone.

Verdict: PASS
