# Staff shift board

A white board for the office wall with the week's shifts on coloured cards, one row for each team, and pens in a tray.

- **Size:** 1.20 m wide, 0.07 m deep, 0.81 m high.
- **Origin:** on the wall: the back is on y = 0 and the middle of the board on z = 0.
- **Files:** `shift-board.glb`, `shift-board.html` (viewer), `shift-board.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board`, `card_words`, `cards_*` (4), `day_*` (7), `frame`, `lines`, `pen_*` (3), `row_*` (4), `title`, `tray`, `tray_lip`.

**To recolor:** All materials: `board_white`, `steel_black`, `card_1`, `card_2`, `card_3`, `card_4`, `aluminium`, `pen_1`, `pen_2`, `pen_3`.

**Guessed:** everything; it shows no names.

**Checks:** `check_item.py` passes (25 parts, 6,240 triangles, 0.33 MB) and the viewer test passes. Reviews are in `reviews/`.
