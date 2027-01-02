# Restaurant cooker

A large steel cooker for a restaurant kitchen, with six gas burners under iron grates and two ovens. Both oven doors open.

- **Size:** 1.20 m wide, 0.86 m deep, 1.13 m high.
- **Origin:** at the back, in the middle; the back is on y = 0 and it comes forward.
- **Files:** `gas-range.glb`, `gas-range.html` (viewer), `gas-range.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The two oven doors fold down and the eight knobs turn.

**Parts:** `body_back`, `body_bottom`, `body_left`, `body_middle`, `body_right`, `body_top`, `burner_*a` (3), `burner_*a_cap` (3), `burner_*a_grate` (3), `burner_*b` (3), `burner_*b_cap` (3), `burner_*b_grate` (3), `deck`, `flue`, `flue_slots`, `kick`, `knob_*_body` (8), `knob_*_mark` (8), `knob_*` (8), `leg_*` (4), `oven_left_door_panel`, `oven_left_handle`, `oven_left_handle_foot_a`, `oven_left_handle_foot_b`, `oven_left_window`, `oven_left_door`, `oven_left_floor`, `oven_left_lining`, `oven_left_racks`, `oven_right_door_panel`, `oven_right_handle`, `oven_right_handle_foot_a`, `oven_right_handle_foot_b`, `oven_right_window`, `oven_right_door`, `oven_right_floor`, `oven_right_lining`, `oven_right_racks`, `panel`, `top_tray`, `upstand`.

**To recolor:** All materials: `steel_brushed`, `cast_iron`, `brass_brushed`, `metal_dark`, `plastic_black`, `paint_white`, `glass_dark`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (67 parts, 19,208 triangles, 0.82 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The ovens were flat plates behind the doors. They are now hollow, with two racks each, and the panel no longer flickers at its ends.
