# Headboard for a double bed

A walnut wall panel, 3 m wide, for behind a double bed and its two bedside tables, with aluminium strips, sockets and switches.

- **Size:** 3.00 m wide, 0.07 m deep, 1.17 m high.
- **Origin:** on the floor, middle, the back is on y = 0 and it comes forward into the room. Put it 1.035 m behind the bed's origin.
- **Files:** `headboard-double.glb`, `headboard-double.html` (viewer), `headboard-double.blend`, `scripts/build.py`, `renders/`.

**Parts:** `backing`, `cap_rail`, `end_frame_left`, `end_frame_right`, `panel_lower_*` (5), `panel_upper_*` (5), `plinth`, `socket_left_face_*` (2), `socket_left_plate`, `socket_left_slots_*` (2), `socket_left_switch_*` (2), `socket_right_face_*` (2), `socket_right_plate`, `socket_right_slots_*` (2), `socket_right_switch_*` (2), `strip_horizontal`, `strip_vertical_lower_*` (4), `strip_vertical_upper_*` (4).

**To recolor:** wood is `wood_walnut`. All materials: `wood_walnut_frame`, `wood_walnut`, `plastic_white`, `plastic_dark`, `metal_aluminium`.

**Guessed:** height of the strips, socket layout and the panel thickness.

**Checks:** `check_item.py` passes (38 parts, 4,920 triangles, 0.42 MB) and the viewer test passes. Reviews are in `reviews/`.
