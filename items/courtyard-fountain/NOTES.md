# Courtyard fountain

An eight-sided fountain in blue star tiles with a marble edge. Water runs from a scalloped marble bowl into the basin.

- **Size:** 1.99 m wide, 1.99 m deep, 1.13 m high.
- **Origin:** on the floor in the middle of the fountain.
- **Files:** `courtyard-fountain.glb`, `courtyard-fountain.html` (viewer), `courtyard-fountain.blend`, `scripts/build.py`, `renders/`.

**Parts:** `band`, `basin_floor`, `bowl`, `bowl_water`, `plinth`, `rim`, `rim_water_*` (16), `ripple_*` (16), `spout`, `spout_water_*` (6), `star_tiles`, `stem`, `wall`, `water`.

**To recolor:** basin is `glaze_pool`. All materials: `glaze_blue`, `glaze_pool`, `marble_cream`, `water`, `water_fall`, `zellige_wall`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (49 parts, 18,250 triangles, 0.91 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** A dark line under the marble rim is gone, the star row sits in the middle of the wall and the water threads differ in thickness.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
