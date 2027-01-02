# Kitchen fridge

A tall steel fridge for a restaurant kitchen, with a small display on top. Its two doors open on shelves of food boxes.

- **Size:** 1.32 m wide, 0.85 m deep, 2.02 m high.
- **Origin:** at the back, in the middle; the back is on y = 0 and it comes forward.
- **Files:** `steel-fridge.glb`, `steel-fridge.html` (viewer), `steel-fridge.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_left` and `door_right` open.

**Parts:** `back`, `box_*a` (5), `box_*a_lid` (5), `box_*b` (5), `box_*b_lid` (5), `box_*c` (5), `box_*c_lid` (5), `box_*d`, `box_*d_lid`, `display`, `display_text`, `door_left_handle`, `door_left_handle_foot_a`, `door_left_handle_foot_b`, `door_left_liner`, `door_left_panel`, `door_left_seal`, `door_left`, `door_right_handle`, `door_right_handle_foot_a`, `door_right_handle_foot_b`, `door_right_liner`, `door_right_panel`, `door_right_seal`, `door_right`, `floor`, `grille`, `head`, `head_front`, `leg_*` (4), `shelf_*` (4), `side_left`, `side_right`.

**To recolor:** All materials: `steel_liner`, `box_green`, `box_white`, `box_red`, `plastic_black`, `display_lit`, `steel_brushed`, `rubber`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (61 parts, 10,813 triangles, 0.48 MB) and the viewer test passes. Reviews are in `reviews/`.
