# Double ledge for an outside wall

A double white ledge with a dark neck that runs along a wall between floors. It repeats side by side, and `facade-ledge-corner` turns it round a corner.

- **Size:** 3.00 m wide, 0.51 m deep, 0.48 m high.
- **Origin:** the back is on y = 0 and it comes forward. The top ledge is 0.48 m above z = 0.
- **Files:** `facade-ledge.glb`, `facade-ledge.html` (viewer), `facade-ledge.blend`, `scripts/build.py`, `renders/`.

**Parts:** `ledge_high`, `ledge_low`, `neck`.

**To recolor:** ledge is `render_white`. underside is `render_taupe`. All materials: `render_white`, `render_taupe`.

**Guessed:** ledge depth.

**Checks:** `check_item.py` passes (3 parts, 44 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The neck is now dark, so the two ledges stand apart. It runs the full length and lies under the wall face, so a row shows no gaps.
