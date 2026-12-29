# Lift directory board

A framed board that says what is on each floor.

- **Size:** 0.46 m wide, 0.03 m deep, 0.64 m high.
- **Origin:** on the wall, middle of the lowest point; the back is on y = 0 and it comes forward into the room.
- **Files:** `lift-directory.glb`, `lift-directory.html` (viewer), `lift-directory.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back_box`, `board`, `floor_*` (3), `frame`, `line_*` (2), `line_top`, `name_*` (3), `places_*` (3), `places_*b` (2), `title`.

**To recolor:** board is `plate_dark`. All materials: `plate_dark`, `brass_brushed`, `paint_cream`.

**Guessed:** the whole piece. No photo shows one. The floors are the ones of our own model hotel.

**Checks:** `check_item.py` passes (18 parts, 5,533 triangles, 0.23 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The letters stand clear of the board, and the frame is closed at the corners.
