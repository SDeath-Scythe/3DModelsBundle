# Open wall shelf

Thick oak wall shelf, 1.2 m wide, held by a slim hidden steel plate and two pins. The board slides off its pins.

- **Size:** 120.0 cm wide, 25.0 cm deep, 4.0 cm high.
- **Origin:** on the wall, middle of the board; the wall is y = 0 and z = 0 is the top of the board.
- **Files:** `open-shelf.glb`, `open-shelf.html` (viewer), `open-shelf.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Slide the board off.

**Parts:** `board`, `board_part`, `pin_*` (2), `screw_*` (3), `wall_plate`.

**To recolor:** board is `wood_oak`. All materials: `wood_oak`, `steel_brushed`.

**Guessed:** how it is fixed.

**Checks:** `check_item.py` passes (7 parts, 800 triangles, 0.14 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** one clean board, and a picture with the board slid off its pins.
