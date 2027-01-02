# Event hall double door

A double door for the event hall: two walnut leaves with thin brass lines and tall brass pull bars. Both leaves swing open.

- **Size:** 1.79 m wide, 0.19 m deep, 2.15 m high.
- **Origin:** on the floor in the middle of the frame, half way through a 12 cm wall. The corridor side is the front. It fits `wall-door-double`.
- **Files:** `hall-door.glb`, `hall-door.html` (viewer), `hall-door.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_leaf_left` and `door_leaf_right` turn on their hinges, away from the front.

**Parts:** `core_left`, `field_left_*` (3), `hinge_left_*` (3), `line_left_*` (2), `pull_left_back`, `pull_left_front`, `pull_post_left_back_high`, `pull_post_left_back_low`, `pull_post_left_front_high`, `pull_post_left_front_low`, `pull_rose_left_back_high`, `pull_rose_left_back_low`, `pull_rose_left_front_high`, `pull_rose_left_front_low`, `seal_left`, `door_leaf_left`, `core_right`, `field_right_*` (3), `hinge_right_*` (3), `line_right_*` (2), `pull_post_right_back_high`, `pull_post_right_back_low`, `pull_post_right_front_high`, `pull_post_right_front_low`, `pull_right_back`, `pull_right_front`, `pull_rose_right_back_high`, `pull_rose_right_back_low`, `pull_rose_right_front_high`, `pull_rose_right_front_low`, `seal_right`, `door_leaf_right`, `frame_head`, `frame_jamb_left`, `frame_jamb_right`, `frame_stop_head`, `frame_stop_left`, `frame_stop_right`, `threshold`, `trim_back_head`, `trim_back_left`, `trim_back_right`, `trim_front_head`, `trim_front_left`, `trim_front_right`.

**To recolor:** pull bars and lines is `brass_brushed`. All materials: `wood_walnut_frame`, `wood_walnut`, `brass_brushed`, `rubber_black`.

**Guessed:** all of it; the photos don't show the hall's door.

**Checks:** `check_item.py` passes (53 parts, 12,964 triangles, 0.63 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Rubber strips close the slit between the two leaves.
