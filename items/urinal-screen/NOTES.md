# Urinal screen

A privacy screen between two urinals: a wood grain panel with dark edges on two steel brackets.

- **Size:** 0.08 m wide, 0.63 m deep, 1.30 m high.
- **Origin:** on the wall, middle of the lowest edge; the back is on y = 0 and it comes forward into the room. Hang it 0.20 m up.
- **Files:** `urinal-screen.glb`, `urinal-screen.html` (viewer), `urinal-screen.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board`, `board_face_left`, `board_face_right`, `bracket_high_cheek_left`, `bracket_high_cheek_right`, `bracket_high_plate`, `bracket_high_plate_screw_left`, `bracket_high_plate_screw_right`, `bracket_high_plate_socket_left`, `bracket_high_plate_socket_right`, `bracket_high_screw_left`, `bracket_high_screw_right`, `bracket_high_socket_left`, `bracket_high_socket_right`, `bracket_low_cheek_left`, `bracket_low_cheek_right`, `bracket_low_plate`, `bracket_low_plate_screw_left`, `bracket_low_plate_screw_right`, `bracket_low_plate_socket_left`, `bracket_low_plate_socket_right`, `bracket_low_screw_left`, `bracket_low_screw_right`, `bracket_low_socket_left`, `bracket_low_socket_right`.

**To recolor:** board is `laminate_walnut`. All materials: `edge_black`, `laminate_walnut`, `steel_brushed`, `steel_dark`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (25 parts, 2,956 triangles, 0.36 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The panel is now the same wood as the cubicles.
