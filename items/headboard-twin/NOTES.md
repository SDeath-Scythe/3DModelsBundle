# Headboard for a single bed

A walnut wall panel, 1.62 m wide, for behind one single bed, with the same aluminium strips, sockets and switches as `headboard-double`. Use one behind each bed.

- **Size:** 1.62 m wide, 0.07 m deep, 1.17 m high.
- **Origin:** on the floor, middle, the back is on y = 0 and it comes forward into the room. Put it 1.035 m behind the bed's origin.
- **Files:** `headboard-twin.glb`, `headboard-twin.html` (viewer), `headboard-twin.blend`, `scripts/build.py`, `renders/`.

**Parts:** `backing`, `cap_rail`, `end_frame_left`, `end_frame_right`, `panel_lower_*` (4), `panel_upper_*` (4), `plinth`, `socket_left_face_*` (2), `socket_left_plate`, `socket_left_slots_*` (2), `socket_left_switch_*` (2), `socket_right_face_*` (2), `socket_right_plate`, `socket_right_slots_*` (2), `socket_right_switch_*` (2), `strip_horizontal`, `strip_vertical_lower_*` (3), `strip_vertical_upper_*` (3).

**To recolor:** wood is `wood_walnut`. All materials: `wood_walnut_frame`, `wood_walnut`, `plastic_white`, `plastic_dark`, `metal_aluminium`.

**Guessed:** the panel width.

**Checks:** `check_item.py` passes (34 parts, 4,488 triangles, 0.40 MB) and the viewer test passes. Reviews are in `reviews/`.
