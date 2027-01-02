# Hinged glass entrance

A 2.4 m wide glass wall in a dark bronze frame with two hinged doors that swing open, side panels and a glass strip on top.

- **Size:** 2.40 m wide, 0.14 m deep, 2.70 m high.
- **Origin:** on the floor, middle; the room face of the frame is on y = 0.
- **Files:** `entrance-glass.glb`, `entrance-glass.html` (viewer), `entrance-glass.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_left` and `door_right` turn on their hinge lines.

**Parts:** `door_left_glass`, `door_left_handle_in`, `door_left_handle_in_fixing_*` (2), `door_left_handle_out`, `door_left_handle_out_fixing_*` (2), `door_left_rail_low`, `door_left_rail_top`, `door_left_stile_hinge`, `door_left_stile_lock`, `door_left`, `door_right_glass`, `door_right_handle_in`, `door_right_handle_in_fixing_*` (2), `door_right_handle_out`, `door_right_handle_out_fixing_*` (2), `door_right_rail_low`, `door_right_rail_top`, `door_right_stile_hinge`, `door_right_stile_lock`, `door_right`, `frame_left`, `frame_right`, `frame_top`, `post_left`, `post_right`, `side_glass_left`, `side_glass_right`, `side_rail_left_low`, `side_rail_left_top`, `side_rail_right_low`, `side_rail_right_top`, `threshold`, `top_glass_left`, `top_glass_middle`, `top_glass_right`, `transom`.

**To recolor:** frame is `metal_bronze`. All materials: `glass_clear`, `metal_silver`, `metal_bronze`.

**Guessed:** the whole layout. The reference shows only parts of the glass front.

**Checks:** `check_item.py` passes (38 parts, 3,992 triangles, 0.15 MB) and the viewer test passes. Reviews are in `reviews/`.
