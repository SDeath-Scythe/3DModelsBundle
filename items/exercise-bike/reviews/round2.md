# Review round 2: exercise-bike

The rebuilt `exercise-bike.glb` was measured on its own (which parts touch, faces closer than 0.7 mm in one plane, sizes) and the new pictures were looked at. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (38 parts, 13,204 triangles, 0.46 MB).

## Round 1 problems

- Console faces away from the rider: **fixed**. The screen points to (0, 0.82, 0.57), towards the saddle. The first picture and the viewer start on that side.
- Saddle floats over its slide: **fixed**. The slide top is at 0.884, 14 mm above the lowest point of the saddle, so they join.
- Body floats over the base beam: **fixed**. The body starts at 0.0605 and the beam ends at 0.078.
- Dark slit in the sides of the body: **fixed**. No face of the body looks inwards any more (36 before), and picture 02 is clean.
- Pedal pins in one plane with the pedals: **fixed**. The pins end at x 0.206 and the pedals at 0.204.
- `console` and `seat_knob` stop short: **fixed**. Both now go into the part that holds them.
- `post_collar` has no inner wall: **fixed**. The profile is closed.

## New

- Nothing. All 38 parts are one group, with no faces of two parts in one plane.

Verdict: PASS
