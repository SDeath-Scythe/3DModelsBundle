# Marble and globe lamp

Small hanging lamp with a glowing glass globe under a short marble cylinder.

- **Size:** 0.17 m wide, 0.17 m deep, 1.50 m high.
- **Origin:** on the ceiling (z = 0); the lamp hangs 1.5 m down from it.
- **Files:** `marble-globe-lamp.glb`, `marble-globe-lamp.html` (viewer), `marble-globe-lamp.blend`, `scripts/build.py`, `renders/`.

**Parts:** `ceiling_cup`, `cord`, `cord_grip`, `globe`, `marble`.

**To recolor:** marble is `marble_grey`, globe is `globe_lit`. All materials: `metal_black`, `globe_lit`, `marble_grey`.

**Guessed:** the length of the cord.

**Checks:** `check_item.py` passes (5 parts, 3,096 triangles, 0.19 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the marble runs round the base without a break, and the globe is brighter.
