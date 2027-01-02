# Folding support rail

A white support rail for the open side of a toilet. It folds up against the wall so that a wheelchair can come close.

- **Size:** 0.10 m wide, 0.77 m deep, 0.26 m high.
- **Origin:** on the wall at y = 0, in the middle of the plate; the rail points to y -.
- **Files:** `grab-rail-fold.glb`, `grab-rail-fold.html` (viewer), `grab-rail-fold.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arm`, `arm_loop`, `axle`, `cheek_*` (2), `stop`, `wall_plate`.

**Moves:** `arm` turns on x: 84 degrees put it up against the wall.

**To recolor:** rail is `rail_white`, plate is `steel_satin`. All materials: `rail_white`, `steel_satin`.

**Guessed:** the length.

**Checks:** `check_item.py` passes (6 parts, 1,312 triangles, 0.04 MB) and the viewer test passes. Reviews are in `reviews/`.
