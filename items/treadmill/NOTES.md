# Treadmill

A gym treadmill with a silver frame, a wide console and curved foam handles. You step on from the front.

- **Size:** 0.89 m wide, 1.94 m deep, 1.29 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `treadmill.glb`, `treadmill.html` (viewer), `treadmill.blend`, `scripts/build.py`, `renders/`.

**Parts:** `base_rail_left`, `base_rail_right`, `belt`, `console`, `console_clamp_left`, `console_clamp_right`, `console_face`, `console_screen`, `cross_bar`, `deck_board`, `display_*` (4), `end_cap_left`, `end_cap_right`, `foot_grip_left_*` (5), `foot_grip_right_*` (5), `front_wheel_left`, `front_wheel_right`, `handle_left`, `handle_right`, `key_*_*` (12), `motor_cover`, `motor_cover_badge`, `rear_foot_left`, `rear_foot_right`, `roller_back`, `roller_front`, `side_rail_left`, `side_rail_right`, `start_button`, `stop_button`, `tie_bar`, `upright_bracket_left`, `upright_bracket_right`, `upright_foot_left`, `upright_foot_right`, `upright_left`, `upright_right`.

**To recolor:** frame is `metal_silver`. covers is `plastic_grey`. All materials: `metal_silver`, `rubber_belt`, `plastic_grey`, `plastic_black`, `screen`, `grip_black`, `display_red`, `button_grey`, `button_red`.

**Guessed:** the console layout, the motor cover and the underside. No brand.

**Checks:** `check_item.py` passes (59 parts, 11,912 triangles, 0.48 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The upright posts are fixed to the frame with brackets, their feet reach the floor, and the cross bar meets both sides.
