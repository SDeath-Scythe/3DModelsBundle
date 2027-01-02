# Office chair

A blue padded office chair with arms on five wheels, for the meeting room and the offices. The seat turns.

- **Size:** 0.59 m wide, 0.56 m deep, 0.95 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `office-chair.glb`, `office-chair.html` (viewer), `office-chair.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `swivel` turns everything above the post, and `castor_1` to `castor_5` turn.

**Parts:** `base_arm_*` (5), `base_hub`, `castor_*_fork` (5), `castor_*_stem` (5), `castor_*_wheel_a` (5), `castor_*_wheel_b` (5), `castor_*` (5), `gas_post`, `post_sleeve`, `arm_left_frame`, `arm_left_pad`, `arm_right_frame`, `arm_right_pad`, `back_bracket`, `back_cushion`, `back_shell`, `height_lever`, `seat_cushion`, `seat_pan`, `tilt_box`, `swivel`.

**To recolor:** fabric is `fabric_blue`. All materials: `plastic_black`, `metal_chrome`, `fabric_blue`.

**Guessed:** the mechanism under the seat.

**Checks:** `check_item.py` passes (39 parts, 15,924 triangles, 0.55 MB) and the viewer test passes. Reviews are in `reviews/`.
