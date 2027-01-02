# Folding shower seat

A white seat with slats on two steel legs, 0.48 m high, for washing while sitting down. It folds up against the wall.

- **Size:** 0.40 m wide, 0.44 m deep, 0.54 m high.
- **Origin:** on the wall at y = 0 and the floor at z = 0; the seat points to y -.
- **Files:** `shower-seat.glb`, `shower-seat.html` (viewer), `shower-seat.blend`, `scripts/build.py`, `renders/`.

**Parts:** `foot_*` (2), `frame_*` (2), `hinge_*` (2), `leg_*` (2), `legs`, `seat`, `slat_*` (6), `wall_plate_*` (2).

**Moves:** `seat` turns on x: 86 degrees put it up against the wall, and `legs` turn back by as much so that they hang down.

**To recolor:** slats are `plastic_white`, frame is `steel_satin`. All materials: `steel_satin`, `rubber_dark`, `plastic_white`.

**Guessed:** the size of the slats.

**Checks:** `check_item.py` passes (16 parts, 2,360 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.
