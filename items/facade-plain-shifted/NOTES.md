# Plain outside wall, second half

The second half of the plain cream stone wall, 1.2 m wide and one floor high. It goes to the right of `facade-plain`, so the stones run on.

- **Size:** 1.20 m wide, 0.25 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-plain-shifted.glb`, `facade-plain-shifted.html` (viewer), `facade-plain-shifted.blend`, `scripts/build.py`, `renders/`.

**Parts:** `wall`.

**To recolor:** stone is `stone_cream`. All materials: `stone_cream`.

**Guessed:** wall thickness of 0.25 m.

**Checks:** `check_item.py` passes (1 parts, 12 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Made after the review of the walls, which found that one section on repeat showed a line every 1.2 m.
