# Outside wall section with three windows

An outside wall section, one floor high, with three small windows in one white stone surround and three bronze lines under it. It repeats side by side.

- **Size:** 4.80 m wide, 0.41 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-three-windows.glb`, `facade-three-windows.html` (viewer), `facade-three-windows.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `window_2_sash` tilts out at the foot, up to 28 degrees.

**Parts:** `hood`, `long_sill`, `sill_*` (3), `surround`, `under_rib_*` (3), `wall`, `window_*_frame` (3), `window_*_glass` (3), `window_*_handle`, `window_*_sash_frame`, `window_*_sash`, `window_*_stop`.

**To recolor:** stone is `stone_cream`. glass is `glass_blue`. All materials: `render_white`, `metal_bronze`, `stone_cream`, `metal_dark`, `glass_blue`, `metal_silver`.

**Guessed:** which window opens.

**Checks:** `check_item.py` passes (19 parts, 2,464 triangles, 0.40 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Dec 31: the wall got real stone in place of plain colour. The review asked for the same white surround that the side windows have. The window frames go 2 mm into the wall, so no line of light shows round them.
