# Arcade corner pillar

The square pillar at the corner where two rows of arches meet, with blue star tiles at the foot and plaster above.

- **Size:** 0.58 m wide, 0.58 m deep, 3.96 m high.
- **Origin:** on the floor in the middle of the pier.
- **Files:** `corner-pier.glb`, `corner-pier.html` (viewer), `corner-pier.blend`, `scripts/build.py`, `renders/`.

**Parts:** `band_line`, `carved_band`, `core`, `corner_strip_*` (5), `green_line`, `ledge`, `ledge_low`, `plinth`, `post`, `star_tiles`, `tile_edge`, `white_tiles`.

**To recolor:** All materials: `plaster_smooth`, `plaster_carved`, `glaze_blue`, `glaze_green`, `marble_cream`, `zellige_wall`, `glaze_white`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (16 parts, 1,744 triangles, 0.97 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The star tiles now stop after three whole rows, the outer corners have a blue glazed strip, and the post reaches the top of the frieze.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
