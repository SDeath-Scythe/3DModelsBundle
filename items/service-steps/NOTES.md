# Service steps

Concrete steps with a landing and a steel railing, for a side door 80 cm above the ground. They go down to the right, seen from outside.

- **Size:** 2.66 m wide, 1.20 m deep, 1.77 m high.
- **Origin:** on the ground, in the middle of the door; the back is on y = 0.
- **Files:** `service-steps.glb`, `service-steps.html` (viewer), `service-steps.blend`, `scripts/build.py`, `renders/`.

**Parts:** `body`, `grip_*` (5), `mat`, `post_*` (6), `post_foot_*` (6), `rail_mid`, `rail_top`.

**To recolor:** railing is `paint_steel_dark`. All materials: `concrete`, `strip_grip`, `rubber_mat`, `paint_steel_dark`.

**Guessed:** all of it.

**Checks:** `check_item.py` passes (21 parts, 5,184 triangles, 0.23 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The railing's feet no longer stand on the grip strips, and the concrete is smoother.
