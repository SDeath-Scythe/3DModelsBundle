# Bathroom door

A narrower door that matches `room-door`, in orange wood with lever handles and a turn that locks it from inside. It swings open into the bathroom.

- **Size:** 0.91 m wide, 0.19 m deep, 2.13 m high.
- **Origin:** on the floor in the middle of the frame, half way through a 12 cm wall. The bedroom side is the front. It fits `wall-door-narrow`.
- **Files:** `bathroom-door.glb`, `bathroom-door.html` (viewer), `bathroom-door.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_leaf` turns on its hinge pins.

**Parts:** `hinge_*` (3), `latch_plate`, `leaf_edge_bottom`, `leaf_edge_hinge`, `leaf_edge_lock`, `leaf_edge_top`, `leaf_panel`, `lever_bathroom`, `lever_bedroom`, `lever_neck_bathroom`, `lever_neck_bedroom`, `lever_rose_bathroom`, `lever_rose_bedroom`, `lock_release`, `lock_release_slot`, `lock_rose_bathroom`, `lock_rose_bedroom`, `thumb_turn`, `door_leaf`, `frame_head`, `frame_jamb_left`, `frame_jamb_right`, `frame_seal_left`, `frame_seal_right`, `frame_stop_head`, `frame_stop_left`, `frame_stop_right`, `threshold`, `trim_back_head`, `trim_back_left`, `trim_back_right`, `trim_front_head`, `trim_front_left`, `trim_front_right`.

**To recolor:** leaf is `wood_orange`. All materials: `metal_satin`, `wood_orange_frame`, `wood_orange`, `plastic_black`, `rubber_seal`.

**Guessed:** handle model.

**Checks:** `check_item.py` passes (35 parts, 10,276 triangles, 0.57 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The hinge now turns on the real pins, and the door opens into the bathroom.
