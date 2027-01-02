# Solar panels

Two dark blue solar panels on a tilted frame for a flat roof, held down by concrete blocks so nothing is drilled into the roof.

- **Size:** 2.28 m wide, 1.68 m deep, 0.89 m high.
- **Origin:** on the floor, in the middle; the panels look to the front.
- **Files:** `solar-panel.glb`, `solar-panel.html` (viewer), `solar-panel.blend`, `scripts/build.py`, `renders/`.

**Parts:** `block_*_*` (4), `brace_*` (2), `cable`, `cross_rail_*` (2), `foot_bar_*` (2), `box_left`, `box_right`, `cells_left`, `cells_right`, `edge_left`, `edge_right`, `lines_left`, `lines_right`, `sheet_left`, `sheet_right`, `frame`, `front_leg_*` (2), `rail_*` (2), `rear_leg_*` (2).

**To recolor:** cells is `solar_cell`. All materials: `concrete`, `aluminium`, `rubber_black`, `solar_cell`, `cell_line`, `steel_light`.

**Guessed:** the size and the frame.

**Checks:** `check_item.py` passes (27 parts, 2,772 triangles, 0.18 MB) and the viewer test passes. Reviews are in `reviews/`.
