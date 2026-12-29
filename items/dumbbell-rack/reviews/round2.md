# Review round 2: dumbbell-rack

The rebuilt `dumbbell-rack.glb` was measured on its own (which parts touch, faces closer than 0.7 mm in one plane, sizes) and the new pictures were looked at. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (80 parts, 15,088 triangles, 0.59 MB).

## Round 1 problems

- "Lift one out" pulls the handle through the hooks: **fixed**. It now lifts `dumbbell_front_6` up 0.13 and forward 0.02. In 40 steps it touches nothing.
- Dumbbells hover over their hooks: **fixed**. The gap is 0.1 mm for all twelve (2 mm before).
- Rack colour changes the dumbbell ends: **fixed**. The discs have their own material, `disc_grey`.

## New

- Nothing. All 80 parts are one group, with no faces of two parts in one plane.

Verdict: PASS
