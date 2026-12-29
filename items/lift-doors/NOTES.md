# Lift doors

Two steel lift doors in a steel frame, with a floor display above. They fit the opening in `wall-door`.

- **Size:** 1.90 m wide, 0.19 m deep, 2.22 m high.
- **Origin:** on the floor in the middle of the opening, half way through a 12 cm wall. `wall-door` starts at its front face, so put these 0.06 m further back.
- **Files:** `lift-doors.glb`, `lift-doors.html` (viewer), `lift-doors.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `leaf_left` and `leaf_right` slide 0.46 m apart, behind the wall.

**Parts:** `arrow`, `digit_bar_*` (5), `display`, `jamb_head`, `jamb_left`, `jamb_right`, `leaf_edge_left`, `leaf_hanger_left_*` (2), `leaf_panel_left`, `leaf_shoe_left`, `leaf_left`, `leaf_edge_right`, `leaf_hanger_right_*` (2), `leaf_panel_right`, `leaf_shoe_right`, `leaf_right`, `sill`, `sill_plate`, `track`, `trim_head`, `trim_left`, `trim_right`.

**To recolor:** doors is `steel_brushed`. All materials: `light_red`, `glass_black`, `steel_frame`, `metal_dark`, `steel_brushed`.

**Guessed:** the whole piece. No photo showed the lifts.

**Checks:** `check_item.py` passes (26 parts, 1,380 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The leaves hang from a track now, and the trim sits on the wall.
