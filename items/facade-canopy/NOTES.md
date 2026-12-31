# Sloping canopy over a window

A pair of white boards with dark undersides over a window, one level and one sloping.

- **Size:** 4.00 m wide, 0.74 m deep, 0.78 m high.
- **Origin:** the back is on y = 0 and it comes forward. Flip it for the other side of a building.
- **Files:** `facade-canopy.glb`, `facade-canopy.html` (viewer), `facade-canopy.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board_high`, `board_low`, `core`.

**To recolor:** boards is `render_white`. underside is `render_taupe`. All materials: `render_white`, `render_taupe`.

**Guessed:** slope and depth.

**Checks:** `check_item.py` passes (3 parts, 228 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The core sits deeper in the wall, so its back no longer flickers.
