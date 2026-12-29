# Outside wall section with white boards

An outside wall section of white horizontal boards. It repeats sideways and upward.

- **Size:** 1.20 m wide, 0.35 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-louvre.glb`, `facade-louvre.html` (viewer), `facade-louvre.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board_*` (10), `wall`.

**To recolor:** boards is `render_white`. All materials: `render_white`, `render_grey`.

**Guessed:** board size.

**Checks:** `check_item.py` passes (11 parts, 172 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.
