# Bronze star screen

A bronze screen of stars on a dark board, 1.2 m wide and one floor high, to hang in front of a plain outside wall. Sections stack.

- **Size:** 1.19 m wide, 0.16 m deep, 3.19 m high.
- **Origin:** the back is on y = 0 and it comes forward.
- **Files:** `facade-lattice.glb`, `facade-lattice.html` (viewer), `facade-lattice.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arm_*` (4), `back_board`, `frame`, `rail`, `side_board_*` (2), `stars_*` (2).

**To recolor:** screen is `metal_bronze`. All materials: `metal_dark`, `render_taupe`, `metal_bronze`.

**Guessed:** the pattern.

**Checks:** `check_item.py` passes (11 parts, 3,008 triangles, 0.23 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The board now fills the frame and has sides, so no light shows through at an angle, and the bars no longer flicker where they cross.
