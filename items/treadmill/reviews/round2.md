# Review round 2: treadmill

The rebuilt `treadmill.glb` was measured on its own (which parts touch, faces closer than 0.7 mm in one plane, sizes) and the new pictures were looked at. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (59 parts, 11,912 triangles, 0.48 MB).

## Round 1 problems

- Uprights not joined to the machine: **fixed**. The new brackets run from inside the base rail into the uprights. All 59 parts are now one group.
- Plates under the uprights hang above the floor: **fixed**. They go from z 0.0005 to 0.056.
- Badge floats over the motor cover: **fixed**. It lies on the cover along its whole length.
- Cross bar stops short: **fixed**. Its ends are at x 0.382, inside the uprights, and it runs through the middle of them.
- `bottle_holder_*` is a flat plate: **fixed**. It is now called `console_clamp_*`.

## New

- Nothing. The red numbers stand 0.7 mm in front of the screen, which is enough.

Verdict: PASS
