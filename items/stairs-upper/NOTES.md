# Stairs between upper floors

Stairs that turn back on themselves for a floor 3.20 m high: two flights of marble steps, a landing, and black railings with a wood handrail.

- **Size:** 2.41 m wide, 3.54 m deep, 4.19 m high.
- **Origin:** on the floor, in the middle. The first step is at the front left, and you arrive at the front right, one floor up.
- **Files:** `stairs-upper.glb`, `stairs-upper.html` (viewer), `stairs-upper.blend`, `scripts/build.py`, `renders/`.

**Parts:** `landing_grip_*` (2), `landing_slab`, `landing_stone`, `lower_body`, `lower_grip_*_*` (16), `lower_tread_*` (8), `post_cap_landing_*` (4), `post_cap_start_inner`, `post_cap_start_outer`, `post_cap_top_inner`, `post_cap_top_outer`, `post_cap_turn_*` (2), `post_landing_*` (4), `post_start_inner`, `post_start_outer`, `post_top_inner`, `post_top_outer`, `post_turn_*` (2), `rail_landing_back_bars`, `rail_landing_back_flat_bar`, `rail_landing_back_hand_rail`, `rail_landing_back_low_bar`, `rail_landing_left_bars`, `rail_landing_left_flat_bar`, `rail_landing_left_hand_rail`, `rail_landing_left_low_bar`, `rail_landing_right_bars`, `rail_landing_right_flat_bar`, `rail_landing_right_hand_rail`, `rail_landing_right_low_bar`, `rail_lower_inner_bars`, `rail_lower_inner_flat_bar`, `rail_lower_inner_hand_rail`, `rail_lower_inner_low_bar`, `rail_lower_outer_bars`, `rail_lower_outer_flat_bar`, `rail_lower_outer_hand_rail`, `rail_lower_outer_low_bar`, `rail_turn_bars`, `rail_turn_flat_bar`, `rail_turn_hand_rail`, `rail_turn_low_bar`, `rail_upper_inner_bars`, `rail_upper_inner_flat_bar`, `rail_upper_inner_hand_rail`, `rail_upper_inner_low_bar`, `rail_upper_outer_bars`, `rail_upper_outer_flat_bar`, `rail_upper_outer_hand_rail`, `rail_upper_outer_low_bar`, `top_edge`, `top_grip_*` (2), `top_stone`, `upper_body`, `upper_grip_*_*` (16), `upper_tread_*` (8).

**To recolor:** hand rail is `wood_walnut`. All materials: `rubber_dark`, `paint_white`, `marble_cream`, `metal_dark`, `wood_walnut`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (110 parts, 9,540 triangles, 0.81 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The landing and the top step have grip strips too.
