# Corner piece for the outside wall ledge

The corner of `facade-ledge`: the double ledge turns 90 degrees round a building.

- **Size:** 1.09 m wide, 0.79 m deep, 0.48 m high.
- **Origin:** the outer corner of the two walls is at x = 0, y = 0, and the foot is on z = 0. One arm runs to the left along the front, the other goes back along the side. Flip it for the other corner.
- **Files:** `facade-ledge-corner.glb`, `facade-ledge-corner.html` (viewer), `facade-ledge-corner.blend`, `scripts/build.py`, `renders/`.

**Parts:** `ledge_high`, `ledge_low`, `neck`.

**To recolor:** ledge is `render_white`. underside is `render_taupe`. All materials: `render_white`, `render_taupe`.

**Guessed:** ledge depth.

**Checks:** `check_item.py` passes (3 parts, 72 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Made after the review, so that the front ledges turn onto the sides in place of stopping short.
