# Carved star panel

A carved walnut panel of nine eight pointed stars with crosses between them, in front of a cream board.

- **Size:** 0.79 m wide, 0.03 m deep, 0.79 m high.
- **Origin:** middle of the lower edge; the back is on y = 0.
- **Files:** `art-star-panel.glb`, `art-star-panel.html` (viewer), `art-star-panel.blend`, `scripts/build.py`, `renders/`.

**Parts:** `backing`, `cream_board`, `frame`, `hanger_left`, `hanger_right`, `lattice`.

**To recolor:** wood is `wood_dark`. board is `paint_cream`. All materials: `board_backing`, `paint_cream`, `wood_dark`, `metal_silver`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (6 parts, 1,992 triangles, 0.36 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
