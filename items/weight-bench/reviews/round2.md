# Review round 2: weight-bench

The rebuilt `weight-bench.glb` was measured on its own (which parts touch, faces closer than 0.7 mm in one plane, sizes) and the new pictures were looked at. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (33 parts, 6,992 triangles, 0.27 MB).

## Round 1 problems

- Leg rollers not joined: **fixed**. `top_beam` now starts at y -.572 and goes into `leg_post`.
- Posts in one plane with the beams: **fixed**. The posts are 0.051 wide and the beams 0.055. The black patches are gone from pictures 02 and 05.
- Back pad goes into the seat pad: **fixed**. They no longer touch, with a few millimetres between them.
- Pads look crumpled: **fixed**. They are smooth now.
- Note about a button in `build.py`: **fixed**. It is gone.

## New

- **LOW: the seat (`seat_pad` and `seat_plate`) hangs 1.5 mm over `top_beam`.**
  - Evidence: the plate's underside is at z 0.3945 and the beam's top at 0.393. Before, the back pad ran into the seat and hid this in the test. It is very hard to see.
  - Change: `box("seat_plate", (.20, .36, .008), (0, -.20, SEAT - .0565), ...)` to `box("seat_plate", (.20, .36, .011), (0, -.20, SEAT - .0570), ...)`. It then goes from 0.3925 to 0.4035, into both the beam and the pad.

Verdict: PASS (one small change suggested)
