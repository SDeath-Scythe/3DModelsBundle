# Dark stone wall with round top slits

The same dark stone block as `facade-slits` with round tops on the slits, for the top of a building. It rises above the roof.

- **Size:** 4.80 m wide, 0.52 m deep, 8.10 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-slits-round.glb`, `facade-slits-round.html` (viewer), `facade-slits-round.blend`, `scripts/build.py`, `renders/`.

**Parts:** `block`, `cap`, `foot_band`, `slit_*_bar_*` (9), `slit_*_frame` (3), `slit_*_glass` (3).

**To recolor:** dark stone is `stone_ledger`. glass is `glass_blue`. All materials: `stone_ledger`, `render_white`, `metal_dark`, `glass_blue`.

**Guessed:** the back of the part above the roof.

**Checks:** `check_item.py` passes (18 parts, 1,824 triangles, 0.37 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Dec 31: the wall got real stone in place of plain colour. The stone lies the right way in the round tops too. The window frames go 2 mm into the wall, so no line of light shows round them.
