# White outside wall

White plastered outside wall section, 2.4 m wide and one floor high, divided into large fields by fine shadow lines.

- **Size:** 2.40 m wide, 0.24 m deep, 4.20 m high.
- **Origin:** on the ground, middle; the outside face is on y = 0 and the wall goes back from it. Sections also stack every 4.20 m.
- **Files:** `outside-wall.glb`, `outside-wall.html` (viewer), `outside-wall.blend`, `scripts/build.py`, `renders/`.

**Parts:** `field_left_*` (3), `field_right_*` (3), `wall_core`.

**To recolor:** plaster is `render_white`. All materials: `render_white`, `render_shadow`.

**Guessed:** the shadow lines: the photos show no side of the building.

**Checks:** `check_item.py` passes (7 parts, 660 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.
