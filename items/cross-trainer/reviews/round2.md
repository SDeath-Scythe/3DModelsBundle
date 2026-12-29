# Review round 2: cross-trainer

The rebuilt `cross-trainer.glb` was measured on its own (which parts touch, faces closer than 0.7 mm in one plane, sizes) and the new pictures were looked at. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (69 parts, 20,968 triangles, 0.64 MB).

## Round 1 problems

- Pedal arms miss their rollers: **fixed**. Both arms run straight at x 0.137 to 0.173, and the rollers (0.140 to 0.170) and tracks (0.1125 to 0.1975) are in line with them. Picture 02 shows each roller in its fork.
- Foot plates hover over the arms: **fixed**. They touch now.
- Crank pins in one plane with the cranks: **fixed**. The pins start at x 0.106 and the cranks at 0.104.

## New

- Nothing. All 69 parts are one group, with no faces of two parts in one plane.

Verdict: PASS
