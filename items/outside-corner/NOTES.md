# White outside corner

Outer corner for the white plastered outside wall, one floor high, with the same fine shadow lines.

- **Size:** 0.24 m wide, 0.24 m deep, 4.20 m high.
- **Origin:** on the ground, on the corner line: the two outside faces are x = 0 and y = 0, and the piece goes back from them to the left and behind.
- **Files:** `outside-corner.glb`, `outside-corner.html` (viewer), `outside-corner.blend`, `scripts/build.py`, `renders/`.

**Parts:** `corner_core`, `field_*` (3).

**To recolor:** plaster is `render_white`. All materials: `render_shadow`, `render_white`.

**Guessed:** the shadow lines.

**Checks:** `check_item.py` passes (4 parts, 504 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.
