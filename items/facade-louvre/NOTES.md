# Outside wall section with white boards

An outside wall section of white horizontal boards between two white uprights, over a dark back. It repeats upward.

- **Size:** 1.20 m wide, 0.37 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-louvre.glb`, `facade-louvre.html` (viewer), `facade-louvre.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board_*` (10), `edge_*` (2), `wall`.

**To recolor:** boards is `render_white`. wall behind is `render_taupe`. All materials: `render_white`, `render_taupe`.

**Guessed:** board size.

**Checks:** `check_item.py` passes (13 parts, 196 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The boards were flat. They now stand forward at a slope, and the uprights close their ends.
