# Dark-framed shop window

White outside wall section with a wide fixed window of three panes in a slim dark frame.

- **Size:** 2.40 m wide, 0.28 m deep, 3.90 m high.
- **Origin:** on the ground, middle; the outside face is on y = 0 and the wall goes back from it.
- **Files:** `shop-window-dark.glb`, `shop-window-dark.html` (viewer), `shop-window-dark.blend`, `scripts/build.py`, `renders/`.

**Parts:** `sill`, `wall`, `window_bar_v1`, `window_bar_v2`, `window_frame`, `window_glass`.

**To recolor:** frame is `metal_black`, wall is `render_white`, glass is `glass_shop_clear`. All materials: `steel_brushed`, `render_white`, `metal_black`, `glass_shop_clear`.

**Guessed:** the height of the window.

**Checks:** `check_item.py` passes (6 parts, 624 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.
