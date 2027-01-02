# Outside wall with two windows

An outside wall, two floors high, with a dark stone panel in a white edge that holds two small windows, one above the other.

- **Size:** 4.00 m wide, 0.40 m deep, 6.40 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-two-windows.glb`, `facade-two-windows.html` (viewer), `facade-two-windows.blend`, `scripts/build.py`, `renders/`.

**Parts:** `edge`, `panel`, `sill_*` (2), `wall`, `window_*_frame` (2), `window_*_glass` (2).

**To recolor:** stone is `stone_cream`. dark stone is `stone_ledger`. glass is `glass_blue`. All materials: `render_white`, `stone_ledger`, `stone_cream`, `metal_dark`, `glass_blue`.

**Guessed:** window size.

**Checks:** `check_item.py` passes (9 parts, 1,364 triangles, 0.59 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Dec 31: the wall got real stone in place of plain colour. The panel got a white edge and each window a sill. The window frames go 2 mm into the wall, so no line of light shows round them.
