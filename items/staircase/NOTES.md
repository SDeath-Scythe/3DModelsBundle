# Stairs for a 3 m floor

Two flights of nine steps with a landing between them, metal bars and a wood hand rail. It climbs one floor of 3 m.

- **Size:** 2.41 m wide, 3.54 m deep, 3.99 m high.
- **Origin:** on the lower floor, in the middle of the plan.
- **Files:** `staircase.glb`, `staircase.html` (viewer), `staircase.blend`, `scripts/build.py`, `renders/`.

**Parts:** `landing_grip_*` (2), `landing_slab`, `landing_stone`, `lower_body`, `lower_grip_*_*` (16), `lower_tread_*` (8), `post_cap_floor_*` (2), `post_cap_landing_*` (4), `post_cap_start_inner`, `post_cap_start_outer`, `post_cap_top_inner`, `post_cap_top_outer`, `post_cap_turn_*` (2), `post_floor_*` (2), `post_landing_*` (4), `post_start_inner`, `post_start_outer`, `post_top_inner`, `post_top_outer`, `post_turn_*` (2), `rail_landing_back_bars`, `rail_landing_back_flat_bar`, `rail_landing_back_hand_rail`, `rail_landing_back_low_bar`, `rail_landing_left_bars`, `rail_landing_left_flat_bar`, `rail_landing_left_hand_rail`, `rail_landing_left_low_bar`, `rail_landing_right_bars`, `rail_landing_right_flat_bar`, `rail_landing_right_hand_rail`, `rail_landing_right_low_bar`, `rail_lower_inner_bars`, `rail_lower_inner_flat_bar`, `rail_lower_inner_hand_rail`, `rail_lower_inner_low_bar`, `rail_lower_outer_bars`, `rail_lower_outer_flat_bar`, `rail_lower_outer_hand_rail`, `rail_lower_outer_low_bar`, `rail_top_bars`, `rail_top_flat_bar`, `rail_top_hand_rail`, `rail_top_low_bar`, `rail_turn_bars`, `rail_turn_flat_bar`, `rail_turn_hand_rail`, `rail_turn_low_bar`, `rail_upper_inner_bars`, `rail_upper_inner_flat_bar`, `rail_upper_inner_hand_rail`, `rail_upper_inner_low_bar`, `rail_upper_outer_bars`, `rail_upper_outer_flat_bar`, `rail_upper_outer_hand_rail`, `rail_upper_outer_low_bar`, `top_edge`, `top_stone`, `upper_body`, `upper_grip_*_*` (16), `upper_tread_*` (8).

**To recolor:** hand rail is `wood_walnut`. All materials: `rubber_dark`, `paint_white`, `marble_cream`, `metal_dark`, `wood_walnut`.

**Guessed:** the whole staircase. No photo showed one.

**Checks:** `check_item.py` passes (116 parts, 10,480 triangles, 0.84 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The landing stone is a little wider, so its corner no longer flickers.
