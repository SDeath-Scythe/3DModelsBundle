# Cross trainer

A gym cross trainer with two swinging handles, two long pedals and a black wheel cover.

- **Size:** 0.60 m wide, 1.60 m deep, 1.69 m high.
- **Origin:** on the floor in the middle of the item. You step on from the front.
- **Files:** `cross-trainer.glb`, `cross-trainer.html` (viewer), `cross-trainer.blend`, `scripts/build.py`, `renders/`.

**Parts:** `base_beam`, `column`, `console`, `console_key_*` (3), `console_screen`, `crank_axle`, `crank_left`, `crank_pin_left`, `crank_pin_right`, `crank_right`, `fixed_grip_left`, `fixed_grip_right`, `fixed_handle`, `foot_bar_back`, `foot_bar_front`, `foot_cap_back_left`, `foot_cap_back_right`, `foot_cap_front_left`, `foot_cap_front_right`, `foot_grip_left_*` (7), `foot_grip_right_*` (7), `foot_plate_left`, `foot_plate_right`, `foot_rim_left`, `foot_rim_right`, `handle_axle`, `handle_grip_left`, `handle_grip_right`, `handle_left`, `handle_right`, `handle_sleeve_left`, `handle_sleeve_right`, `pedal_arm_left`, `pedal_arm_right`, `rod_bracket_left`, `rod_bracket_right`, `rod_joint_left`, `rod_joint_right`, `rod_left`, `rod_right`, `roller_fork_left_in`, `roller_fork_left_out`, `roller_fork_right_in`, `roller_fork_right_out`, `roller_left`, `roller_right`, `track_end_left`, `track_end_right`, `track_left`, `track_right`, `track_strut_left`, `track_strut_right`, `wheel_cover`, `wheel_plate_left`, `wheel_plate_right`.

**To recolor:** frame is `metal_silver`. All materials: `metal_silver`, `plastic_black`, `plastic_grey`, `button_red`, `screen`, `grip_black`.

**Guessed:** how the arms join, the wheel cover and the console. No brand.

**Checks:** `check_item.py` passes (69 parts, 20,968 triangles, 0.64 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The arms now run straight to their rollers and touch the pedal rails.
