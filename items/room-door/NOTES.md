# Hotel room door

The entrance door of a bedroom: an orange wood leaf that opens in its frame, with a key card lock, lever handles, a spy hole and hinges.

- **Size:** 1.06 m wide, 0.19 m deep, 2.13 m high.
- **Origin:** on the floor in the middle of the frame, half way through a 12 cm wall. The corridor side is the front. It fits `wall-door`.
- **Files:** `room-door.glb`, `room-door.html` (viewer), `room-door.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_leaf` turns on its hinge pins.

**Parts:** `card_reader`, `card_reader_light`, `card_reader_mark`, `hinge_*` (3), `latch_plate`, `leaf_edge_bottom`, `leaf_edge_hinge`, `leaf_edge_lock`, `leaf_edge_top`, `leaf_panel`, `lever_corridor`, `lever_neck_corridor`, `lever_neck_room`, `lever_room`, `lock_plate_corridor`, `lock_plate_room`, `peephole_corridor`, `peephole_lens_corridor`, `peephole_lens_room`, `peephole_room`, `thumb_turn`, `door_leaf`, `frame_head`, `frame_jamb_left`, `frame_jamb_right`, `frame_seal_left`, `frame_seal_right`, `frame_stop_head`, `frame_stop_left`, `frame_stop_right`, `threshold`, `trim_back_head`, `trim_back_left`, `trim_back_right`, `trim_front_head`, `trim_front_left`, `trim_front_right`.

**To recolor:** leaf is `wood_orange`. All materials: `plastic_black`, `light_green`, `metal_satin`, `wood_orange_frame`, `wood_orange`, `lens_dark`, `rubber_seal`.

**Guessed:** handle and lock model, the corridor side.

**Checks:** `check_item.py` passes (38 parts, 11,156 triangles, 0.60 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The hinge now turns on the real pins, so the leaf no longer cuts into the frame. The door now opens into the room and not into the corridor.
