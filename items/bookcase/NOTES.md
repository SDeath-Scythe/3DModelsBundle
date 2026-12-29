# Bookcase

A walnut bookcase with four rows of books, two cupboard doors and a brass rail for `library-ladder`.

- **Size:** 1.28 m wide, 0.47 m deep, 2.36 m high.
- **Origin:** on the floor in the middle of the item, at the back: the back is on y = 0 and it comes forward into the room. Side by side they stand 1.283 m apart, with `bookcase-filler` between them.
- **Files:** `bookcase.glb`, `bookcase.html` (viewer), `bookcase.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_left` and `door_right` turn 95 degrees.

**Parts:** `back`, `books_*` (4), `books_cupboard`, `books_lying`, `bottom`, `crown`, `crown_back`, `crown_band`, `crown_top`, `cupboard_shelf`, `cupboard_side_left`, `cupboard_side_right`, `cupboard_top`, `door_left_knob`, `door_left_panel`, `door_left_rail_bottom`, `door_left_rail_top`, `door_left_stile_hinge`, `door_left_stile_middle`, `door_left`, `door_right_knob`, `door_right_panel`, `door_right_rail_bottom`, `door_right_rail_top`, `door_right_stile_hinge`, `door_right_stile_middle`, `door_right`, `plinth`, `rail`, `rail_arm_*` (2), `rail_plate_*` (2), `shelf_*` (3), `side_left`, `side_right`, `top_board`.

**To recolor:** wood is `wood_walnut`. All materials: `wood_walnut_inside`, `book_red`, `book_green`, `book_blue`, `book_brown`, `book_cream`, `book_black`, `book_pages`, `book_gold`, `wood_walnut`, `metal_brass`.

**Guessed:** the whole piece. No photo shows a library.

**Checks:** `check_item.py` passes (40 parts, 30,092 triangles, 1.77 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The lying books no longer touch the leaning one, the cupboard has a shelf with books, and the cloth of the covers is finer.
