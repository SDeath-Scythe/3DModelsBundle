# Tilted bathroom mirror

A bathroom mirror on two arms that lean it forward by 9 degrees, so that someone sitting down can see themselves.

- **Size:** 0.60 m wide, 0.17 m deep, 0.81 m high.
- **Origin:** in the middle of the mirror, on the wall at y = 0. Its lower edge can be 0.95 m above the floor.
- **Files:** `mirror-tilt.glb`, `mirror-tilt.html` (viewer), `mirror-tilt.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arm_*` (2), `arm_plate_*` (2), `foot_pin_*` (2), `foot_plate_*` (2), `frame`, `glass`, `mirror_frame`.

**To recolor:** frame is `steel_satin`, glass is `mirror`. All materials: `steel_satin`, `mirror`.

**Guessed:** the angle.

**Checks:** `check_item.py` passes (10 parts, 1,344 triangles, 0.05 MB) and the viewer test passes. Reviews are in `reviews/`.
