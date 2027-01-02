# Toilet roll holder

A roll of paper under a chrome lid that lifts. The first sheet is folded to a point, as hotels do.

- **Size:** 0.17 m wide, 0.13 m deep, 0.19 m high.
- **Origin:** at the back; the back is on y = 0 and the middle of the roll is at z = 0.
- **Files:** `toilet-roll-holder.glb`, `toilet-roll-holder.html` (viewer), `toilet-roll-holder.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `lid` lifts.

**Parts:** `arm`, `arm_end`, `core`, `first_sheet`, `lid_hinge`, `lid_shell`, `lid`, `lid_arm`, `roll`, `wall_plate`.

**To recolor:** All materials: `metal_chrome`, `cardboard`, `tissue`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (9 parts, 2,928 triangles, 0.21 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The lid floated 2 cm from its hinge. It now hangs on it and turns around it.
