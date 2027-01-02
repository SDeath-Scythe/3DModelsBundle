# Slatted screen

Screen of orange-brown boards between two black posts on bolted foot plates, 1.8 m wide and 1.1 m high.

- **Size:** 1.88 m wide, 0.15 m deep, 1.11 m high.
- **Origin:** on the low wall, middle of the screen; it can stand on the floor as well.
- **Files:** `slatted-screen.glb`, `slatted-screen.html` (viewer), `slatted-screen.blend`, `scripts/build.py`, `renders/`.

**Parts:** `backing`, `board_*` (8), `bolt_left_*` (4), `bolt_right_*` (4), `foot_left`, `foot_right`, `post_cap_left`, `post_cap_right`, `post_left`, `post_right`, `rail_bottom`, `rail_top`, `strip_back_left`, `strip_back_right`, `strip_front_left`, `strip_front_right`.

**To recolor:** boards is `wood_orange`, posts is `metal_black`. All materials: `wood_shadow`, `wood_orange`, `steel_brushed`, `metal_black`.

**Guessed:** the number of boards.

**Checks:** `check_item.py` passes (29 parts, 2,332 triangles, 0.34 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the grain follows each board.
