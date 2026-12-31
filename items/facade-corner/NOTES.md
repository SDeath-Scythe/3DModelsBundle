# Stone corner blocks for an outside wall

White corner stones for the outer corner of a building, one floor high: long and short stones by turns. Sections stack.

- **Size:** 0.68 m wide, 0.35 m deep, 3.18 m high.
- **Origin:** the outer corner of the two walls is at x = 0, y = 0, and the foot is on z = 0. Flip it for the other corner.
- **Files:** `facade-corner.glb`, `facade-corner.html` (viewer), `facade-corner.blend`, `scripts/build.py`, `renders/`.

**Parts:** `block_*` (8).

**To recolor:** stone is `render_white`. All materials: `render_white`.

**Guessed:** size of the stones.

**Checks:** `check_item.py` passes (8 parts, 544 triangles, 0.10 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The short stones are shorter, so they keep clear of a window near the corner, and all stones reach into the wall.
