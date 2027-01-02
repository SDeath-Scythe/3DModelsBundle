# Fire door

A grey steel door with a tall narrow window, a red push bar on one side, a lever on the other and a closer on top. It swings open.

- **Size:** 1.03 m wide, 0.19 m deep, 2.12 m high.
- **Origin:** on the floor in the middle of the item. The push bar faces the front. In a wall, put it 0.06 m back, so the frame closes the opening.
- **Files:** `fire-door.glb`, `fire-door.html` (viewer), `fire-door.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_leaf` opens 80 degrees.

**Parts:** `closer_rail`, `bar_block_left`, `bar_block_right`, `closer_arm`, `closer_box`, `closer_pin`, `closer_spindle`, `hinge_*` (3), `kick_plate`, `leaf`, `lever`, `lever_neck`, `lock_plate`, `push_bar`, `window_frame_back`, `window_frame_front`, `window_glass`, `door_leaf`, `frame_head`, `frame_jamb_left`, `frame_jamb_right`, `frame_seal_head`, `frame_seal_left`, `frame_seal_right`, `frame_stop_head`, `frame_stop_left`, `frame_stop_right`, `threshold`, `trim_back_head`, `trim_back_left`, `trim_back_right`, `trim_front_head`, `trim_front_left`, `trim_front_right`.

**To recolor:** leaf is `paint_steel_grey`. push bar is `paint_red`. All materials: `metal_satin`, `paint_steel_dark`, `paint_steel_grey`, `paint_red`, `glass_wired`, `rubber_seal`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (35 parts, 9,808 triangles, 0.31 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The closer's arm reaches its rail, and the frame has a seal along the top.
