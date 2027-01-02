# Gym mirror wall

A gym wall section with wood boards below, a big mirror above and a double socket. It repeats side by side.

- **Size:** 1.20 m wide, 0.16 m deep, 2.70 m high.
- **Origin:** on the floor, middle; the wall face is on y = 0. The boards and the mirror come 2 to 4 cm forward and the wall goes back from it.
- **Files:** `mirror-wall.glb`, `mirror-wall.html` (viewer), `mirror-wall.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board_*` (8), `cap_rail`, `groove_board`, `mirror_backing`, `mirror_panel`, `skirting`, `socket_hole_left_*` (3), `socket_hole_right_*` (3), `socket_plate`, `socket_switch_left`, `socket_switch_right`, `socket`, `top_trim`, `wall`.

**To recolor:** boards is `wood_orange`. All materials: `wood_orange`, `wood_trim`, `groove_light`, `backing_dark`, `mirror`, `paint_white`, `socket_hole`, `plastic_white`, `paint_wall`.

**Guessed:** board width and the mirror's height.

**Checks:** `check_item.py` passes (24 parts, 1,344 triangles, 0.36 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The mirror starts lower, at 0.78 m, the wood is lighter, and the socket is one group that a room can leave out.
