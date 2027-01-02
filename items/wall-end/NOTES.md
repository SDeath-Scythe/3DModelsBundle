# Corridor end wall with a mirror

A wall, 1.8 m wide, that closes the end of a corridor, with a tall mirror in a dark frame.

- **Size:** 1.80 m wide, 0.15 m deep, 2.78 m high.
- **Origin:** on the floor, middle; the room face is on y = 0.
- **Files:** `wall-end.glb`, `wall-end.html` (viewer), `wall-end.blend`, `scripts/build.py`, `renders/`.

**Parts:** `frame_bottom`, `frame_left`, `frame_right`, `frame_top`, `mirror_panel`, `skirting`, `wall`.

**To recolor:** paint is `paint_wall`. frame is `wood_dark`. All materials: `wood_dark`, `mirror`, `marble_red`, `paint_wall`.

**Guessed:** the mirror. The reference shows a dark framed panel.

**Checks:** `check_item.py` passes (7 parts, 564 triangles, 0.43 MB) and the viewer test passes. Reviews are in `reviews/`.
