# Floor number plate

A big dark plate with the word FLOOR in brass and an empty field above it, where one of `sign-digits` goes.

- **Size:** 0.30 m wide, 0.02 m deep, 0.38 m high.
- **Origin:** on the wall, middle of the lowest point; the back is on y = 0 and it comes forward into the room.
- **Files:** `floor-number-plate.glb`, `floor-number-plate.html` (viewer), `floor-number-plate.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back_box`, `line`, `pin_left_high`, `pin_left_low`, `pin_right_high`, `pin_right_low`, `plate`, `word_floor`.

**To recolor:** plate is `plate_dark`. All materials: `plate_dark`, `brass_brushed`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (8 parts, 2,130 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The word stands clear of the plate, so it no longer flickers.
