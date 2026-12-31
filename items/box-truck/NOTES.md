# Delivery truck

A small delivery truck with a closed box. It is for the background, so it is empty inside. No brand.

- **Size:** 2.46 m wide, 6.31 m deep, 2.92 m high.
- **Origin:** on the ground in the middle of the item. The truck faces the front.
- **Files:** `box-truck.glb`, `box-truck.html` (viewer), `box-truck.blend`, `scripts/build.py`, `renders/`.

**Parts:** `axle_front`, `axle_rear`, `back_door_l`, `back_door_r`, `box_post_l_*` (2), `box_post_r_*` (2), `box_rail_foot_l`, `box_rail_foot_r`, `box_rail_top_l`, `box_rail_top_r`, `bumper`, `cab`, `cargo_box`, `chassis_l`, `chassis_r`, `cross_beam_*` (3), `door_bar_l`, `door_bar_r`, `door_handle_left`, `door_handle_right`, `door_line_left`, `door_line_right`, `grille`, `guard_hanger_l_*` (2), `guard_hanger_r_*` (2), `headlamp_left`, `headlamp_right`, `indicator_left`, `indicator_right`, `mirror_arm_left`, `mirror_arm_right`, `mirror_left`, `mirror_right`, `mudguard_l`, `mudguard_r`, `name_words_l`, `name_l`, `name_words_r`, `name_r`, `nuts_front_left`, `nuts_front_right`, `nuts_rear_left`, `nuts_rear_right`, `plate_back`, `plate_front`, `rear_beam`, `rear_indicator_l`, `rear_indicator_r`, `rear_lamp_l`, `rear_lamp_r`, `rim_front_left`, `rim_front_right`, `rim_rear_left`, `rim_rear_right`, `roof_deflector`, `side_guard_l`, `side_guard_r`, `side_window_left_frame`, `side_window_left_glass`, `side_window_right_frame`, `side_window_right_glass`, `stripe_l`, `stripe_r`, `tyre_front_left`, `tyre_front_right`, `tyre_rear_left`, `tyre_rear_right`, `windscreen`, `windscreen_frame`, `wiper_*` (2).

**To recolor:** stripe is `paint_accent`. box is `box_cream`. All materials: `plastic_black`, `box_cream`, `metal_silver`, `paint_white`, `light_clear`, `light_amber`, `paint_accent`, `light_red`, `glass_tinted`, `rubber_black`.

**Guessed:** all of it.

**Checks:** `check_item.py` passes (75 parts, 7,084 triangles, 0.33 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The box floated above its frame. It rests on cross beams now, and the side guards hang from the frame.
