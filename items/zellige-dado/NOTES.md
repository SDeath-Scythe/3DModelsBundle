# Blue star tile wall band

Blue, green and white star tiles (zellige) for the lower part of a wall, 1.80 m wide and 1.20 m high, with a blue stepped border under a marble edge.

- **Size:** 1.80 m wide, 0.05 m deep, 1.20 m high.
- **Origin:** on the floor, middle; the back is on y = 0 and it comes forward into the room.
- **Files:** `zellige-dado.glb`, `zellige-dado.html` (viewer), `zellige-dado.blend`, `scripts/build.py`, `renders/`.

**Parts:** `backing`, `border_green`, `border_steps`, `edge`, `skirting`, `star_tiles`, `top`.

**To recolor:** All materials: `plaster_smooth`, `glaze_green`, `glaze_blue`, `glaze_white`, `marble_cream`, `zellige_wall`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (7 parts, 1,322 triangles, 0.44 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The backing is set in behind the tiles, which took away black stripes at the back and the ends. The top edge is now marble.
