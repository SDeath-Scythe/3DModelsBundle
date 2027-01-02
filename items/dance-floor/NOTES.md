# Dance floor square

A square of dance floor, 1.20 x 1.20 m, with two black and two white gloss panels. Squares lie side by side to make a floor of any size.

- **Size:** 1.20 m wide, 1.20 m deep, 0.02 m high.
- **Origin:** on the floor, in the middle; squares lie side by side.
- **Files:** `dance-floor.glb`, `dance-floor.html` (viewer), `dance-floor.blend`, `scripts/build.py`, `renders/`.

**Parts:** `base`, `panel_*_*` (4), `strip_x_*` (3), `strip_y_*_*` (6).

**To recolor:** light panels is `panel_white`. dark panels is `panel_black`. All materials: `board_dark`, `panel_white`, `panel_black`, `metal_aluminium`.

**Guessed:** the size of the panels.

**Checks:** `check_item.py` passes (14 parts, 648 triangles, 0.04 MB) and the viewer test passes. Reviews are in `reviews/`.
